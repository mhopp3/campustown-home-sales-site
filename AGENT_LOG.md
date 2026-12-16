# Agent log

Add a dated entry each time you work with your AI coding agent, with the newest entry at the bottom. Each entry records what you asked the agent, what it produced, and what you checked or changed. Paste your key prompts in exactly as you typed them. Include at least one time the agent got something wrong, and how you caught it.

Copy this outline for each entry:

```markdown
## YYYY-MM-DD: What you worked on

- **Asked:** "Paste your prompt here."
- **Agent produced:** What it made or changed.
- **Checked or changed:** How you checked it, and what you fixed.
```

## 2026-12-15: Building Q1-Q6 home-sales analysis

- **Asked:** "Read AGENTS.md, index.html, and the dataset in data/. Build or update sections Q1 through Q6 on index.html (and any supporting scripts in scripts/ or docs/) following these exact rules:
General Rules:
"Valid price" means sale_price from $10,000 to $5,000,000 inclusive (10000 <= sale_price <= 5000000). Use valid prices for all questions unless told otherwise.
Campus area = university column (11 values). City = city and state together (e.g., "Champaign, IL", 18 values). If cities or campus areas tie, report all tied values.
Days on market = contract_date - list_date in days, using only rows where both dates are present (a blank date is not zero).
Year and month come from sale_date.
Use median unless a question asks for mean. Round prices to whole dollars and other numbers to one decimal place.
Never remove rows with duplicate street addresses (listing_id is the key).
Important: Global site filters (Part 3 / Explore section) must NEVER change Q1–Q6; Q1–Q6 always show answers for the full dataset.
Questions:
Q1: Which city has the highest median sale price? Show the median sale price of every city.
Q2: Using ALL rows (no price filter), which city's mean sale price is furthest above its median, as a percent of the median ((mean - median) / median)? Show the mean and median of every city, and include a 1–2 sentence explanation of what causes the largest gap.
Q3: Rank all cities by mean sale price twice (1 = highest mean): once using all rows, and once using valid prices ($10,000 to $5,000,000 inclusive). Report which cities change rank and by how many positions.
Q4: For each campus area, compute the percent change in median sale price from 2024 to 2025. Identify which campus area had the largest increase and which campus areas had a decrease.
Q5: For each campus area, compute the median days on market. Identify the slowest (highest median) and fastest (lowest median).
Q6: Using rows with a valid price AND tax_annual_amount > 0 AND tax_annual_amount < 0.10 * sale_price, compute for each campus area sum(tax_annual_amount) / sum(sale_price) as a percentage. Identify which campus area has the highest tax burden and which has the lowest.
Requirements for every section (Q1–Q6): Each section must be clearly labeled Q1–Q6, include a written answer stating exact numbers, and include a chart showing the answer with key values labeled on the chart or in tooltips and written text. Log progress in AGENT_LOG.md."
- **Agent produced:** Replaced the single-city-median page with six full-dataset answer sections, labeled SVG charts and complete city/campus tables. Added a standard-library summary builder and its generated JSON; updated the README with rebuild instructions and analysis definitions.
- **Checked or changed:** Confirmed the source has 35,442 rows and unique listing IDs, regenerated and parsed the summary, and asserted all displayed leaders, rank changes, ties, 18 city rows, 11 campus rows and six charts. The first Q3 rendering said "fell 2 2 places"; an output assertion caught the duplicated rank-movement number and it was corrected to "fell 2 places" before the final test.

## 2026-12-15: Adding interactive Q7-Q10 analyses

- **Asked:**
  ```text
  Read AGENTS.md, index.html, and the dataset in data/. Build sections Q7 through Q10 on index.html so that each section dynamically computes its written answer AND chart directly from the dataset in JavaScript whenever a visitor changes the controls (never hardcode answers):
  Rules:
  Keep the $10,000 to $5,000,000 inclusive price scope active in Q7, Q8, and Q10 (a sale above $5,000,000 must never be counted even if a visitor enters a higher budget). Q9 uses all rows with a sale_date.
  All range limits are inclusive (e.g., max budget $400,000 includes $400,000).
  Each section can have its own clearly labeled controls (or reuse site filters as long as each input named in the question is clearly labeled and settable).
  Questions:
  Q7: Control for exact number of bedrooms. Show every city's median sale price and number of sales for that exact bedroom count, and state which city has the lowest median sale price (reporting all ties).
  Q8: Controls for minimum price and maximum price using <input type="number"> so visitors can enter any dollar amount (clamped to valid $10,000–$5,000,000 scope). Show every city's median days on market and number of sales used, and state which city has the shortest median days on market.
  Q9: Controls for city and year. Show how many sales were recorded in each month (January to December) using all rows with a sale_date, and identify the month with the most sales.
  Q10: Controls for campus area (university), maximum budget (<input type="number">, inclusive, still capped at $5,000,000), and minimum number of bedrooms (inclusive). Show the median distance to campus (miles_to_campus) and how many sales meet the conditions.
  Chart Diversity Check: Across all ten sections (Q1–Q10), ensure at least three different chart types are used (e.g., bar charts, line charts, slope charts, scatter plots, histograms, or box plots), and every chart shows key values via labels/tooltips and the written answer. Update AGENT_LOG.md.
  ```
- **Agent produced:** Added labeled interactive controls, live CSV-backed calculations and answer charts for Q7–Q10. Q7, Q8 and Q10 enforce inclusive valid-price bounds; Q9 counts every row with a sale date. The new charts add a monthly line chart and campus-distance histogram alongside the page's bar and rank-comparison charts.
- **Checked or changed:** During requirement review, caught that the existing bar-chart tooltip only described its displayed median, not the required sales count; added per-row tooltip content so Q7/Q8 charts expose both values. Loaded the page in a browser with all 35,442 source rows; verified all Q7-Q10 charts and tables render, Q9 returns the April/June tie for Davis in 2025, and Q8's exact-$400,000 filter includes 253 sales across 16 cities. Verified the Q8 and Q10 budgets clamp above $5,000,000, and Q10 at a $400,000 budget matches an independent CSV calculation (3,169 Purdue sales, 3.8-mile median). The browser reported no console errors; JavaScript syntax and `git diff --check` passed.

## 2026-12-15: Adding P2 coding-agent reflection

- **Asked:**
  ```text
  Read index.html, AGENT_LOG.md, and the current Insights section in index.html. Add P2. Working with a coding agent inside the Insights section on index.html without altering P1. Data quality or Q1–Q10. Write 150-300 words for P2. Working with a coding agent that reflects these points:
  Overall, using Copilot felt faster than writing out the analysis manually in pandas or SQL in a Jupyter notebook, and I prefer working with Copilot because I can focus on telling it what to do and then reviewing and checking its work.
  A key difference from pandas or SQL in a notebook is permission/access friction: when I don't explicitly direct Copilot to specific files or information upfront, it has to request access or approval before running commands or using those resources, which is less seamless than working directly in a notebook.
  On the other hand, a major advantage of Copilot is generating graphs and formatted tables, which can be more tedious or tricky to build in Jupyter Notebook, making Copilot especially helpful for the visual and tabular parts of the site.
  ```
- **Agent produced:** Added a P2 article to the Insights section describing the faster review-focused workflow, access friction, and visual/table-generation benefits.
- **Checked or changed:** Confirmed the P2 body is within the requested 150–300 words and that P1 and Q1–Q10 were left unchanged.

## 2026-12-16: Adding comparison, responsive display, theme, and methods

- **Asked:** "Read AGENTS.md, docs/data_description_sheet.md, index.html, and the dataset in data/. Build or verify Features 6 through 10 on index.html while preserving Q1–Q10, Insights, and Features 1–5:
Side-by-side comparison: Let a user pick two campus areas or two cities and view a side-by-side comparison including at least median sale price and number of sales for each.
Sortable table: Add a results table where clicking any column header sorts the rows (ascending/descending) cleanly.
Responsive layout: Ensure layout, controls, tables, and charts adapt cleanly to desktop, tablet, and narrow mobile widths with no horizontal/sideways scrolling needed on phone screens.
Light and dark modes: Add a clear light/dark mode toggle that switches the theme and keeps text, controls, charts, and the map readable in both modes.
Data and methods section: Add a Data and Methods section documenting the rules used (the $10,000–$5,000,000 inclusive price scope, how days on market is computed from contract_date - list_date using rows with both dates, how missing/blank values are handled, and listing_id / ties / Q6 tax rules), citing the dataset, and explicitly listing the chart types used across Q1–Q10 to confirm at least three distinct chart types are present.
Commit to a new branch, push, and open a pull request into main."
- **Agent produced:** Added two-location campus/city comparisons, a sortable valid-price results table, responsive table and chart containers, a persisted light/dark toggle, and a Data and Methods section with dataset citation and chart-type inventory.
- **Checked or changed:** Verified side-by-side medians/counts against independent CSV calculations (Purdue: $299,900 / 4,612; Davis: $889,000 / 941; Champaign: $240,000 / 2,285), ascending/descending sorts on all three columns, distinct selections, theme colors including map labels, and that explorer changes leave Q1 fixed. At 320, 768, and 1,440 px, the document and chart/table elements had no horizontal overflow; charts re-render at the new viewport width. The browser reported no console errors. My first independent CSV check incorrectly looked for the combined city/state value in the `city` column and failed; I corrected the check to compose `city` and `state`, after which the counts and medians matched the page.
