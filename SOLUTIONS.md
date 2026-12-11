# Complete Solutions for the Visualization Mistakes

This document shows how each mistake in `MISTAKES.md` was fixed in our final charts (`screenshots/`).

---

## Solution to Mistake 1 (17-Slice Pie Chart → Sorted Diverging Horizontal Bar Chart)
- **Fixed Chart:** `screenshots/chart_3_subcategory_profit_diverging.png`
- **How It Was Fixed:**
  1. **Switched to a Horizontal Bar Chart:** Horizontal bars give plenty of room for all 17 `Sub-Category` labels without overlapping.
  2. **Sorted Descending by Profit:** Instantly ranks top performers (`Copiers +$55.6K`, `Phones +$44.5K`) at the top and worst performers (`Tables -$17.7K`, `Bookcases -$3.5K`) at the bottom.
  3. **2-Color Diverging Encoding:** Used **Teal** for positive profit and **Coral** for negative profit, centered on a clear `0` baseline.
  4. **Added Direct Data Labels:** Readers see exact dollar amounts without guessing.

![Solution 1 - Diverging Horizontal Bar Chart](screenshots/chart_3_subcategory_profit_diverging.png)

---

## Solution to Mistake 2 (Truncated Y-Axis & Rainbow Bars → Zero-Based Line/Bar Trend)
- **Fixed Chart:** `screenshots/chart_1_sales_profit_trend.png`
- **How It Was Fixed:**
  1. **Honest Scale:** Values are plotted on an honest scale starting at zero (no truncated bars exaggerating differences).
  2. **Right Chart for Time Series:** Used a **Line Chart** across 2014–2017 so both the 4-year upward trend (+51% sales) and Q4 seasonal spikes are shown truthfully.
  3. **Limited Palette:** Used only **Slate Blue** for Sales and **Teal** for Profit, plus a single **Coral** callout on the Nov 2017 peak.

![Solution 2 - Clean Time-Series Trend](screenshots/chart_1_sales_profit_trend.png)

---

## Solution to Mistake 3 (Clutter & Missing Context → Clean Regional Comparison with Context)
- **Fixed Chart:** `screenshots/chart_5_regional_performance.png`
- **How It Was Fixed:**
  1. **Added Full Context:** Subtitle specifies *Regional Profit, Margin & Avg Discount, US 2014–2017* and Y-axis specifies *\$ Thousands USD*.
  2. **Action-Oriented Title & Takeaway:** Title states the insight (*"Central Region Lags at 7.9% Margin Due to 24% Average Discounting"*).
  3. **Removed Clutter:** Removed top/right spines, replaced heavy black gridlines with subtle light-gray dashed lines, and added clean data labels (`$K Profit | % Margin | % Avg Disc`).
  4. **Meaningful Color:** Highlighted **West & East** in Teal (strong margins), **South** in Blue (moderate), and **Central** in Coral (lagging margin).

![Solution 3 - Clean Regional Comparison](screenshots/chart_5_regional_performance.png)
