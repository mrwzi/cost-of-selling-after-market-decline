import unittest
from datetime import date,timedelta
from replication import run, anniversary, fraction_oracle_plain, windows
class Tests(unittest.TestCase):
 def setUp(self):
  self.begin=date(2024,1,2)
 def rows(self,*prices):
  return [(self.begin+timedelta(days=i),p) for i,p in enumerate(prices)]
 def test_flat_and_rational(self):
  r=self.rows(*([100]*25))
  p,n,_,_=run(r)
  for next_ in (False,True):
   q,n2,k,_=run(r,.2,next_,.04)
   self.assertEqual((p,n,k),(q,n2,0))
  self.assertEqual(p,fraction_oracle_plain(r))
 def test_next_close_no_same_day_fill(self):
  r=self.rows(100,80,70,60)
  a=run(r,.2,record_events=True)[-1][0]
  b=run(r,.2,next_close=True,record_events=True)[-1][0]
  self.assertEqual(a['sale'],'2024-01-03');self.assertEqual(b['sale'],'2024-01-04')
 def test_pending_last_day_is_not_a_sale(self):
  self.assertEqual(run(self.rows(100,80),.2,next_close=True)[2],0)
 def test_first_available_close_after_183_calendar_days(self):
  t=self.begin+timedelta(days=1)
  r=[(self.begin,100),(t,80),(t+timedelta(days=182),70),(t+timedelta(days=184),71),(t+timedelta(days=185),70)]
  _,_,k,e=run(r,.2,record_events=True)
  self.assertEqual(k,1)
  self.assertEqual(e[0]['reentry'],str(t+timedelta(days=184)))
 def test_interest_is_cash_only(self):
  r=self.rows(100,80,80,80,80)
  self.assertAlmostEqual(run(r,None,rate=.04)[0],run(r)[0])
  self.assertGreater(run(r,.2,rate=.04)[0],run(r,.2)[0])
 def test_leap_anniversary(self):
  self.assertEqual(anniversary(date(2020,2,29),5),date(2025,2,28))
 def test_completeness_tolerance_excludes_short_window(self):
  r=[(date(2017,1,3),100),(date(2026,12,4),100)]
  self.assertEqual(len(list(windows(r,10,30))),1)
  self.assertEqual(len(list(windows(r,10,0))),0)
if __name__=='__main__':unittest.main()
