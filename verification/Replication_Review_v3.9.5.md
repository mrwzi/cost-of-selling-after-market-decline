# Fresh-vintage replication review — v3.9.5

**Checked:** December 14, 2026  
**Source:** The user-uploaded `Original_Data_Recovery_and_Replication_Kit (2).zip`.

## Verdict

**Fresh-data computational reproduction: PASS for the supplied documented model.** The uploaded archive contains three genuine-looking Yahoo Finance historical datasets with reproducible SHA-256 digests, the replay code and the newly generated detailed outputs. I ran the replay again locally and obtained **byte-identical** primary and buffer CSV output files. Independently aggregating the result CSVs also reproduced all 5 primary medians and all 15 cash-interest median summaries. The 23 archived unit tests pass in the current environment.

**Exact original-input replication: NOT complete.** None of the three new CSV hashes matches the archived December 7 frozen-input hashes. The frozen historical CSV bytes are still absent. The archived original buffer implementation is also not available. This new-data reproduction is meaningful confirmation but should **not** be called independent proof that the original prices and dividend adjustments were correct.

## Fresh source-data audit

| Fund | Records | Nonzero dividend events | Date range | Fresh hash matches provenance? | Matches archived frozen hash? |
|---|---:|---:|---|---|---|
| XIC.TO | 6,476 | 103 | 2001-02-22 to 2026-12-04 | Yes | **No** |
| VFV.TO | 3,532 | 55 | 2012-11-08 to 2026-12-04 | Yes | **No** |
| XEQT.TO | 1,836 | 29 | 2019-08-14 to 2026-12-04 | Yes | **No** |

All input files had increasing dates, valid positive close and adjusted-close fields, no missing values, and nonnegative dividend fields. The available metadata identifies the Yahoo Finance historical chart endpoint; that metadata has not been independently authenticated against a second vendor.

## Original-vs-fresh primary results

| Fund / horizon | Complete windows | Windows with sale | Wins | Original median (CAD) | Fresh median (CAD) | Difference in CAD (unrounded) |
|---|---:|---:|---:|---:|---:|---:|
| XIC / 5 years | 251 | 215 | 45 | −994.2361 | −994.2440 | −0.0078 |
| XIC / 10 years | 191 | 191 | 60 | −9,396.1672 | −9,396.1835 | −0.0163 |
| VFV / 5 years | 110 | 81 | 1 | −2,653.2915 | −2,653.2965 | −0.0050 |
| VFV / 10 years | 50 | 50 | 0 | −16,926.3230 | −16,926.3420 | −0.0190 |
| XEQT / 5 years | 29 | 8 | 0 | 0.0000 | 0.0000 | 0.0000 |

The window date identifiers match **631/631** between the archived original output and the fresh replay. No win/loss/tie classification or sale count changed. The largest individual-window change in paired outcome was approximately **CAD 0.10053**, not zero. All five group medians round to the original whole-dollar values.

### Additional full-history cross-check

Replaying the legacy same-close full-history account on the fresh series reproduced the **same nine sale/re-entry dates** and the same balances **when rounded to the nearest dollar**. On the unrounded figures, XIC's sale-rule terminal balance was **CAD 341,544.74**, compared with the historical reference **CAD 341,544.90** (a change of about **−CAD 0.16**); VFV differed by about **+CAD 0.03**, and XEQT by less than one cent. All three uninterrupted terminal balances differed by less than one cent. The archived `replication.py` entry point intentionally refuses to proceed when any legacy balance differs by CAD 0.10 or more, so that strict old-vintage guard stopped on fresh-data XIC. Direct execution of its unmodified `run()` engine produced the values above. This is an expected vintage-comparison guard, not evidence that the fresh 631-window replay failed. The paper's original rounded Table 3 values remain correct to the dollar.

## Cash-buffer sensitivity on the fresh data

All values are **median dip-portfolio balance minus matched no-dip cash-buffer portfolio balance, in CAD**.

| Fund / horizon | 0% annual cash yield | 2% | 4% |
|---|---:|---:|---:|
| XIC / 5 years | +490.44 | +434.33 | +359.08 |
| XIC / 10 years | +2,984.06 | +2,385.81 | +1,846.98 |
| VFV / 5 years | +679.22 | +595.15 | +514.33 |
| VFV / 10 years | +3,887.01 | +3,564.10 | +3,211.57 |
| XEQT / 5 years | +816.73 | +796.38 | +774.64 |

These include **1,893 detailed buffer rows**, corresponding to 631 windows at each of the three assumed interest rates. Positive medians persist as the cash rate increases, but their magnitudes fall. The dip portfolio has a deeper median time-weighted drawdown than the matched no-dip buffer in every group and rate scenario. Rates are fixed assumptions, not historical Canadian cash yields; cash-buffer returns do not incorporate explicit fees or taxes. Different average equity exposure also prevents the comparison from isolating a pure market-timing benefit.

## Reproduction run performed

1. Extracted user-uploaded ZIP, retained original CSV bytes and provenance.
2. Independently recalculated hashes and schema checks on all three inputs.
3. Ran `replicate_fresh.py` again on the same extracted daily-price CSVs, without redownloading or altering them.
4. Confirmed that both detailed result CSVs were **byte-for-byte identical** to the files produced on Windows: `fresh_primary_windows.csv`, `fresh_buffer_windows.csv`.
5. Independently computed medians, drawdowns, win counts and original-vs-fresh per-window comparisons from the CSVs, using a separate audit script rather than trusting summary text.
6. Ran the archived 7 + 10 + 6 synthetic tests, all passing.

The copied `SUMMARY.md` was not byte-identical due only to Windows line-ending / legacy code-page encoding differences; the **numeric data files were byte-identical**. Numeric groups within `REPORT.json` match exactly; its generation time and original Windows path naturally differ.

## Publication limitations

- Fresh prices are from a new Yahoo vendor vintage; they are not the archived exact-input dataset.
- The same available model code was rerun; no separate independent implementation reconstructed every strategy from first principles in this session.
- A receipt documents an earlier original-input rerun but does not provide the original price files for a new external audit.
- Dividend-event columns are now populated. The primary backtest uses adjusted-close return proxies; it does **not** also pay dividend cash separately, avoiding double-counting. The adjustment history and unusual reported split events still need a second-vendor or issuer audit before claiming source-price verification.
- The cash-buffer model is an explicitly reconstructed replacement for missing original code. Cash yields are hypothetical constants, and results do not prove causal effects, future performance or actual investor compliance.
- Yahoo Finance data redistribution may be subject to provider terms; do not publicly republish the raw CSVs without checking permissions.

**Action:** v3.9.5 adds a new Appendix C and updates the now-outdated cash-interest and data-availability descriptions without changing the originally reported primary tables. This is the strongest supported presentation of the present evidence.
