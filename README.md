# Task 2: Data Visualization and Storytelling — Superstore Sales Analysis

## Objective
Create clean, insight-driven visualizations from `Sample - Superstore.csv` (2014–2017) that tell a compelling business story about revenue growth, category margins, discount erosion, and regional profitability.

## Tools Used
- **Tableau Public / Power BI Desktop** (step-by-step build instructions included)
- **Python (`matplotlib`, `csv`)** for dataset profiling and generating reproducible chart screenshots & the PDF visual report (`generate_visuals.py`)

## Repository Contents
| File / Folder | Description |
| :--- | :--- |
| `Sample - Superstore.csv` | Raw US retail dataset (9,994 rows, 21 columns, 2014–2017) |
| `Superstore_Visual_Report.pdf` | Complete multi-page PDF visual report with Executive Storyboard + 5 charts |
| `SUMMARY.md` | Full dataset profile, key metrics, business insights, storyboard, & interview Q&As |
| `MISTAKES.md` | Common data visualization mistakes (with screenshots in `mistakes_screenshots/`) |
| `SOLUTIONS.md` | Complete solutions showing how each mistake was fixed |
| `Mistakes_and_Solutions.xlsx` | Excel workbook summarizing all mistakes, solutions, and a short summary tab |
| `DATA_PHOTOS.md` | Visual data snapshots & chart gallery (images in `data_photos/` & `screenshots/`) |
| `generate_visuals.py` | Python script that generates all charts, mistake demos, data photos, and the PDF |
| `screenshots/` | Clean, storytelling-ready PNG charts |
| `mistakes_screenshots/` | PNG examples of common bad-chart mistakes |
| `data_photos/` | PNG data profile cards & state-level summary tables |

## Key Business Insights
1. **Steady Growth + Q4 Peaks:** Sales grew **51%** from \$484.2K (2014) to \$733.2K (2017), with ~30% of annual sales concentrated in November and December.
2. **Furniture Margin Trap:** Furniture generates \$742.0K in sales (matching Office Supplies' \$719.0K) but earns only **\$18.5K in profit (2.5% margin)** vs. **17.4%** in Technology and **17.0%** in Office Supplies.
3. **Loss-Making Sub-Categories:** **Tables (-\$17.7K)**, **Bookcases (-\$3.5K)**, and **Supplies (-\$1.2K)** are net profit drags.
4. **The 20% Discount Cliff:** Orders with **0% discount** earn a **29.5% margin (+\$321.0K)**, while discounts **above 20%** generate **-\$135.4K in combined losses**.
5. **Regional Drag in Central:** West (14.9% margin) and East (13.5% margin) lead, while **Central (7.9% margin)** suffers from heavy discounting in **Texas (-\$25.7K, 37.0% avg discount)** and **Illinois (-\$12.6K, 39.0% avg discount)**.

## Recommendations
- Cap standard discounts at **20%** and require manager approval above 20%.
- Reprice or bundle **Tables** and **Bookcases** instead of deep-discounting them.
- Audit Central Region discounting (Texas & Illinois) and replicate West/East pricing practices.
