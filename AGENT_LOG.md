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
