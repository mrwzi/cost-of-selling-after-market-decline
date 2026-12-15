"""Download a NEW, provenance-labelled ETF daily-price snapshot from Yahoo's chart API.

This is NOT an attempt to recreate the exact Dec 7 2026 frozen CSV bytes.
Unlike the archived downloader, explicitly requests dividend and split events.
Do not use downloaded values to claim the paper's original results were verified.
"""
from __future__ import annotations
import argparse,csv,hashlib,json,sys,urllib.parse,urllib.request,urllib.error
from pathlib import Path
from datetime import datetime,date,timezone
from zoneinfo import ZoneInfo
from check_inputs import FUNDS,CUTOFF,verify,BASE

START=date(2000,1,1)
FIELDS=('date','close','adj_close','dividend')

def ts(d):return int(datetime(d.year,d.month,d.day,tzinfo=timezone.utc).timestamp())

def parse_chart(response,ticker):
 chart=response.get('chart') or {}
 if chart.get('error'):raise ValueError(f'{ticker}: Yahoo error {chart["error"]}')
 results=chart.get('result') or []
 if not results:raise ValueError(f'{ticker}: empty chart response')
 result=results[0]
 q=(result.get('indicators',{}).get('quote') or [None])[0]
 a=(result.get('indicators',{}).get('adjclose') or [None])[0]
 if not q or not a or not a.get('adjclose'):raise ValueError(f'{ticker}: adjusted prices unavailable')
 closes=q['close'];adjs=a['adjclose'];timestamps=result.get('timestamp') or []
 if not len(timestamps)==len(closes)==len(adjs):raise ValueError(f'{ticker}: price/timestamp lengths disagree')
 event_data=result.get('events') or {}
 dividends={};split_events=[]
 for e in event_data.get('dividends',{}).values():
  d=datetime.fromtimestamp(int(e['date']),timezone.utc).date().isoformat()
  dividends[d]=dividends.get(d,0.0)+float(e['amount'])
 for e in event_data.get('splits',{}).values():
  split_events.append({'date':datetime.fromtimestamp(int(e['date']),timezone.utc).date().isoformat(), 'numerator':e.get('numerator'),'denominator':e.get('denominator')})
 out=[]
 for t,p,adj in zip(timestamps,closes,adjs):
  if p is None or adj is None:continue
  d=datetime.fromtimestamp(int(t),timezone.utc).date()
  if d >= CUTOFF:continue
  if d < START:continue
  out.append({'date':d.isoformat(),'close':p,'adj_close':adj,'dividend':dividends.get(d.isoformat(),0.0)})
 if not out:raise ValueError(f'{ticker}: no usable rows')
 if not any(r['dividend']>0 for r in out):raise ValueError(f'{ticker}: vendor returned zero dividend events. ETF pays distributions: do not accept as verified new source input')
 return out,split_events

def download_ticker(ticker):
 qs=urllib.parse.urlencode({'period1':ts(START),'period2':ts(CUTOFF),'interval':'1d','events':'div,splits,capitalGains','includeAdjustedClose':'true'})
 url=f'https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(ticker,safe="")}?{qs}'
 req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (ETF research reproduction)'})
 try:
  with urllib.request.urlopen(req,timeout=60) as r:data=json.load(r)
 except urllib.error.HTTPError as e:raise RuntimeError(f'Yahoo HTTP {e.code} for {ticker}; do not fabricate prices. Try an authorised data export instead.') from e
 return *parse_chart(data,ticker),url

def main():
 p=argparse.ArgumentParser();p.add_argument('--out-dir',type=Path,default=BASE/'fresh_inputs'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'));a=p.parse_args()
 path=a.out_dir
 if path.exists() and any(path.iterdir()):raise RuntimeError(f'Refusing to overwrite nonempty directory {path}')
 path.mkdir(parents=True,exist_ok=True)
 manifest={'kind':'NEW_VENDOR_DOWNLOAD_NOT_ORIGINAL_SNAPSHOT','retrieved_utc':datetime.now(timezone.utc).isoformat(),'source':'Yahoo Finance chart endpoint','cutoff_exclusive':'2026-12-05','ticker_data':{}}
 for name in FUNDS:
  ticker=name+'.TO';rows,splits,url=download_ticker(ticker)
  csvpath=path/f'{name}_TO.csv'
  with csvpath.open('x',newline='',encoding='utf-8') as file:
   w=csv.DictWriter(file,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
  raw=csvpath.read_bytes()
  manifest['ticker_data'][ticker]={'file':csvpath.name,'rows':len(rows),'first':rows[0]['date'],'last':rows[-1]['date'],'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'dividend_events':sum(r['dividend']>0 for r in rows),'splits_reported':splits,'endpoint':url}
  print(f'{ticker}: saved {len(rows)} rows, {manifest["ticker_data"][ticker]["dividend_events"]} dividend rows',flush=True)
 (path/'NEW_DATA_PROVENANCE.json').write_text(json.dumps(manifest,indent=2)+'\n')
 report=verify(path)
 (path/'FILE_VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n')
 print('Dataset status:',report['status'])
 if not report['valid_data']:raise RuntimeError('Downloaded data failed independent file validation')
 print('Files saved in:',path)
 return path

if __name__=='__main__':
 try:main()
 except Exception as e:
  print('DOWNLOAD NOT COMPLETED:',str(e),file=sys.stderr)
  sys.exit(2)
