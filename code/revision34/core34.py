"""Transparent, independently written ETF backtest engine (v4 exploratory).

NOT the missing historical backtest_v2.py. No historical results are hard-coded.
Daily close is observed after market close and conditional signals execute on next
trading day's close. Regular scheduled contributions trade at that day's close.

TWR daily net-of-cost return uses end-of-day external flow timing:
    r_t = (NAV_t - contribution_t) / NAV_(t-1) - 1
The first contribution establishes the initial unitized NAV. This follows a
specified model convention, not an assertion of exact broker account timing.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date, timedelta
from collections import defaultdict
from statistics import mean, median, stdev
from math import sqrt
import csv


@dataclass(frozen=True)
class MarketDay:
    date: date
    close: float
    adj_close: float
    dividend: float = 0.0

    def __post_init__(self):
        if self.close <= 0 or self.adj_close <= 0 or self.dividend < 0:
            raise ValueError('Prices must be positive and dividends nonnegative')


@dataclass
class Config:
    contribution: float = 75.0
    interval_weeks: int = 1
    rebalance_next_close: bool = False
    cash_rate: float = 0.0
    panic_threshold: float = 0.20
    panic_wait_days: int = 183
    near_high: float = 0.95  # new explicit rule; NOT verified legacy v2 condition
    tiers: tuple = (0.10, 0.20, 0.30)
    deploy_fraction_remaining: float = 1 / 3
    fee_per_trade: float = 0.0
    half_spread_bps: float = 0.0
    price_mode: str = 'adjusted_proxy' # OR 'close_plus_dividends'

    def __post_init__(self):
        if not (0 < self.near_high <= 1 and 0 < self.deploy_fraction_remaining <= 1):
            raise ValueError('Invalid buffer configuration')
        if self.price_mode not in ('adjusted_proxy', 'close_plus_dividends'):
            raise ValueError('Invalid price_mode')
        if self.panic_wait_days <= 0 or self.fee_per_trade < 0 or self.half_spread_bps < 0:
            raise ValueError('Invalid fee / timing parameters')


@dataclass
class Account:
    units: float = 0.0
    cash: float = 0.0
    high: float = 0.0
    state: str = 'invested'
    pending: list = field(default_factory=list)
    reenter_on: date | None = None
    last_rebalance_year: int | None = None
    triggered: int = 0
    buys: int = 0
    sells: int = 0
    tier_used: set = field(default_factory=set)
    total_invested: float = 0.0
    nav_history: list = field(default_factory=list)
    twr_index: float = 1.0
    twr_history: list = field(default_factory=list)
    daily_returns: list = field(default_factory=list)


def price(day: MarketDay, cfg: Config) -> float:
    return day.adj_close if cfg.price_mode == 'adjusted_proxy' else day.close


def nav(a: Account, p: float) -> float:
    return a.cash + a.units * p


def trade(a: Account, action: str, amount: float, p: float, cfg: Config) -> None:
    """Execute at next daily close; prices adjusted by a model half spread."""
    spread = cfg.half_spread_bps / 10000.0
    if action == 'buy':
        gross = min(max(0.0, amount), a.cash)
        if gross <= cfg.fee_per_trade or gross <= 1e-10:
            return
        a.units += (gross - cfg.fee_per_trade) / (p * (1 + spread))
        a.cash -= gross
        a.buys += 1
    elif action == 'sell':
        units = min(a.units, max(0.0, amount) / p)
        if units <= 1e-10:
            return
        proceeds = units * p * (1 - spread)
        if proceeds <= cfg.fee_per_trade:
            return
        a.units -= units
        a.cash += proceeds - cfg.fee_per_trade
        a.sells += 1
    else:
        raise ValueError(action)


def rebalance_to_sixty(a: Account, p: float, cfg: Config) -> None:
    total = nav(a, p)
    target_equity = total * 0.60
    equity = a.units * p
    if equity > target_equity + 1e-9:
        trade(a, 'sell', equity - target_equity, p, cfg)
    elif equity < target_equity - 1e-9:
        trade(a, 'buy', target_equity - equity, p, cfg)


def validate_days(days: list[MarketDay]) -> None:
    if len(days) < 5:
        raise ValueError('Need >= 5 trading days')
    if any(days[i-1].date >= days[i].date for i in range(1, len(days))):
        raise ValueError('Dates must be increasing and unique')


def run_strategy(days: list[MarketDay], strategy: str, cfg: Config | None = None) -> dict:
    """Returns deterministic account history and time-weighted risk metrics.

    Strategies: plain, panic_183, static60, static60_matched, dip_buffer_new.
    static60 rebalances every calendar year irrespective of price. Buffer and
    static60_matched rebalance once per new calendar year IF price >= near_high
    * running peak. Buffer dip tiers fire once per new-high cycle.
    Each first-threshold crossing schedules a purchase of one third of *remaining*
    cash at next day's close. This is a NEW documented approximation, not legacy.
    """
    if cfg is None: cfg = Config()
    if strategy not in ('plain', 'panic_183', 'static60', 'static60_matched', 'dip_buffer_new'):
        raise ValueError('Unknown strategy')
    validate_days(days)
    a = Account()
    prev_day, prev_nav = None, 0.0
    prev_week = None
    last_date = None
    observed_weeks = -1
    rebalance_count = 0

    for idx, d in enumerate(days):
        p = price(d, cfg)
        if prev_day is not None:
            elapsed = (d.date - prev_day.date).days
            a.cash *= (1 + cfg.cash_rate) ** (elapsed / 365.25)
        dividend_cash = 0.0
        if cfg.price_mode == 'close_plus_dividends' and a.units:
            # Explicit modelling convention: credit on ex-dividend day; true cash
            # payment-date settlement must be checked before publication.
            dividend_cash = a.units * d.dividend
            a.cash += dividend_cash
        week = d.date.isocalendar()[:2]
        new_week = week != prev_week
        observed_weeks += new_week
        deposit = cfg.contribution if new_week and observed_weeks % cfg.interval_weeks == 0 else 0.0
        a.cash += deposit
        a.total_invested += deposit
        prev_week = week

        # Execute yesterday's conditional close signals at today's close.
        for command, amount in list(a.pending):
            if command == 'sell_all':
                trade(a, 'sell', a.units * p, p, cfg)
                a.triggered += 1
                a.state = 'cash_lockout'
                a.reenter_on = d.date + timedelta(days=cfg.panic_wait_days)
            elif command == 'annual_rebalance':
                rebalance_to_sixty(a, p, cfg)
                rebalance_count += 1
            elif command == 'buffer_tranche':
                trade(a, 'buy', a.cash * cfg.deploy_fraction_remaining, p, cfg)
                a.triggered += 1
        a.pending.clear()

        if strategy == 'plain':
            if deposit or dividend_cash:
                trade(a, 'buy', deposit + dividend_cash, p, cfg)
        elif strategy == 'panic_183':
            if a.state == 'cash_lockout':
                if a.reenter_on is not None and d.date >= a.reenter_on:
                    trade(a, 'buy', a.cash, p, cfg)
                    a.state = 'invested'
                    a.reenter_on = None
                    a.high = p  # reset after re-entry
            else:
                if deposit or dividend_cash:
                    trade(a, 'buy', deposit + dividend_cash, p, cfg)
                a.high = max(a.high, p)
                if a.high > 0 and p <= a.high * (1 - cfg.panic_threshold):
                    a.pending.append(('sell_all', 0.0))
                    a.state = 'pending_sale'
            # Pending sale state is considered invested for re-entry only after sale.
        elif strategy in ('static60', 'static60_matched', 'dip_buffer_new'):
            if deposit or dividend_cash:
                # 60% of contributions/distributions buy fund, rest stays cash.
                trade(a, 'buy', deposit * 0.60 + dividend_cash * 0.60, p, cfg)
            new_year = (a.last_rebalance_year is None or d.date.year > a.last_rebalance_year)
            a.high = max(a.high, p)
            should_rebalance = (new_year and (strategy == 'static60'
                           or p >= cfg.near_high * a.high))
            if should_rebalance:
                if cfg.rebalance_next_close:
                    a.pending.append(('annual_rebalance', 0.0))
                else:
                    rebalance_to_sixty(a, p, cfg)
                    rebalance_count += 1
                a.last_rebalance_year = d.date.year
            if strategy == 'dip_buffer_new':
                if p >= a.high:  # return to or exceed running high: new cycle starts
                    a.tier_used.clear()
                drawdown = 1 - p / a.high if a.high else 0
                for threshold in cfg.tiers:
                    if drawdown >= threshold and threshold not in a.tier_used:
                        a.pending.append(('buffer_tranche', 0.0))
                        a.tier_used.add(threshold)

        end = nav(a, p)
        if prev_nav > 1e-12:
            ret = (end - deposit) / prev_nav - 1.0
            if ret <= -1: ret = -0.999999
            a.twr_index *= (1 + ret)
            a.daily_returns.append(ret)
        a.twr_history.append((d.date, a.twr_index))
        a.nav_history.append((d.date, end))
        prev_nav, prev_day, last_date = end, d, d.date

    # Account metrics are separate from unitized return metrics.
    path = [v for _, v in a.twr_history]
    running_high = 0
    maxdd = 0.0
    for value in path:
        running_high = max(running_high, value)
        if running_high > 0:
            maxdd = max(maxdd, 1 - value / running_high)
    volatility = stdev(a.daily_returns) * sqrt(252) if len(a.daily_returns) > 1 else 0
    avgret = mean(a.daily_returns) if a.daily_returns else 0
    stdret = stdev(a.daily_returns) if len(a.daily_returns) > 1 else 0
    sharpe = (avgret / stdret) * sqrt(252) if stdret > 0 else None
    duration_years = (days[-1].date - days[0].date).days / 365.25
    twr_cagr = a.twr_index ** (1 / duration_years) - 1 if duration_years > 0 else 0
    return {'strategy': strategy, 'start': days[0].date.isoformat(),
            'end': days[-1].date.isoformat(), 'n_deposits': round(a.total_invested / cfg.contribution),
            'invested': round(a.total_invested, 8), 'terminal_cad': round(prev_nav, 8),
            'triggers': a.triggered, 'buys': a.buys, 'sells': a.sells,
            'rebalance_count': rebalance_count, 'twr_growth': a.twr_index, 'twr_cagr': twr_cagr,
            'twr_max_drawdown': maxdd, 'twr_volatility': volatility,
            'twr_sharpe_zero_rf': sharpe, 'history': a.nav_history,
            'twr_history': a.twr_history}


def read_csv(path: str) -> list[MarketDay]:
    """CSV requires date,close,adj_close; optional dividend (CAD per share)."""
    out = []
    with open(path, newline='', encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            if not row.get('close') or not row.get('adj_close'): continue
            out.append(MarketDay(date.fromisoformat(row['date'][:10]), float(row['close']),
                                 float(row['adj_close']), float(row.get('dividend') or 0)))
    validate_days(out)
    return out


def rolling_starts(days: list[MarketDay], years: int, end_date: date | None = None):
    """Start on first observed trading day of each month; enforce FULL horizon."""
    end_date = end_date or days[-1].date
    firsts = {}
    for i,d in enumerate(days): firsts.setdefault((d.date.year, d.date.month), i)
    for start_idx in firsts.values():
        start = days[start_idx].date
        try: anniversary = start.replace(year=start.year + years)
        except ValueError: anniversary = start.replace(year=start.year + years, day=28)
        if anniversary > end_date: continue
        end_idx = next((i for i in range(start_idx, len(days)) if days[i].date >= anniversary), None)
        if end_idx is not None and days[end_idx].date <= end_date:
            yield days[start_idx:end_idx+1]


def summarize(results: list[dict]):
    grouped = defaultdict(list)
    for r in results: grouped[(r['fund'],r['horizon'])].append(r)
    output = []
    for (fund,horizon),items in sorted(grouped.items()):
        strategies = defaultdict(dict)
        for r in items: strategies[r['start']][r['strategy']] = r
        for strat in ('panic_183', 'static60', 'static60_matched', 'dip_buffer_new'):
            diffs = []
            active_diffs = []
            triggers = 0
            wins = 0
            for record in strategies.values():
                if 'plain' not in record or strat not in record: continue
                other = record[strat]
                delta = other['terminal_cad'] - record['plain']['terminal_cad']
                diffs.append(delta)
                wins += (delta > 0)
                if other['triggers'] > 0:
                    active_diffs.append(delta)
                    triggers += 1
            if not diffs: continue
            sd = sorted(diffs)
            def percentile(q):
                v=(len(sd)-1)*q; lo=int(v); hi=min(len(sd)-1,lo+1)
                return sd[lo]+(sd[hi]-sd[lo])*(v-lo)
            output.append({'fund':fund,'horizon':horizon,'strategy':strat,
                'windows':len(diffs),'median_delta_cad':round(median(diffs),2),
                'mean_delta_cad':round(mean(diffs),2),
                'p25_delta_cad':round(percentile(.25),2),
                'p75_delta_cad':round(percentile(.75),2),
                'won_windows':wins,'triggered_windows':triggers,
                'triggered_only_median_delta_cad':round(median(active_diffs),2) if active_diffs else ''})
    return output
