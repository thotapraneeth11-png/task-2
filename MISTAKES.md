# Common Data Visualization Mistakes (With Screenshots)

Below are three common mistakes made when visualizing `Sample - Superstore.csv`, along with screenshots illustrating why each fails to communicate clearly.

---

## Mistake 1: Using a Pie Chart for Too Many Categories (17 Sub-Categories)
- **Screenshot:** `mistakes_screenshots/mistake_1_cluttered_pie_chart.png`
- **What Went Wrong:**
  - Plotting all 17 `Sub-Category` values in a pie chart creates tiny, unreadable slices.
  - Text labels overlap around the edges (`Labels`, `Envelopes`, `Fasteners`, `Art`).
  - Viewers cannot tell whether `Chairs` or `Phones` is larger without reading percentages.
  - Rainbow colors add visual noise without any meaning.

![Mistake 1 - Cluttered 17-Slice Pie Chart](mistakes_screenshots/mistake_1_cluttered_pie_chart.png)

---

## Mistake 2: Truncating the Y-Axis & Using Rainbow Colors
- **Screenshot:** `mistakes_screenshots/mistake_2_truncated_yaxis_rainbow.png`
- **What Went Wrong:**
  - The Y-axis starts at **\$450K** instead of **\$0**.
  - Because of the truncated baseline, **2017 (\$733K)** visually appears **~10× taller** than **2014 (\$484K)**, even though the actual increase is **+51%** (1.51×).
  - Using 4 unrelated neon rainbow colors (`red`, `green`, `blue`, `magenta`) distracts the viewer and implies categories are unrelated when they are actually consecutive years.

![Mistake 2 - Truncated Y-Axis and Rainbow Colors](mistakes_screenshots/mistake_2_truncated_yaxis_rainbow.png)

---

## Mistake 3: Visual Clutter, Heavy Gridlines, and Missing Context
- **Screenshot:** `mistakes_screenshots/mistake_3_clutter_no_context.png`
- **What Went Wrong:**
  - **No Context:** The title only says `"Profit"` — it does not say what dataset, which timeframe (`2014–2017`), or what currency (`USD`).
  - **Heavy Clutter:** Thick black borders and heavy black gridlines compete with the data bars.
  - **Harsh/Meaningless Colors:** Bright `red`, `orange`, `yellow`, and `purple` have no consistent meaning (e.g., red usually signals loss, yet all 4 regions are profitable).
  - **No Takeaway:** The chart forces the reader to do all the mental work to figure out why Central is lower than West.

![Mistake 3 - Clutter and Missing Context](mistakes_screenshots/mistake_3_clutter_no_context.png)
