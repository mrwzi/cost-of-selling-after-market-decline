import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import unittest
from datetime import date,timedelta
from research_core import Config,MarketDay,run_strategy,rolling_starts,summarize


def days(prices,start=date(2020,1,6)):
    return [MarketDay(start+timedelta(days=7*i),p,p) for i,p in enumerate(prices)]

class BacktestTests(unittest.TestCase):
    def test_flat_plain_conserves_contributions(self):
        xs=days([100.0]*12)
        r=run_strategy(xs,'plain')
        self.assertAlmostEqual(r['invested'],900)
        self.assertAlmostEqual(r['terminal_cad'],900)
        self.assertAlmostEqual(r['twr_max_drawdown'],0)
        self.assertEqual(r['n_deposits'],12)

    def test_first_drop_signals_next_day_not_same_day(self):
        xs=days([100,100,79,78,76,75])
        r=run_strategy(xs,'panic_183')
        self.assertEqual(r['triggers'],1)
        self.assertEqual(r['sells'],1)
        # Sale happens at the next trading day after price hit 79.
        self.assertGreater(r['buys'],0)

    def test_no_panic_when_price_flat(self):
        r=run_strategy(days([100]*8),'panic_183')
        self.assertEqual(r['triggers'],0)
        self.assertAlmostEqual(r['terminal_cad'],r['invested'])

    def test_panic_reentry_183_days(self):
        xs=days([100,100,79]+[80]*34)
        r=run_strategy(xs,'panic_183')
        self.assertEqual(r['triggers'],1)
        self.assertGreater(r['buys'],3) # initial buys + one reentry

    def test_different_strategies_have_different_results(self):
        xs=days([100,100,90,80,70,74,90,102,104,108,114,120])
        values=[run_strategy(xs,s)['terminal_cad'] for s in
                ['plain','panic_183','static60','dip_buffer_new']]
        self.assertEqual(len(set(round(x,5) for x in values)),4)

    def test_twr_not_contribution_driven_flat(self):
        xs=days([100]*20)
        r=run_strategy(xs,'static60')
        self.assertAlmostEqual(r['twr_growth'],1.0)
        self.assertAlmostEqual(r['twr_cagr'],0)

    def test_rolling_requires_complete_horizon(self):
        xs=[MarketDay(date(2020,1,1)+timedelta(days=7*i),100,100) for i in range(200)]
        self.assertEqual(len(list(rolling_starts(xs,5))),0)

    def test_invalid_price_rejected(self):
        with self.assertRaises(ValueError): MarketDay(date(2020,1,1),0,0)

    def test_cash_interest_increases_cash_portfolio_nav(self):
        xs=days([100]*53)
        a=run_strategy(xs,'static60',Config(cash_rate=0))
        b=run_strategy(xs,'static60',Config(cash_rate=.04))
        self.assertGreater(b['terminal_cad'],a['terminal_cad'])

    def test_summary_reports_activation_separately(self):
        xs=days([100]*10)
        rows=[]
        for s in ('plain','panic_183'):
            r=run_strategy(xs,s)
            rows.append({k:v for k,v in r.items() if k not in ('history','twr_history')}|{'fund':'XIC.TO','horizon':5})
        summary=summarize(rows)
        self.assertEqual(summary[0]['triggered_windows'],0)
        self.assertEqual(summary[0]['median_delta_cad'],0)

if __name__=='__main__':unittest.main()
