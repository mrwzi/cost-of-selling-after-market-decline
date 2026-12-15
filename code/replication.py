"""Repeat original Plain/Panic paths, not the unavailable original cash buffer.
Synthetic account assumptions; no investment recommendation. Standard library.
"""
from bisect import bisect_right
from calendar import monthrange
from collections import defaultdict
from datetime import date, timedelta
from fractions import Fraction
from pathlib import Path
from statistics import median, mean
import argparse, csv, hashlib, json, math

FUNDS=['XIC','VFV','XEQT']

def read(path):
 with path.open() as f:
  d=[(date.fromisoformat(r['date']),float(r['adj_close'])) for r in csv.DictReader(f)]
 assert all(p>0 and math.isfinite(p) for _,p in d)
 assert all(d[i-1][0]<d[i][0] for i in range(1,len(d)))
 return d

def anniversary(d, y):
 year=d.year+y
 return d.replace(year=year,day=min(d.day,monthrange(year,d.month)[1]))

def windows(data,y,tolerance):
 dates=[x[0] for x in data]; seen=set()
 for i,d in enumerate(dates):
  month=(d.year,d.month)
  if month in seen: continue
  seen.add(month)
  target=anniversary(d,y)
  if target>dates[-1]+timedelta(days=tolerance): continue
  j=bisect_right(dates,target)-1
  yield data[i:j+1],target

def run(rows,trigger=None,next_close=False,rate=0.0,wait=183,record_events=False):
 cash=units=high=0.0
 prev_week=prev_day=out=None
 pending=False; deposits=sales=0; events=[]
 for d,p in rows:
  if rate and prev_day and cash: cash *= (1+rate)**((d-prev_day).days/365.25)
  prev_day=d
  week=d.isocalendar()[:2]
  if week!=prev_week:
   cash+=75; deposits+=1; prev_week=week
  if out is not None:
   if d>=out:
    units+=cash/p;cash=0;out=None;high=p
    if record_events: events[-1].update(reentry=d.isoformat(),entry_adjusted_close=p,price_change=p/events[-1]['exit_adjusted_close']-1)
   continue
  if not pending and cash: units+=cash/p;cash=0
  high=max(high,p)
  hit=trigger is not None and p<=high*(1-trigger)
  if pending or (hit and not next_close):
   cash+=units*p;units=0;out=d+timedelta(days=wait);pending=False;sales+=1
   if record_events: events.append({'sale':d.isoformat(),'exit_adjusted_close':p,'reentry':'','entry_adjusted_close':'','price_change':''})
  elif hit and next_close:
   pending=True
 return cash+units*rows[-1][1],deposits,sales,events

def fraction_oracle_plain(rows):
 last=Fraction(str(rows[-1][1])); units=Fraction(0); prev_week=None
 for d,p in rows:
  w=d.isocalendar()[:2]
  if w!=prev_week: units+=75/Fraction(str(p));prev_week=w
 return float(units*last)

def write(path,rows):
 with path.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main(datadir,out):
 out.mkdir(parents=True,exist_ok=True)
 detail=[]; full=[]; events=[]; summ=[]; manifest={}
 legacy={'XIC':(425886.67,341544.90),'VFV':(178669.98,133595.03),'XEQT':(49855.33,48267.06)}
 for f in FUNDS:
  p=datadir/(f+'_TO.csv')
  data=read(p)
  assert data[-1][0]==date(2026,12,4)
  manifest[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'rows':len(data),'first':str(data[0][0]),'last':str(data[-1][0]),'source':'Yahoo Finance daily chart API'}
  pp,n,_,_=run(data)
  assert math.isclose(pp,fraction_oracle_plain(data),rel_tol=1e-12)
  pn,n2,_,ev=run(data,.20,record_events=True)
  assert n==n2
  assert abs(pp-legacy[f][0])<.1 and abs(pn-legacy[f][1])<.1
  full.append({'fund':f,'n_deposits':n,'contributed':n*75,'plain':pp,'panic':pn,'difference':pn-pp})
  events += [{'fund':f,**e} for e in ev]
  for h in (5,10):
   for rows,target in windows(data,h,30):
    p,n,_,_=run(rows); p2,n2,s,_=run(rows,.20); p3,n3,s3,_=run(rows,.20,next_close=True)
    p4,n4,s4,_=run(rows,.20,rate=.04)
    assert n==n2==n3==n4
    assert s or math.isclose(p,p2,rel_tol=1e-12)
    detail.append({'fund':f,'years':h,'start':str(rows[0][0]),'end':str(rows[-1][0]),'anniversary':str(target),
    'complete_to_cutoff':int(target<=data[-1][0]),'n_deposits':n,'plain':p,'panic_same_close':p2,'sale_count':s,
    'panic_next_close':p3,'sale_count_next':s3,'panic_cash_4pct':p4,'sale_count_4pct':s4})
 for f in FUNDS:
  for h in (5,10):
   for scope in ('legacy_30day','full_horizon'):
    dr=[r for r in detail if r['fund']==f and r['years']==h and (scope=='legacy_30day' or r['complete_to_cutoff'])]
    if not dr: continue
    for k,s in (('panic_same_close','sale_count'),('panic_next_close','sale_count_next'),('panic_cash_4pct','sale_count_4pct')):
     dif=[r[k]-r['plain'] for r in dr]; act=[r[k]-r['plain'] for r in dr if r[s]]
     summ.append({'fund':f,'years':h,'scope':scope,'variant':k,'windows':len(dr),'triggered':len(act),'wins':sum(x>.005 for x in dif),'ties':sum(abs(x)<=.005 for x in dif),'plain_median':median(r['plain'] for r in dr),'delta_median':median(dif),'delta_median_triggered':median(act) if act else '','delta_mean':mean(dif),'delta_min':min(dif),'delta_max':max(dif)})
 assert len(detail)==633 and sum(x['complete_to_cutoff'] for x in detail)==631
 assert len(events)==9
 write(out/'windows.csv',detail);write(out/'summary.csv',summ);write(out/'full_history.csv',full);write(out/'events.csv',events)
 (out/'data_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
 print('633 legacy windows, 631 full-horizon windows; all six terminals agree within CAD 0.10. Plain also agrees with a separate rational-arithmetic calculation.')
 for r in summ:
  print(r['fund'],r['years'],r['scope'],r['variant'],r['windows'],r['triggered'],r['wins'],r['ties'],round(r['delta_median']),round(r['delta_median_triggered']) if r['delta_median_triggered']!='' else 'n/a')
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('--data-dir',type=Path,default=Path('Student_Research_V4_Starter/data'))
 p.add_argument('--output-dir',type=Path,default=Path('replication-output'))
 a=p.parse_args()
 main(a.data_dir,a.output_dir)
