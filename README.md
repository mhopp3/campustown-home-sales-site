# College-town home sales

A data-driven overview of sale prices, market timing and property taxes across 18 college-town cities and 11 campus areas.

## Site

The page reads `data/analysis_summary.json`, a compact summary generated from the full CSV. Q1-Q6 always show full-dataset results and are not affected by site filters. GitHub Pages publishes the repository root at <https://mhopp3.github.io/campustown-home-sales-site/>.

## Rebuild the summary

From the repository root, run:

```sh
python3 scripts/build_analysis.py
```

The script uses only the Python standard library and writes `data/analysis_summary.json`. Commit the generated summary with the script when the source data or analysis changes. Do not edit the five source dataset files.

## Data notes

A valid sale price is $10,000-$5,000,000 inclusive. Q1, Q3, Q4, Q5 and Q6 use valid prices; Q2 intentionally uses all sale prices. Cities are grouped by city and state. Campus areas use the `university` column. Q4 uses the year from `sale_date`; Q5 is contract date minus list date and excludes rows missing either date; Q6 uses rows with a valid price and annual tax greater than $0 but less than 10% of the sale price. Repeated street addresses are retained; `listing_id` is the row key.

## Citation

College-town home sales dataset, version 1.0 (2026). University of Illinois-Deloitte Foundation Center for Business Emerging Technologies. Data collected March 2026.

## Tools

Plain HTML, CSS and JavaScript with inline SVG charts; Python standard library for the generated summary.
