---
title: "The Cost of Selling After a Market Decline"
subtitle: "A backtest of weekly investing in three Canadian-listed ETFs"
author: "Mahan Heidari"
date: "December 14, 2026 · Version 3.9.5 · Independent undergraduate working paper"
keywords: [panic-selling, behavioural finance, dollar-cost averaging, pre-commitment, Canada]
lang: en-CA
---

## Abstract

Selling an ETF during a decline prevents further losses on those units while the proceeds are in cash. The investor may also miss a recovery. I examined both outcomes for a hypothetical student investing CAD 75 a week in XIC, VFV or XEQT. A closing price 20% or more below the fund's running high triggers a sale at the next trading close. The investor returns on the first trading day at least 183 calendar days after selling. I compared the resulting balances with uninterrupted weekly investing over 631 overlapping five- and ten-year periods, each observed through its anniversary.

Across the four XIC and VFV groups, the median paired difference favoured uninterrupted investing by CAD 994 to CAD 16,926. It was not worse in every case: selling finished ahead in 60 of the 191 ten-year XIC periods. For XEQT, 21 of 29 periods had no sale, leaving the overall median difference at zero. Among the eight periods with a sale, the median shortfall was CAD 762. The XIC and VFV medians remained negative when I tested 4% interest on cash, illustrative trading costs and biweekly deposits. A 25% sale threshold, however, brought both XIC medians to zero.

I also compared two portfolios that invest 60% of each weekly deposit and keep 40% in cash. In the five groups, the dip-buying portfolio had a higher median paired ending-balance difference relative to the no-dip portfolio, but deeper median drawdowns. This separate experiment assumes cash earns no interest and uses a researcher-specified rebalancing rule. The backtests describe outcomes under those rules, not whether a written plan would change a person's actual behaviour.

**Keywords:** panic-selling; behavioural finance; dollar-cost averaging; cash buffer; pre-commitment.

**JEL classifications:** G11, C63, G41.

\newpage

## 1. Introduction

Selling after a steep decline stops further losses on the units sold, but it also means missing any recovery before buying them back. Keeping a cash reserve makes it possible to buy after prices fall, but that cash misses gains when prices rise. For a weekly investor, the dates of deposits matter too.

I use a CAD 75 weekly deposit so the cost of each rule can be reported in dollars. For each historical period, I calculated the balance from continuing to buy and the balance from selling after a 20% drop, holding cash for 183 days and reinvesting. I tested execution timing and interest on cash, then examined purchases made from a separate cash reserve. Within each comparison, both strategies receive the same contributions. Any difference in their final balances therefore comes from how the money is invested under the stated rules.

Writing down “stay invested” changes nothing in the simulation if the investor follows that instruction. Price data can show what happens under either trading rule. It cannot show whether having the instruction would stop someone from selling during a real downturn.

## 2. Related literature

### 2.1 Investor returns and selling during downturns

Morningstar compares what the average invested dollar earned with the returns earned by the funds themselves. For the decade ending in 2024, the estimated annual return on the average dollar invested in U.S. funds was 7.0%, compared with 8.2% for the funds themselves (Ptak 2025). For the decade ending in 2025, the figures were 8.7% and 9.9% (Ptak 2026). Those figures reflect the timing and size of money flowing into and out of funds. Fulkerson et al. (2026) argue that the full 1.2-percentage-point gap is not a measure of poor timing. Their separate estimate attributes about 0.10 percentage points per year to investors’ timing decisions for the 2015–2024 sample. Neither study measures the cost of this paper's specific sale rule.

Elkind et al. (2022) examined 653,455 brokerage accounts from 298,556 households. They defined a panic sale as a 90% reduction in an account's equity assets within a month, with trades explaining at least half the reduction. Such sales were more common in sharp market downturns. My rule is different: a 20% fall from a fund's running high triggers a sale at the next trading close. It does not estimate how frequently real investors panic-sell. Kaminski and Lo (2014) likewise show that stop-loss outcomes depend on what prices do next. Staying in cash can help if the market keeps falling and hurt if it rebounds first.

\Needspace{16\baselineskip}

### 2.2 Cash reserves and written rules

\Needspace{10\baselineskip}

Cash arriving weekly is different from cash already available at the start. Finlay and Zorn (2023) found that investing a lump sum immediately usually beat spreading it over several months. Here, the investor has no initial lump sum; CAD 75 arrives each week. A separate question is whether to invest the full deposit or set some aside for later purchases. Bonini, Shohfi, and Simaan (2024) report that outcomes from buying dips depend on starting market conditions. I therefore compare two buffer portfolios that initially invest and retain the same proportions of each deposit. Only one uses the reserve to buy after declines.

The evidence on written plans comes from situations that are not directly comparable. Kato (2022) tested several interventions before a simulated market crash with 1,310 U.S. participants. The study did not find statistically significant effects for the interventions it examined. Thaler and Benartzi (2004) studied commitments to raise retirement savings, while Sheeran et al. (2025) reviewed 'if–then' plans across many behaviours. None of these studies shows whether a Canadian student would follow a written instruction to hold an ETF during a real decline.

## 3. Method

### 3.1 Investor and market data

The investor starts with no initial lump sum and contributes CAD 75 on the first observed trading day of each ISO calendar week. Purchases may include fractional ETF units. The baseline has no commissions, bid–ask spreads, trading taxes or withdrawals. To compare the full price histories consistently, I assume no taxes even for the years before TFSAs existed in 2009. This assumption does not represent any person's TFSA eligibility or contribution room (Canada Revenue Agency n.d.).

The Yahoo Finance snapshot was downloaded on December 7, 2026 and includes prices through December 4. Usable data begin on February 22, 2001 for XIC, November 8, 2012 for VFV and August 14, 2019 for XEQT. These are the first usable prices in the downloaded data, not the funds' launch dates. Until November 15, 2005, XIC tracked the S&P/TSX 60 Capped Index rather than its current S&P/TSX Capped Composite Index (BlackRock n.d.). Its earlier returns therefore reflect a different benchmark. Each paired comparison uses the same fund and dates.

I use daily adjusted closing prices as Canadian-dollar proxies for total returns. Yahoo Finance states that these prices are adjusted for splits and dividend distributions (Yahoo Finance Help n.d.). I exclude rows with missing closing or adjusted-closing prices rather than estimating them. I do not add distributions separately because the adjusted series already reflects them. The input checks reject non-positive or non-finite prices and dates out of order. Because the ETF prices are quoted in Canadian dollars, no separate foreign-exchange conversion is applied. Adjusted prices are not actual trade quotes, nor do they show when distributions arrived in a brokerage account. Nine recent unadjusted closes agreed with Twelve Data (2026) to the cent, but the full adjusted history has not been independently checked.

\Needspace{13\baselineskip}

### 3.2 The trading rules and windows

**Table 1. Trading rules**

| Rule | Weekly contribution | Sale and re-entry |
| --- | --- | --- |
| Uninterrupted / written rule | Invest CAD 75 in the fund | No price-triggered sale. Writing the rule down does not create a different simulated strategy. |
| Sell after a 20% drop (primary) | Invest CAD 75 while holding the fund; retain new deposits in cash on the sale date and during the lockout | Observe a close at least 20% below the running high; sell on the next trading close. Reinvest on the first trading day on or after 183 calendar days from the sale. Reset the running high at re-entry. |
| Same-close (legacy) | Invest during the holding period | The same adjusted close triggers and prices the sale. |
| Interest variants | As under the relevant execution convention | Cash earns 4% annually, compounded over elapsed calendar days. |

Note. Scheduled purchases, holiday handling and lockout dates use observed trading sessions.

Each period begins on the first observed trading day of a month. To measure five or ten years of investing, I value the account at the last observed close on or before the relevant anniversary. Periods are included only if that anniversary falls within the price series, leaving 631 complete periods. An earlier version counted 633 by including two ten-year periods beginning January 3, 2017 (one XIC, one VFV) even though their data stopped 30 days early. Their results remain in the replication files. XEQT has no ten-year comparison. Many of these periods overlap, so they are not independent observations.

For each period, I subtract the uninterrupted-investing balance from the sale-rule balance. Positive values favour selling; negative values favour staying invested. Differences of half a cent or less are treated as ties, usually because no sale occurred. I report medians for all periods and separately for periods when the rule actually sold. The 25th and 75th percentiles summarize the observed spread. They are not forecast confidence intervals.

\Needspace{13\baselineskip}

### 3.3 Cash-buffer comparison: a separate experiment

I could not recover the earlier cash-buffer code. Rather than treat its results as independently reproduced, I defined a new experiment. Both portfolios invest CAD 45 of each weekly deposit and keep CAD 30 in cash. In each calendar year, the first close within 5% of the fund's running high signals a rebalance to 60% equity. The rebalance is executed at the next close using that day's price. The earlier same-close convention is tested separately.

Only the dip-buying portfolio makes extra purchases. When the fund first falls 10%, 20% or 30% from its running high, that portfolio buys at the following close using one-third of its available cash. Each threshold can be used once before the fund returns to, or rises above, the high. If more than one threshold is crossed at once, the purchases are made in stages, each using one-third of the cash remaining.

\Needspace{10\baselineskip}

Both portfolios start with the same contribution split and annual rebalancing rule, but their equity holdings can diverge after dip purchases. The 5% near-high rebalance condition, 10%/20%/30% dip thresholds and one-third purchase fractions are specified examples, not parameters shown to be optimal or calibrated to an investor. The original comparison assumes 0% cash interest (Table 5). Appendix C reports a separate fresh-price replay at 2% and 4% fixed annual cash yields. Table 4 tests interest on cash for the sale rule, not this buffer comparison. The experiment covers 631 complete periods. For a non-trading-day anniversary, the buffer experiment ends at the next observed close; the sale-rule experiment uses the previous close. Because the ending dates may differ, I report the two experiments separately.

For drawdown, I first remove each day's new deposit when calculating the portfolio's daily return. I then track the largest peak-to-trough decline in the resulting time-weighted index. This is not the same as measuring the decline in the account's raw dollar balance, which can be affected by new contributions.

## 4. Results

### 4.1 Selling after a 20% decline

**Table 2. Primary next-close balances and paired differences**

| Fund / horizon | N | Sales | Wins | Median hold | Median difference | Median in sale windows |
| --- | --- | --- | --- | --- | --- | --- |
| XIC / 5y | 251 | 215 | 45 | $23,990 | −$994 | −$1,360 |
| XIC / 10y | 191 | 191 | 60 | $56,387 | −$9,396 | −$9,396 |
| VFV / 5y | 110 | 81 | 1 | $28,522 | −$2,653 | −$3,430 |
| VFV / 10y | 50 | 50 | 0 | $85,003 | −$16,926 | −$16,926 |
| XEQT / 5y | 29 | 8 | 0 | $29,136 | $0 | −$762 |

Note. Canadian dollars; next-close execution, no interest. N is the number of windows. Hold means uninterrupted investing. Sales counts windows with at least one sale. Wins exceed half a cent; absolute differences at or below half a cent are ties. Columns of medians are computed separately.

\Needspace{7\baselineskip}

Every XIC and VFV group had a negative median, but the sale rule did better in some XIC periods. For VFV, the five-year group contained one win and 29 ties, while the ten-year group had no wins. XEQT is different because the rule never sold in 21 of its 29 periods. That leaves its overall median at zero, even though all eight periods with a sale ended behind uninterrupted investing.

\Needspace{17\baselineskip}

**Figure 1. The median across all windows and among windows with a sale**

\begin{center}\includegraphics[width=0.87\linewidth]{panic-results-monochrome.pdf}\end{center}

Note. The two medians coincide where every window triggered a sale. Values are given in Table 2.

### 4.2 Full-history illustration

\Needspace{9\baselineskip}

**Table 3. Legacy same-close full-history illustrations**

| Fund | Deposits | Total paid in | Uninterrupted | Sale rule | Difference |
| --- | --- | --- | --- | --- | --- |
| XIC | 1,346 | $100,950 | $425,887 | $341,545 | −$84,342 |
| VFV | 735 | $55,125 | $178,670 | $133,595 | −$45,075 |
| XEQT | 382 | $28,650 | $49,855 | $48,267 | −$1,588 |

Note. Legacy same-close timing, zero interest. Each fund begins at its own first available quote. Canadian dollars, rounded.

Table 3 retains the earlier same-close results for each fund's full available history. The primary next-close results for fixed-length periods appear in Table 2. These balances cannot rank the ETFs because the funds have different start dates and contribution totals. In eight of the nine sale episodes listed in Appendix A, the adjusted price was higher at re-entry. The exception was XIC in September 2008; its adjusted price fell another 25.4% before the investor bought back in. These price moves are not the same as final account differences, because weekly deposits continue and further trades may occur.

\Needspace{13\baselineskip}

### 4.3 Execution, interest and window length

\Needspace{8\baselineskip}

**Table 4. Sensitivity of the median paired difference**

| Fund / horizon | Legacy timing, 0% | Next close, 0% | Next close, 4% | Trading costs | Biweekly |
| --- | --- | --- | --- | --- | --- |
| XIC / 5y | −$946 | −$994 | −$820 | −$949 | −$983 |
| XIC / 10y | −$7,937 | −$9,396 | −$8,406 | −$9,249 | −$9,416 |
| VFV / 5y | −$3,140 | −$2,653 | −$2,351 | −$2,577 | −$2,674 |
| VFV / 10y | −$20,221 | −$16,926 | −$14,888 | −$16,695 | −$16,966 |
| XEQT / 5y | $0 | $0 | $0 | $0 | $0 |

Note. Canadian dollars, 631 complete windows. Legacy timing means same-close execution. The illustrative cost variant charges CAD 1 for each executed purchase or sale and applies an adverse 5-basis-point half-spread to buys and sales in both strategies. The biweekly variant contributes CAD 150 in alternate observed ISO weeks. Costs and biweekly scenarios use next-close sales and 0% interest.

Under the assumed 4% cash rate, the XIC and VFV median shortfalls became smaller but stayed negative. Illustrative trading costs and a CAD 150 biweekly deposit schedule also left the medians negative. Some biweekly periods receive CAD 75 more than their weekly counterparts; within any one scenario, however, the sale and uninterrupted strategies receive the same deposits. Removing the two incomplete ten-year periods made the legacy same-close XIC and VFV medians slightly more negative. Appendix B varies the decline threshold and the time spent in cash, one at a time. Those checks were exploratory, not a search for a best-performing rule.

### 4.4 Adding dip purchases to a cash-buffer portfolio

\Needspace{9\baselineskip}

**Table 5. Cash-buffer results with next-close annual rebalancing**

| Fund / horizon | N | Dip minus no-dip | No-dip median drawdown | Dip median drawdown | Dip minus uninterrupted |
| --- | --- | --- | --- | --- | --- |
| XIC / 5y | 251 | +$490 | 18.9% | 20.5% | −$1,215 |
| XIC / 10y | 191 | +$2,984 | 22.8% | 27.6% | −$4,644 |
| VFV / 5y | 110 | +$679 | 16.8% | 20.7% | −$3,240 |
| VFV / 10y | 50 | +$3,887 | 16.9% | 20.7% | −$18,247 |
| XEQT / 5y | 29 | +$817 | 11.6% | 12.7% | −$3,478 |

Note. N is the number of windows. Terminal differences are paired medians in Canadian dollars. Drawdown is the median of each window’s largest time-weighted decline. This original-vintage table assumes 0% interest in both portfolios. Appendix C separately reports a December 14, 2026 fresh-data replay at 0%, 2% and 4% cash yields. The matched contribution split does not imply matched equity exposure.

\Needspace{10\baselineskip}

The median paired difference favoured dip buying over the no-dip cash portfolio in all five groups. The dip-buying portfolio also had a deeper median drawdown because its purchases increased equity exposure during declines. Against uninterrupted investing, though, its median ending-balance difference was still negative in every group. Because the strategies do not hold the same amount of equity over time, this comparison does not prove a benefit from timing at equal risk. The preferred strategy would also depend on an investor's need for cash and ability to tolerate losses. Using same-close rather than next-close annual rebalancing did not reverse these median patterns. A later replay using new vendor prices found positive median differences under fixed 2% and 4% cash yields in all five groups, but the differences became smaller as the cash rate increased (Appendix C).

## 5. Discussion

In most XIC and VFV periods, the sell-and-wait rule finished behind uninterrupted weekly investing. Not every period followed that pattern: holding cash helped during some XIC declines. The trigger itself mattered as well. At a 25% decline threshold, both XIC medians were zero; with a 15% trigger, all 29 XEQT periods included a sale, up from eight. Because most periods overlap and share the same market events, the 631 windows are descriptive historical comparisons, not 631 independent tests. Their win rates are not estimates of future probabilities, and I do not calculate standard errors or statistical significance from them.

The two buffer portfolios start with 60% of each contribution in equities and 40% in cash. Only the dip portfolio buys extra units after a fall. That produced a larger median ending balance than the no-dip portfolio, alongside a deeper median drawdown. Since the dip purchases also increase equity exposure, the comparison cannot separate a timing advantage from the effect of holding more equities. A fresh-price replay found that the positive paired medians survived fixed 2% and 4% cash yields, but this does not establish the outcome under actual year-by-year yields or different rebalancing and purchase thresholds. Nor does it separate timing from the extra equity exposure.

Price simulations cannot tell us whether a written plan changes a person's decisions. That requires a separate behavioural study. For example, a separate study could randomly assign participants to a written-plan group or a control group, give both the same market scenarios and define the outcome measure in advance. Such a study would need the applicable ethics review. Even then, choices in an experiment might differ from decisions involving real savings.

## 6. Limits and verification

**Market data and execution.** The earlier same-close model uses the closing price to both trigger and price a sale, although an investor cannot know that price beforehand. The main results now use the next observed close for sales and annual cash-buffer rebalancing. Adjusted closing prices are not executable market quotes. Settlement, actual fees and actual cash yields were not reconstructed; the sensitivity tests use assumed costs and rates instead. An independent source matched nine recent unadjusted closes, but older observations, the full adjusted series and distribution payment dates were not verified. Personal taxes and TFSA contribution-room limits are also excluded. In its original baseline, the cash-buffer model holds 40% of new deposits in a zero-yield reserve before any additional dip purchases. Historical Canadian short-term cash yields varied; the Bank of Canada publishes government Treasury-bill yield series that could support a future time-varying-rate test (Bank of Canada n.d.). The additional 2% and 4% fixed-cash-yield tests are reported in Appendix C; time-varying historical yields and buffer transaction-cost sensitivity were not tested. The observed advantage over the no-dip buffer portfolio remains conditional on the model rules and equity exposure.

\Needspace{9\baselineskip}

**Sample and inference.** I selected three funds covering different equity markets rather than a random ETF sample. This selection and the need for available price histories may introduce selection or survivorship bias. XEQT has a short history, VFV does not cover the 2008 crisis, and XIC changed its benchmark in 2005. Their holdings and currency exposures also differ. The dollar figures are not inflation-adjusted. I report no p-values, causal estimates or forecasts. I also do not rank the three ETFs as investments.

\Needspace{12\baselineskip}

**Replication and verification.** A December 12 receipt reports an original-input rerun; its recorded input hashes and resulting scenario-file hashes match the archive. The original price files themselves are not supplied for another exact-input run. On December 14, fresh Yahoo Finance data were used to repeat the analysis: all 631 primary windows matched by dates, none changed outcome classification, and the five group medians differed by less than CAD 0.02. The two newly generated result files also reproduced byte-for-byte when I ran the code again. Appendix C gives details. These computational checks do not validate every vendor price, recover the original buffer implementation, or test real investor behaviour.

## 7. Conclusion

Across the historical XIC and VFV periods, selling after a 20% decline and remaining in cash for 183 days usually produced a lower ending balance than continuing to invest each week. The XIC and VFV medians remained negative with 4% interest on cash, illustrative trading costs and biweekly contributions. Selling finished ahead in some XIC periods. Changing the sale threshold also affected the results. For XEQT, the overall median was zero largely because the rule did nothing in 21 periods; all eight periods with a sale finished behind. For these historical prices and trading rules, missing a recovery sometimes had a substantial cost. The backtest does not tell us whether a written plan would stop someone from selling.

## 8. Declarations and availability

**Status.** Independent undergraduate working paper, prepared for public release. The University of Waterloo affiliation identifies the author's student status only. This paper has not been peer-reviewed, published in an academic journal, or endorsed by the university. It is not investment advice.

**Funding.** The author received no specific financial support, grant, or sponsorship for this research.

**Competing interests.** The author develops and operates a cryptocurrency dollar-cost-averaging (DCA) platform. The platform was not evaluated in this research, but the interest is disclosed because the study addresses investing and market-timing strategies.

**AI assistance.** AI tools supported literature searches, manuscript drafting and editing, code review, and simulation reconstruction and checks. The author remains responsible for examining the sources and calculations, interpreting the results and approving the final manuscript.

**Ethics.** The study uses fund price series and no human-participant records.

**Data availability.** The original frozen CSVs remain unavailable for redistribution. A December 14, 2026 Yahoo Finance download supplies a separate XIC/VFV/XEQT dataset through December 4, with documented SHA-256 hashes; all three differ from the original inputs. It is retained in the private reproducibility bundle, subject to applicable vendor redistribution terms. Appendix C reports its results. The earlier receipt, input hashes and archived outputs remain in the accompanying evidence.

**Code availability.** The supplement contains the available research code, reconstructed buffer model, tests, outputs, input hashes, rerun receipt and fresh-vintage replay instructions. The new-data calculations can be repeated from the December 14 CSVs; an exact original-input rerun still requires the older frozen files. The original buffer implementation remains unavailable. Code: https://github.com/mrwzi/cost-of-selling-after-market-decline. No DOI has been assigned.

## References

\begingroup
\fontsize{10.7}{12.6}\selectfont

Bank of Canada. n.d. “Selected Treasury Bill Yields.” Accessed December 14, 2026. [Historical yield data](https://www.bankofcanada.ca/rates/interest-rates/t-bill-yields/).

BlackRock. n.d. “iShares Core S&P/TSX Capped Composite Index ETF: Fund Fact Sheet.” Accessed December 7, 2026. [Fund fact sheet](https://www.blackrock.com/ca/individual/en/literature/fact-sheet/xic-ishares-core-s-p-tsx-capped-composite-index-etf-fund-fact-sheet-en-ca.pdf).

Bonini, Stefano, Thomas Shohfi, and Majeed Simaan. 2024. “Buy the Dip?” *European Financial Management* 30 (4): 2033–70. https://doi.org/10.1111/eufm.12465.

Canada Revenue Agency. n.d. “About the Tax-Free Savings Account (TFSA).” Accessed December 7, 2026. [Canada.ca](https://www.canada.ca/en/revenue-agency/services/tax/registered-plans-administrators/tax-free-savings-account/tax-free-savings-account-tfsa/about-tax-free-savings-account-tfsa.html).

Elkind, Daniel, Kathryn Kaminski, Andrew W. Lo, Kien Wei Siah, and Chi Heem Wong. 2022. “When Do Investors Freak Out? Machine Learning Predictions of Panic Selling.” *Journal of Financial Data Science* 4 (1): 11–39. [MIT Open Access Articles](https://dspace.mit.edu/entities/publication/1503d6f7-5a75-4c09-b891-5525e11b4311).

Finlay, Megan, and Josef Zorn. 2023. *Cost Averaging: Invest Now or Temporarily Hold Your Cash?* Vanguard Research. [Report](https://corporate.vanguard.com/content/dam/corp/research/pdf/cost_averaging_invest_now_or_temporarily_hold_your_cash.pdf).

Fulkerson, Jon, Bradford Jordan, Timothy Riley, and Qing Yan. 2026. “Bad Timing Does Not Cost Investors 15% of Their Funds’ Returns: An Examination of Morningstar’s ‘Mind the Gap’ Study.” *Financial Analysts Journal* 82 (3): 34–42. https://doi.org/10.1080/0015198X.2026.2657253.

Kaminski, Kathryn M., and Andrew W. Lo. 2014. “When Do Stop-Loss Rules Stop Losses?” *Journal of Financial Markets* 18: 234–54. https://doi.org/10.1016/j.finmar.2013.07.001.

Kato, Seiya. 2022. “Staying Strong During the Market Storm: Pre-Crash Interventions to Reduce Panic Selling.” Working paper, SSRN. https://doi.org/10.2139/ssrn.4230281.

Ptak, Jeffrey. 2025. *Mind the Gap 2025: The More Investors Trade, the Less They Make.* Morningstar. [Report](https://www.morningstar.com/content/cs-assets/v3/assets/blt9415ea4cc4157833/blt2c5c4d9171638c42/Mind_the_Gap_US_2025.pdf).

Ptak, Jeffrey. 2026. *Mind the Gap 2026: US Stock Fund Investors Made History; Crypto Mavens Stumbled.* Morningstar. [Report](https://www.morningstar.com/content/cs-assets/v3/assets/blt9415ea4cc4157833/blt852a4301adc2f5db/US_Mind_the_Gap_2026.pdf).

Sheeran, Paschal, Olivia Listrom, and Peter M. Gollwitzer. 2025. “The When and How of Planning: Meta-Analysis of the Scope and Components of Implementation Intentions in 642 Tests.” *European Review of Social Psychology* 36 (1): 162–94. https://doi.org/10.1080/10463283.2024.2334563.

Thaler, Richard H., and Shlomo Benartzi. 2004. “Save More Tomorrow: Using Behavioral Economics to Increase Employee Saving.” *Journal of Political Economy* 112 (S1): S164–87. https://doi.org/10.1086/380085.

Twelve Data. 2026. “Historical Data for XIC, VFV, and XEQT on the TSX.” Accessed December 7, 2026. [XIC](https://twelvedata.com/markets/587484/etf/tsx/xic/historical-data), [VFV](https://twelvedata.com/markets/106781/etf/tsx/vfv/historical-data), [XEQT](https://twelvedata.com/markets/316961/etf/tsx/xeqt/historical-data).

Yahoo Finance. 2026. “Historical Data for XIC.TO, VFV.TO, and XEQT.TO.” Accessed December 7, 2026. [XIC](https://finance.yahoo.com/quote/XIC.TO/history/), [VFV](https://finance.yahoo.com/quote/VFV.TO/history/), [XEQT](https://finance.yahoo.com/quote/XEQT.TO/history/).

Yahoo Finance Help. n.d. “What Is the Adjusted Close?” Accessed December 14, 2026. [Yahoo Help](https://help.yahoo.com/kb/SLN28256.html).

\endgroup
\clearpage

## Appendix A. Full-history sale episodes

\Needspace{11\baselineskip}

**Table A1. Nine legacy same-close full-history sale and re-entry dates**

| Fund | Sale date | Re-entry date | Adjusted-close change |
| --- | --- | --- | --- |
| XIC | 2001-09-21 | 2002-03-25 | +18.4% |
| XIC | 2002-07-22 | 2003-01-21 | +7.8% |
| XIC | 2008-09-17 | 2009-03-19 | −25.4% |
| XIC | 2011-10-03 | 2012-04-03 | +11.1% |
| XIC | 2016-01-15 | 2016-07-18 | +22.2% |
| XIC | 2020-03-11 | 2020-09-10 | +15.6% |
| VFV | 2020-03-12 | 2020-09-11 | +29.0% |
| VFV | 2022-06-13 | 2022-12-13 | +13.5% |
| XEQT | 2020-03-12 | 2020-09-11 | +27.7% |

Note. This is the change in the fund’s adjusted close while the model held cash, not an account return or a forecast.

\Needspace{14\baselineskip}

## Appendix B. Alternative triggers and re-entry delays

\Needspace{8\baselineskip}

**Table B1. Median ending-balance difference from uninterrupted investing**

| Fund / horizon | 20%, 183 days | 15% decline | 25% decline | 90-day wait | 365-day wait |
| --- | --- | --- | --- | --- | --- |
| XIC / 5y | −994 | −1,294 | 0 | −843 | −1,942 |
| XIC / 10y | −9,396 | −6,087 | 0 | −7,101 | −15,194 |
| VFV / 5y | −2,653 | −3,148 | −874 | −1,760 | −3,891 |
| VFV / 10y | −16,926 | −16,260 | −11,837 | −11,670 | −25,188 |
| XEQT / 5y | 0 | −5,266 | 0 | 0 | 0 |

Note. Canadian dollars. All variants use the 631 complete windows, next-close execution and zero cash interest. Only one parameter changes at a time. The median includes windows with no sale.


\clearpage

## Appendix C. Fresh-vintage data reproduction and cash-interest sensitivity

The analysis below uses Yahoo Finance adjusted-close data downloaded on December 14, 2026, retaining observations through December 4. The five primary results were recalculated using the same documented rules as the original study. The three CSV hashes differ from the December 7 frozen dataset; therefore, this is a separately identified new-data reproduction, not an exact rerun of the original files. The baseline Table 2 numbers are preserved.

\Needspace{10\baselineskip}

**Table C1. Main paired medians: original vs. December 14 data snapshot**

| Fund / horizon | Windows | Original (CAD) | New data (CAD) | New minus original (CAD) |
| --- | ---: | ---: | ---: | ---: |
| XIC / 5y | 251 | −994.24 | −994.24 | −0.01 |
| XIC / 10y | 191 | −9,396.17 | −9,396.18 | −0.02 |
| VFV / 5y | 110 | −2,653.29 | −2,653.30 | −0.01 |
| VFV / 10y | 50 | −16,926.32 | −16,926.34 | −0.02 |
| XEQT / 5y | 29 | 0.00 | 0.00 | 0.00 |

Note. Differences use unrounded values before display rounding. All five group-level medians have the same whole-dollar values as the earlier study. Every primary window matched by fund, start and end date; no window changed its win/loss/tie classification. The maximum change to an individual paired difference was about CAD 0.10.

\Needspace{10\baselineskip}

**Table C2. Cash-buffer median paired differences under fixed annual cash yields**

| Fund / horizon | N | Cash at 0% | Cash at 2% | Cash at 4% |
| --- | ---: | ---: | ---: | ---: |
| XIC / 5y | 251 | +$490 | +$434 | +$359 |
| XIC / 10y | 191 | +$2,984 | +$2,386 | +$1,847 |
| VFV / 5y | 110 | +$679 | +$595 | +$514 |
| VFV / 10y | 50 | +$3,887 | +$3,564 | +$3,212 |
| XEQT / 5y | 29 | +$817 | +$796 | +$775 |

Note. Median of dip-buffer ending balance minus the matched no-dip buffer ending balance, in Canadian dollars. Both portfolios earn the same fixed cash rate, compounded over elapsed days. These tests use the *reconstructed* buffer code and the December 14 fresh-price vintage, not the unrecovered original buffer code. Positive medians persist but narrow as the assumed interest rate rises. Dip buying also has a deeper median drawdown in each group and does not have equity exposure matched to the no-dip portfolio. Rates are scenarios, not actual historical cash yields. Taxes and buffer trading costs are omitted.

**Fresh-data provenance.** The snapshot has 6,476 XIC observations (103 dividend events), 3,532 VFV observations (55 events) and 1,836 XEQT observations (29 events). The input CSVs use `date`, `close`, `adj_close` and `dividend` fields. The simulations use adjusted closes as a total-return proxy; they do not separately credit dividend cash flows in this mode. The new original-input mismatch was confirmed by recomputing SHA-256 digests from the downloaded files, and all 23 archived unit tests passed in the current review. These checks do not independently verify every historical adjusted price against a second vendor.
