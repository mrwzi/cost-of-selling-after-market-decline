"""Auditor's independent CSV-level checks of the 2026-12-14 ETF research rerun.

Does not call the model's backtest engines. Verifies file integrity, data shape,
original vs. new paired-window outputs, reported aggregates, and cash-yield sensitivity.
"""
import csv, hashlib, json, math, statistics
from collections import defaultdict
from pathlib import Path

KIT=Path(__file__).resolve().parent
INPUT=KIT/'fresh_inputs/20261214T215801Z'
OUT=KIT/'new_snapshot_results/20261214T215801Z'
ARCH=KIT/'source/revision34/results/windows34.csv'
ARCH_MANIFEST=KIT/'source/revision34/results/frozen-data-manifest.json'
VERIFY_REPLAY=KIT/'fresh_replay_test'
DEST=KIT

def h(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def rows(path):
 with path.open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))
def med(vals):return statistics.median(vals)
def cls(v):return 'win' if v>0.005 else 'loss' if v < -0.005 else 'tie'

prov=json.loads((INPUT/'NEW_DATA_PROVENANCE.json').read_text())
ver=json.loads((INPUT/'FILE_VERIFICATION.json').read_text())
report=json.loads((OUT/'REPORT.json').read_text())
checks={};detail=[]
for fund in ['XIC','VFV','XEQT']:
 f=INPUT/(fund+'_TO.csv');d=rows(f);meta=prov['ticker_data'][fund+'.TO'];old=ver['funds'][fund]
 assert h(f)==meta['sha256']==old['actual_sha256']
 assert h(f)!=old['expected_sha256']
 assert len(d)==meta['rows']==old['rows']
 assert all(set(row)==set(['date','close','adj_close','dividend']) for row in d)
 assert all(math.isfinite(float(q[k])) for q in d for k in ['close','adj_close','dividend'])
 assert all(float(q['close'])>0 and float(q['adj_close'])>0 and float(q['dividend'])>=0 for q in d)
 assert all(d[i]['date']<d[i+1]['date'] for i in range(len(d)-1))
 assert d[0]['date']==meta['first'] and d[-1]['date']==meta['last']=='2026-12-04'
 assert sum(float(q['dividend'])>0 for q in d)==meta['dividend_events']
 checks[fund]={'rows':len(d),'dividend_events':meta['dividend_events'],'fresh_sha256':h(f),'frozen_sha256':old['expected_sha256'],'frozen_sha_matches':False,'date_start':d[0]['date'],'date_end':d[-1]['date'],'no_missing_or_invalid_prices':True}

primary=rows(OUT/'fresh_primary_windows.csv')
archived=[r for r in rows(ARCH) if r['variant']=='next0']
bykey=lambda r:(r['fund'],int(r['years']),r['start'],r['end'])
orig={bykey(r):r for r in archived};new={bykey(r):r for r in primary}
assert len(new)==len(orig)==631 and set(new)==set(orig)
delta_changes=[];changed_cls=[];changed_sales=[]
for key,r in new.items():
 o=orig[key];change=float(r['delta'])-float(o['delta']);delta_changes.append(change)
 if cls(float(r['delta']))!=cls(float(o['delta'])):changed_cls.append(key)
 if int(r['sales'])!=int(o['sales']):changed_sales.append(key)
assert not changed_cls and not changed_sales
bygrp=defaultdict(list)
for r in primary:bygrp[(r['fund'],int(r['years']))].append(r)
origmedian={(r['fund'],int(r['years'])):r for r in report['primary']}
primary_summary=[]
for (fund,y),group in sorted(bygrp.items()):
 values=[float(r['delta']) for r in group];m=med(values);expected=origmedian[fund,y]
 assert math.isclose(m,expected['median_delta_cad'],abs_tol=1e-8)
 assert len(group)==expected['windows']
 primary_summary.append({'fund':fund,'years':y,'windows':len(group),'selling_windows':sum(int(r['sales'])>0 for r in group),'wins':sum(cls(float(r['delta']))=='win' for r in group),'fresh_median_cad':round(m,8),'archived_median_cad':round(expected['reference_original_median_delta_cad'],8),'change_cad':round(m-expected['reference_original_median_delta_cad'],8)})

buffer=rows(OUT/'fresh_buffer_windows.csv')
assert len(buffer)==631*3==1893
bgrp=defaultdict(list)
for r in buffer:bgrp[(r['fund'],int(r['years']),float(r['cash_rate']))].append(r)
by_report={(r['fund'],int(r['years']),float(r['cash_rate'])):r for r in report['cash_buffer_interest']}
assert len(bgrp)==len(by_report)==15
buffer_summary=[]
for (fund,y,rate),group in sorted(bgrp.items()):
 m=med(float(r['dip_minus_no']) for r in group)
 expected=by_report[fund,y,rate]
 assert math.isclose(m,expected['median_dip_minus_no_cad'],abs_tol=1e-8)
 assert math.isclose(med(float(r['no_dd']) for r in group),expected['median_no_dd'],abs_tol=1e-8)
 assert math.isclose(med(float(r['dip_dd']) for r in group),expected['median_dip_dd'],abs_tol=1e-8)
 assert len(group)==expected['windows']
 buffer_summary.append({'fund':fund,'years':y,'annual_cash_rate':rate,'windows':len(group),'positive_windows':sum(float(r['dip_minus_no'])>0 for r in group),'median_dip_minus_no_cad':round(m,8),'median_no_dip_drawdown':round(med(float(r['no_dd']) for r in group),8),'median_dip_drawdown':round(med(float(r['dip_dd']) for r in group),8)})

output_replay={}
for fname in ('fresh_primary_windows.csv','fresh_buffer_windows.csv'):
 assert h(OUT/fname)==h(VERIFY_REPLAY/fname)
 output_replay[fname]={'sha256':h(OUT/fname),'identical_current_rerun':True}

tests={}
for key,f,n in [('primary','replication_unit.log',7),('buffer','buffer_unit.log',10),('revision','core34_unit.log',6)]:
 log=(KIT/'tests'/f).read_text();assert f'Ran {n} tests' in log and 'OK' in log and 'FAILED' not in log
 tests[key]=n
result={'scope':'new_vendor_vintage_not_frozen_inputs','data_files':checks,'old_v_new_window_count':len(new),'primary_results':primary_summary,'primary_window_max_abs_change_cad':max(abs(x) for x in delta_changes),'changed_primary_win_loss_ties':len(changed_cls),'changed_sale_counts':len(changed_sales),'buffer_results':buffer_summary,'repeat_replay':output_replay,'test_count':sum(tests.values()),'test_suites':tests,'source_data_independent_second_vendor_audit':False,'original_frozen_file_recovery':False,'original_cash_buffer_code_recovered':False}
(DEST/'Independent_Fresh_Data_Verification.json').write_text(json.dumps(result,indent=2)+'\n')
print('VALIDATED 3 CSV hashes, rows, 631 primary windows, 1893 buffer rows; independent re-aggregation of 5 primary and 15 cash median summaries; 23/23 tests. No win/loss flips.')
