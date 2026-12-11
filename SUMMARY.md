# Complete Summary — `Sample - Superstore.csv`

## 1. Dataset Profile
- **Rows & Columns:** 9,994 order line items across 5,009 unique orders, 21 columns.
- **Missing Values:** 0 missing values across all 21 columns.
- **Time Period:** `Order Date` from **Jan 3, 2014 to Dec 30, 2017** (4 full years).
- **Geography:** United States (4 Regions, 49 States, 531 Cities).
- **Encoding:** `latin1` (Windows-1252).

### Columns by Type
- **Identifiers:** `Row ID`, `Order ID`, `Customer ID`, `Product ID`
- **Dates:** `Order Date`, `Ship Date`
- **Customer & Shipping:** `Customer Name`, `Segment` (Consumer, Corporate, Home Office), `Ship Mode` (4 modes)
- **Geography:** `Country`, `Region`, `State`, `City`, `Postal Code`
- **Product:** `Category` (3), `Sub-Category` (17), `Product Name` (1,850)
- **Measures:** `Sales` (\$), `Profit` (\$), `Quantity` (units), `Discount` (0.00–0.80)

---

## 2. Key Metrics (2014–2017)
- **Total Sales:** \$2,297,200.86 (mean \$229.86, median \$54.50)
- **Total Profit:** \$286,397.02 (**12.47%** overall margin)
- **Total Quantity:** 37,873 units
- **Average Discount:** 15.6% (median 20%, max 80%)

### Breakdown by Year
| Year | Line Items | Sales (\$) | Profit (\$) | Margin |
| :--- | :---: | :---: | :---: | :---: |
| 2014 | 1,993 | \$484,247.50 | \$49,543.97 | 10.23% |
| 2015 | 2,102 | \$470,532.51 | \$61,618.60 | 13.10% |
| 2016 | 2,587 | \$609,205.60 | \$81,795.17 | 13.43% |
| 2017 | 3,312 | \$733,215.26 | \$93,439.27 | 12.74% |

### Breakdown by Region
| Region | Sales (\$) | Profit (\$) | Margin | Avg Discount |
| :--- | :---: | :---: | :---: | :---: |
| **West** | \$725,457.82 | \$108,418.45 | 14.94% | 10.9% |
| **East** | \$678,781.24 | \$91,522.78 | 13.48% | 14.5% |
| **South** | \$391,721.91 | \$46,749.43 | 11.93% | 14.7% |
| **Central** | \$501,239.89 | \$39,706.36 | 7.92% | 24.0% |

### Breakdown by Category
| Category | Sales (\$) | Profit (\$) | Margin |
| :--- | :---: | :---: | :---: |
| **Technology** | \$836,154.03 | \$145,454.95 | 17.40% |
| **Office Supplies** | \$719,047.03 | \$122,490.80 | 17.04% |
| **Furniture** | \$741,999.80 | \$18,451.27 | 2.49% |

### Breakdown by Discount Tier
| Discount Tier | Orders | Sales (\$) | Profit (\$) | Margin |
| :--- | :---: | :---: | :---: | :---: |
| **0% (No Discount)** | 4,798 | \$1,087,908.47 | +\$320,987.60 | +29.51% |
| **1%–20%** | 3,803 | \$846,522.24 | +\$100,785.47 | +11.91% |
| **21%–40%** | 460 | \$234,137.90 | -\$35,817.47 | -15.30% |
| **>40%** | 933 | \$128,632.25 | -\$99,558.59 | -77.40% |

---

## 3. Storyboard Flow
1. **KPI Banner:** \$2.30M Sales | \$286.4K Profit | 12.5% Margin | 5,009 Orders | 2014–2017.
2. **Act 1 (Trend):** Steady 51% sales growth with Q4 peaks (`chart_1_sales_profit_trend.png`).
3. **Act 2 (Category & Sub-Category):** Furniture's 2.5% margin trap (`chart_2_category_sales_vs_profit.png`) caused by Tables and Bookcases (`chart_3_subcategory_profit_diverging.png`).
4. **Act 3 (Root Cause):** Discounts >20% (`chart_4_discount_tier_impact.png`) concentrated in Central states like Texas & Illinois (`chart_5_regional_performance.png`).
5. **Action Plan:** Cap discounts at 20%, reprice Tables/Bookcases, and audit Central Region discounting.

---

## 4. Interview Preparation (Short, Natural Answers)
1. **Importance of data visualization:** Raw tables hide patterns; visuals turn numbers into clear patterns so decision-makers can act in seconds.
2. **Pie chart vs. bar chart:** Use bar charts almost always (especially >3 categories or close values) because humans compare length far more accurately than angles. Use pie charts only for 2–4 part-to-whole categories with obvious differences.
3. **Making visuals engaging:** Use takeaway titles, limit colors to 2–3 meaningful tones, annotate key peaks/drops, and structure charts as a narrative.
4. **Data storytelling:** Combining data, visuals, and narrative to explain *what* happened, *why* it happened, and *what to do next*.
5. **Avoiding misleading visuals:** Start bar axes at zero, keep scales consistent, avoid 3D distortion, always state units and timeframes, and don't cherry-pick date ranges.
6. **Dashboard best practices:** KPIs at top, logical top-left to bottom-right flow, minimal clutter/gridlines, consistent 2–3 color palette, and every chart tied to a business question.
7. **Tools used:** Tableau Public / Power BI Desktop for interactive dashboards and PDF export, plus Python for profiling and reproducible chart generation.
