"""Verify real market CSV bytes against the paper's immutable frozen manifest.
Standard library only. Does not recover or fabricate missing files.
"""
from __future__ import annotations
import argparse,csv,hashlib,json,math,sys
from pathlib import Path
from datetime import date
BASE=Path(__file__).resolve().parent
MANIFEST=BASE/'source/revision34/results/frozen-data-manifest.json'
FUNDS=('XIC','VFV','XEQT')
CUTOFF=date(2026,12,5)

def verify(data_dir:Path)->dict:
 expected=json.loads(MANIFEST.read_text())
 report={'data_dir':str(data_dir.resolve()),'all_present':True,'all_original_hashes_match':True,'valid_data':True,'funds':{}}
 for ticker in FUNDS:
  filename=f'{ticker}_TO.csv'; file=data_dir/filename; meta=expected[f'{ticker}.TO']
  d={'file':filename,'expected_sha256':meta['sha256'],'expected_bytes':meta['bytes'],'present':file.is_file()}
  if not file.is_file():
   report['all_present']=False;report['all_original_hashes_match']=False;report['valid_data']=False
   report['funds'][ticker]=d;continue
  raw=file.read_bytes();d.update({'actual_sha256':hashlib.sha256(raw).hexdigest(),'actual_bytes':len(raw)})
  d['original_hash_matches']=d['actual_sha256']==meta['sha256'] and len(raw)==meta['bytes']
  if not d['original_hash_matches']:report['all_original_hashes_match']=False
  try:
   with file.open(newline='',encoding='utf-8-sig') as f:
    rd=csv.DictReader(f)
    fields=set(rd.fieldnames or ())
    assert {'date','close','adj_close','dividend'}.issubset(fields),f'bad columns {fields}'
    dates=[];n_dist=0;n_non_equal=0
    for r in rd:
     dt=date.fromisoformat(r['date']);close=float(r['close']);adj=float(r['adj_close']);div=float(r['dividend'])
     assert dt<CUTOFF and math.isfinite(close) and math.isfinite(adj) and math.isfinite(div)
     assert close>0 and adj>0 and div>=0
     if dates:assert dt>dates[-1],f'duplicate or unordered date {dt}'
     dates.append(dt);n_dist+=div>0;n_non_equal+=abs(adj-close)>1e-6
    assert len(dates)>=100 and dates[-1]==date(2026,12,4),f'last date unexpected: {dates[-1] if dates else "none"}'
   d.update(valid=True,rows=len(dates),first=str(dates[0]),last=str(dates[-1]),dividend_rows=n_dist,adjusted_different_from_close_rows=n_non_equal)
   if n_dist==0:d['warning']='Zero dividend event rows. This is present in the frozen archive; for fresh-data quality checks, confirm Yahoo events=div,splits and issuer distributions.'
  except Exception as e:
   d.update(valid=False,error=str(e));report['valid_data']=False
  report['funds'][ticker]=d
 report['status']= ('FROZEN_INPUTS_VERIFIED' if report['all_present'] and report['valid_data'] and report['all_original_hashes_match'] else 'NEW_VENDOR_VINTAGE' if report['all_present'] and report['valid_data'] else 'MISSING_OR_INVALID_INPUTS')
 return report

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--data-dir',type=Path,default=BASE/'original_inputs');p.add_argument('--json-out',type=Path)
 a=p.parse_args();r=verify(a.data_dir)
 print(json.dumps(r,indent=2))
 if a.json_out:a.json_out.parent.mkdir(parents=True,exist_ok=True);a.json_out.write_text(json.dumps(r,indent=2)+'\n')
 sys.exit(0 if r['all_present'] and r['valid_data'] else 2)
