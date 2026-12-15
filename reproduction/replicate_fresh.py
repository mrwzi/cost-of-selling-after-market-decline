"""Independent NEW-VINTAGE replay. Not a claim of byte-identical original-data replication.

Uses archived algorithm implementation on caller-supplied historical CSVs. A new
vendor vintage changes sample windows and/or values; differences are preserved.
"""
from __future__ import annotations
import argparse,csv,json,statistics,sys,hashlib
from pathlib import Path
from collections import defaultdict
from datetime import datetime,timezone
from check_inputs import verify,FUNDS,BASE
sys.path.insert(0,str(BASE/'source'))
sys.path.insert(0,str(BASE/'source/revision34'))
import replication as R
import core34 as C

def median(rows,col):return statistics.median(float(r[col]) for r in rows)

def archived_baseline():
 out={}
 for f,variant in [('summary34.csv','next0'),('buffer_summary34.csv','next')]:
  p=BASE/'source/revision34/results'/f
  for r in csv.DictReader(p.open()):
   if (r['variant'] if 'variant' in r else r['execution'])==variant:
    out[r['fund'],int(r['years']),variant]=r
 return out

def main(data_dir:Path,output:Path,include_interest=True)->dict:
 check=verify(data_dir)
 if not check['valid_data']:raise RuntimeError('Missing/invalid prices. See check_inputs.py and download_fresh.py')
 output.mkdir(parents=True,exist_ok=True)
 baseline=archived_baseline()
 all_primary=[];all_buffer=[];groups=[];notes=[]
 for fund in FUNDS:
  print('Processing',fund,flush=True)
  f=data_dir/(fund+'_TO.csv');series=R.read(f);days=C.read_csv(str(f))
  for years in (5,10):
   primary=[]
   for rows,anniv in R.windows(series,years,0):
    hold=R.run(rows)[0]
    panic,dep,sales,_=R.run(rows,.20,next_close=True)
    primary.append({'fund':fund,'years':years,'start':rows[0][0].isoformat(),'end':rows[-1][0].isoformat(), 'n_deposits':dep,'sales':sales,'hold':hold,'panic':panic,'delta':panic-hold})
   if not primary:continue
   all_primary.extend(primary)
   b=baseline.get((fund,years,'next0'))
   info={'fund':fund,'years':years,'windows':len(primary),'windows_with_sale':sum(x['sales']>0 for x in primary),'win_windows':sum(x['delta']>0.005 for x in primary),'median_delta_cad':median(primary,'delta'),'reference_original_median_delta_cad':float(b['median_delta']) if b else None,'reference_original_window_count':int(b['n']) if b else None}
   info['difference_vs_original_median_cad']= info['median_delta_cad']-info['reference_original_median_delta_cad'] if b else None
   groups.append(info)
   for rate in (0,.02,.04) if include_interest else (0,):
    buffer=[]
    for days_window in C.rolling_starts(days,years):
     cfg=C.Config(price_mode='adjusted_proxy',cash_rate=rate,rebalance_next_close=True)
     n=C.run_strategy(days_window,'static60_matched',cfg)
     dip=C.run_strategy(days_window,'dip_buffer_new',cfg)
     buffer.append({'fund':fund,'years':years,'start':str(days_window[0].date),'end':str(days_window[-1].date),'cash_rate':rate, 'no_dip_balance':n['terminal_cad'],'dip_balance':dip['terminal_cad'],'dip_minus_no':dip['terminal_cad']-n['terminal_cad'],'no_dd':n['twr_max_drawdown'],'dip_dd':dip['twr_max_drawdown']})
    if buffer:
     all_buffer.extend(buffer)
     old=baseline.get((fund,years,'next')) if rate==0 else None
     row={'fund':fund,'years':years,'cash_rate':rate,'windows':len(buffer),'median_dip_minus_no_cad':median(buffer,'dip_minus_no'),'median_no_dd':median(buffer,'no_dd'),'median_dip_dd':median(buffer,'dip_dd'),'original_zero_interest_median_dip_minus_no_cad':float(old['dip_minus_no']) if old else None}
     notes.append(row)
 with (output/'fresh_primary_windows.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(all_primary[0]));w.writeheader();w.writerows(all_primary)
 with (output/'fresh_buffer_windows.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(all_buffer[0]));w.writeheader();w.writerows(all_buffer)
 report={'kind':'FRESH_MARKET_DATA_ANALYSIS_NOT_ORIGINAL_SNAPSHOT_CERTIFICATION', 'date_utc':datetime.now(timezone.utc).isoformat(),'input_verification':check,'primary':groups,'cash_buffer_interest':notes, 'limitations':['Adjusted close is a synthetic total-return proxy; not an executable trading quote.','Cash-buffer engine is a reconstructed, explicitly specified model, not the lost original implementation.','Rolling 5/10-year periods overlap and do not create independent statistical observations.','Cash-interest rates are hypothetical fixed annual yields, not recorded contemporaneous T-bill rates.','The study does not model actual investor behaviour or fees/taxes except where separately stated.']}
 (output/'REPORT.json').write_text(json.dumps(report,indent=2)+'\n')
 with (output/'SUMMARY.md').open('w') as f:
  f.write('# New-data reproduction — NOT the original frozen snapshot\n\n')
  f.write('**Dataset status:** '+check['status']+'\n\n')
  f.write('## Primary next-close panic-selling analysis\n\n')
  f.write('| Fund | Years | Windows | Selling windows | Median difference (CAD) | Original median (CAD) | Delta (CAD) |\n|---|---:|---:|---:|---:|---:|---:|\n')
  for r in groups:
   old = f"{r['reference_original_median_delta_cad']:,.2f}" if r['reference_original_median_delta_cad'] is not None else "N/A"
   diff = f"{r['difference_vs_original_median_cad']:,.2f}" if r['difference_vs_original_median_cad'] is not None else "N/A"
   f.write(f"| {r['fund']} | {r['years']} | {r['windows']} | {r['windows_with_sale']} | {r['median_delta_cad']:,.2f} | {old} | {diff} |\n")
  f.write('\n## Cash-buffer comparison at different cash rates\n\n')
  f.write('| Fund | Years | Cash rate | Windows | Median dip vs matched no-dip (CAD) |\n|---|---:|---:|---:|---:|\n')
  for r in notes:f.write(f"| {r['fund']} | {r['years']} | {r['cash_rate']:.0%} | {r['windows']} | {r['median_dip_minus_no_cad']:,.2f} |\n")
  f.write('\n**Caution:** A new source snapshot can differ from the 2026-12-07 original. Never substitute these results into the manuscript without documenting the different input vintage.\n')
 print('Written',output/'SUMMARY.md')
 return report

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--data-dir',type=Path,required=True);p.add_argument('--out-dir',type=Path,default=BASE/'fresh_replay_output');p.add_argument('--skip-cash-interest',action='store_true');a=p.parse_args()
 try:main(a.data_dir,a.out_dir,not a.skip_cash_interest)
 except Exception as e:raise SystemExit(f'FRESH REPLAY NOT COMPLETE: {e}')
