# Group Financial Report (Stage 1 final project)

A tool for a **group CFO** that reads each subsidiary's figures from a CSV file,
checks the data, calculates the key ratios, flags risks and writes a monthly report.

## How to run

From this folder:

```
python -m pip install tabulate pytest
python main.py
```

The report is written to `report.txt`. Run the tests with `python -m pytest`.

## Input: `subsidiaries.csv`

One row per subsidiary, **one subsidiary per city**:

```
name,city,revenue,operating_costs,debt
Madrid Foods,Madrid,2000,1700,600
```

- `operating_costs` are costs **before** depreciation and amortisation,
  so `EBITDA = revenue - operating_costs`.
- To add a subsidiary, add a row. No code changes needed.

## What the report shows

1. **Consolidated group**: totals, EBITDA margin and Debt/EBITDA (ratios calculated from the totals).
2. **By city**: revenue, EBITDA, margin, Debt/EBITDA and share of group revenue.
3. **Red flags**:
   - a city with **40% or more** of group revenue (concentration risk)
   - Debt/EBITDA **above 3x** (high leverage)
   - EBITDA of zero or less **with debt** (ratio shown as N/A)
4. **Data problems**: if any row is missing data, has text instead of numbers,
   has negative values, has the wrong number of columns, or repeats a city,
   **no figures are produced**. The report lists the problems to fix instead,
   so the CFO never sees an incomplete consolidation.

## Project structure

| File | Job |
|------|-----|
| `data_loader.py` | Reads the CSV into one card per subsidiary |
| `validation.py` | Checks every card and the whole file |
| `finance_utils.py` | City ratios, group totals and revenue shares |
| `risk_flags.py` | Red flag rules (thresholds at the top of the file) |
| `report_writer.py` | Formats and saves the report |
| `main.py` | Runs every step in order |

## Future ideas

- Show each subsidiary when a city has several businesses.
- A menu to add subsidiaries from the program.