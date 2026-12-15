# Historical ETF price recovery & independent replication kit

**Paper:** *The Cost of Selling After a Market Decline* — v3.9.4 working-paper draft  
**Prepared:** December 14, 2026  
**Research date cutoff:** December 4, 2026 (exclusive download cutoff December 5, 2026)

## What this kit does and does not do

This kit contains the **archived research code, output CSVs, 23 unit tests, frozen input hashes, new-data downloader, original-input replay gate, and a cash-interest sensitivity calculation**. It does **not** contain the three original source price CSVs. They were not in any accessible archive or connected file we searched. They cannot be derived merely from hashes or saved summary statistics.

If the original files are recovered, `replay_frozen.py` can validate their exact bytes and rerun the archived engines in a separate temporary directory, comparing new output hashes with archived results. Otherwise `run_new_snapshot.py` requests a *fresh*, dated market-data vintage and recalculates the results without claiming that the original hashes matched.

### Option A — Reproduce exactly from original inputs (preferred)

Copy these **unchanged** files from the original research computer or backup into `original_inputs/`:

- `XIC_TO.csv` — 343,001 bytes; SHA-256 `0f6396399520eb70a16c5ed41b0ba04c143d3fab6e4bd9d21bf06f3632f9be5d`
- `VFV_TO.csv` — 182,830 bytes; SHA-256 `f9acd40ddc58899f572a075977ac18fc8bffcb3542754b11d2b107170628e4b5`
- `XEQT_TO.csv` — 96,169 bytes; SHA-256 `53b058dd47d587b1456c2a634813e984c790b7f0ed9336de45a26b6cbd3d73c2`

From this directory, run:

```powershell
py -3 check_inputs.py --data-dir original_inputs
py -3 replay_frozen.py --data-dir original_inputs
```

Only **`FROZEN_INPUTS_VERIFIED`** permits an original-data reproducibility claim. `replay_frozen.py` refuses anything else. Review `frozen_replay_output/REPLAY_REPORT.json` and test logs before drawing a conclusion.

### Option B — Obtain new genuine price files and rerun (internet required)

On Windows double-click `RUN_WINDOWS.bat`, or run:

```powershell
py -3 run_new_snapshot.py
```

This attempts to download XIC.TO, VFV.TO, XEQT.TO from Yahoo Finance's historical chart endpoint with explicit dividend and split events through the original cutoff, saves `date,close,adj_close,dividend` daily CSVs in `fresh_inputs/YYYYMMDDTHHMMSSZ/`, and generates:

- `NEW_DATA_PROVENANCE.json` — retrieval time, source URLs, row counts, event counts, hashes.
- `FILE_VERIFICATION.json` — compares downloaded bytes against the original immutable manifest.
- `new_snapshot_results/.../fresh_primary_windows.csv` — recalculated 20%-decline/183-day/next-close results.
- `new_snapshot_results/.../fresh_buffer_windows.csv` — reconstructed cash-buffer comparison at 0%, 2%, and 4% annual cash interest.
- `new_snapshot_results/.../SUMMARY.md` — fresh group medians next to the original archived medians.

**Do not describe these as original-input replication unless all three exact hashes match.** Corporate-action adjustments or revised historical data may change the totals. If Yahoo returns HTTP 429, blocks access, or cannot provide adjusted closes or dividend events, the script stops with an error. It does not invent values.

The fresh run uses the archived **reconstructed** cash-buffer implementation, not the lost original v2 cash-buffer source. Both cash-buffer and primary results are models using adjusted-close proxies, not executed trades. The 0%, 2%, 4% cash yields are illustrative fixed rates, not a matched historical bank yield.

## Confirmed checks performed on this kit

- All three original CSVs are **missing** from the supplied source archives, including the separate December 12 rerun receipt (which contains only metadata and logs).
- Archived `windows34.csv`: 6,310 rows and SHA-256 `f5de1de6a4da2c9d8b30084de4a504130e97693432a5b11ae5b49058bc590140`.
- Archived `buffer34.csv`: 1,262 rows and SHA-256 `56285f83a80ca91dc79a638994d5fd0438bbda85a20d258de1bbe51154aacb5b`.
- 7 + 10 + 6 = **23 archived synthetic code tests passed** in the current environment.
- The enhanced downloader's dividend/split event parser passed a synthetic fixture test.
- The fresh-analysis code ran all three ETF paths and six ETF/horizon group comparisons on synthetic market data; test data were immediately discarded and **must not be treated as research evidence**.
- Original-data replay gate correctly refused execution while the input files were missing.

## A newly identified source-quality limitation

The frozen data archive's `distributions_and_coverage.csv` records **0 explicit dividend events for XIC, VFV, and XEQT**. The original `download_yahoo.py` requested `events=history`, whereas the yfinance client code requests explicit `events=div,splits,capitalGains`. The issuers document actual distributions, e.g. XIC and VFV in 2026.

This **does not necessarily affect the paper's main adjusted-close proxy calculation**, where distribution adjustments may already be embedded in `adj_close`, and the program deliberately avoids double-counting dividends. But it does mean any separate *close-plus-dividends* cash-flow model relying on that zero-event field cannot be treated as independently validated. The new downloader requests dividend events explicitly and rejects a supposedly complete result with zero dividend events.

**Also:** Adjusted closes are retrospectively adjusted historical return proxies, not direct tradable market prices. A new data vintage is not guaranteed to reproduce the exact historical values.

## Data licensing and citations

Yahoo's historical-data download is subject to instrument availability and licensing. Before distributing raw CSV files publicly, verify the vendor terms; if necessary, distribute the code, original hashes, dates and a lawful retrieval method instead. Do not replace the archived original SHA-256 manifest with a new one.

Relevant public sources:
- [Yahoo Finance historical download guidance](https://ca.help.yahoo.com/kb/finance/historical-prices-adjusted-close-sln2311.html)
- [yfinance chart API event retrieval code](https://github.com/ranaroussi/yfinance/blob/main/yfinance/scrapers/history.py)
- [BlackRock XIC issuer page](https://www.blackrock.com/ca/investors/en/products/239837/ishares-sptsx-capped-composite-index-etf)
- [Vanguard Canada 2026 VFV cash distribution announcement](https://www.vanguard.ca/content/dam/intl/americas/canada/en/documents/PressRelease_June192026DistributionsEnglish.pdf)

## Scientific publishing status

**Historical input recovery: NOT COMPLETE.** The Dec 12 receipt is evidence of a prior run, but its input bytes are unavailable here. **Public independent reproduction: NOT COMPLETE until input files are supplied or a new-vintage reproduction is actually run and compared.** The v3.9.4 paper is left unchanged; do not change its empirical numbers without a completed and documented rerun.
