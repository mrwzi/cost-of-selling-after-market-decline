# The Cost of Selling After a Market Decline

**Independent undergraduate working paper, version 3.9.5 (December 14, 2026)**  
**Author:** Mahan Heidari

This working paper backtests a defined sell-and-re-enter rule after a **20% price decline**, with the sale executed at the next trading close and re-entry no earlier than **183 calendar days** afterward. It compares the rule with uninterrupted CAD 75 weekly investments in three Canadian-listed ETFs (XIC, VFV, XEQT), across 631 complete overlapping five- and ten-year windows. A separate cash-buffer experiment compares portfolios with and without dip purchases, including illustrative fixed cash yields of 0%, 2%, and 4%.

**[Read the paper (PDF)](paper/The_Cost_of_Selling_After_a_Market_Decline_v3.9.5.pdf)**

## Findings and interpretation

The sell-and-wait strategy had a lower median ending balance in the XIC and VFV study groups, although it sometimes performed better. The dip-buying buffer showed positive median paired differences against a matched no-dip buffer in the modelled groups, but carried higher median drawdowns and different equity exposure. The analysis cannot show whether real people would follow a written plan.

## Reproducibility

- `results/` contains derived outputs and a new-vintage simulation summary.
- `code/` and `reproduction/` contain the available code and procedures.
- `verification/` contains documented input hashes, audit results, and the December 12 historical-run receipt.
- The three **original frozen input CSVs are missing** from this public package, and the reconstructed cash-buffer implementation is not the original version.
- The December 14, 2026 Yahoo Finance data were a **new vendor snapshot**, not an exact hash match for the original study. Public distribution of the raw vendor CSVs is withheld pending confirmation of redistribution rights. Reproduction requires separately obtaining an authorized price-data snapshot.
- The study has not undergone peer review, and the historical vendor prices have not been fully independently verified against a second provider.

## Academic status

This is an independent working paper, not an academic-journal article or a University of Waterloo-endorsed publication. The paper includes funding, competing-interest, and AI-assistance disclosures. It is not investment advice.

## Data-use note

Do **not** upload privately retained ETF vendor CSVs or misidentify a new data vintage as the frozen original input. All derived results should be interpreted with the assumptions in the paper.
