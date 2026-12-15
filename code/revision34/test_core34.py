import unittest
from datetime import date,timedelta
from unittest.mock import patch
import core34 as C
class Tests(unittest.TestCase):
 def bars(self,values,first=date(2023,1,2),step=1):
  return [C.MarketDay(first+timedelta(days=i*step),p,p) for i,p in enumerate(values)]
 def test_rebalance_signal_fills_next_observed_close(self):
  d=self.bars([100,104,90,91,92])
  with patch('core34.rebalance_to_sixty',wraps=C.rebalance_to_sixty) as spy:
   C.run_strategy(d,'static60_matched',C.Config(rebalance_next_close=True))
   self.assertEqual([v.args[1] for v in spy.call_args_list],[104])
 def test_final_close_rebalance_not_filled(self):
  d=self.bars([100,92,92,92,100],date(2024,12,28))
  with patch('core34.rebalance_to_sixty',wraps=C.rebalance_to_sixty) as spy:
   a=C.run_strategy(d,'static60_matched',C.Config(rebalance_next_close=True))
   self.assertEqual(len(spy.call_args_list),1)
   self.assertEqual(a['rebalance_count'],1)
 def test_three_tiers_trigger_and_reset_at_run_high(self):
  d=self.bars([100,65,65,100,65,65])
  a=C.run_strategy(d,'dip_buffer_new',C.Config(rebalance_next_close=True))
  self.assertEqual(a['triggers'],6)
 def test_no_cost_on_constant_price_drawdown(self):
  a=C.run_strategy(self.bars([100]*15),'dip_buffer_new',C.Config(rebalance_next_close=True))
  self.assertAlmostEqual(a['twr_max_drawdown'],0)
 def test_biweekly_deposits_skip_alternate_observed_weeks(self):
  a=C.run_strategy(self.bars([100]*5,step=7),'plain',C.Config(contribution=150,interval_weeks=2))
  self.assertEqual(a['invested'],450)
 def test_cost_applied_to_both_simulations(self):
  d=self.bars([100]*15)
  for strat in ('plain','panic_183'):
   a=C.run_strategy(d,strat,C.Config(fee_per_trade=1,half_spread_bps=5))
   self.assertLess(a['terminal_cad'],a['invested'])
if __name__=='__main__':unittest.main()
