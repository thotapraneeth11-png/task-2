import csv
import datetime
import os
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "Sample - Superstore.csv")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
MISTAKES_DIR = os.path.join(BASE_DIR, "mistakes_screenshots")
DATA_PHOTOS_DIR = os.path.join(BASE_DIR, "data_photos")

for d in (SCREENSHOTS_DIR, MISTAKES_DIR, DATA_PHOTOS_DIR):
    os.makedirs(d, exist_ok=True)

# Palette (clean, limited, meaningful)
BLUE = "#2B5C8F"
TEAL = "#1B9E77"
CORAL = "#D95F02"
GRAY = "#6B7280"
LIGHT_GRAY = "#E5E7EB"
DARK = "#111827"

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#D1D5DB"
plt.rcParams["axes.linewidth"] = 0.8
plt.rcParams["text.parse_math"] = False


def load_data():
    with open(CSV_PATH, "r", encoding="latin1", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["_date"] = datetime.datetime.strptime(r["Order Date"].strip(), "%m/%d/%Y").date()
        r["_sales"] = float(r["Sales"])
        r["_profit"] = float(r["Profit"])
        r["_qty"] = int(float(r["Quantity"]))
        r["_disc"] = float(r["Discount"])
    return rows


def clean_axes(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color=LIGHT_GRAY, linestyle="--", linewidth=0.6, alpha=0.8)
    ax.set_axisbelow(True)


def make_chart1_trend(rows, out_path):
    monthly = defaultdict(lambda: [0.0, 0.0])
    for r in rows:
        ym = (r["_date"].year, r["_date"].month)
        monthly[ym][0] += r["_sales"]
        monthly[ym][1] += r["_profit"]

    keys = sorted(monthly.keys())
    labels = [f"{y}-{m:02d}" for y, m in keys]
    sales = [monthly[k][0] / 1000.0 for k in keys]
    profit = [monthly[k][1] / 1000.0 for k in keys]

    fig, ax = plt.subplots(figsize=(11, 5.2), dpi=160)
    x = list(range(len(keys)))
    ax.plot(x, sales, color=BLUE, linewidth=2.2, label="Sales ($K)")
    ax.plot(x, profit, color=TEAL, linewidth=2.2, label="Profit ($K)")
    clean_axes(ax)

    # Highlight Q4 2017 peak
    peak_idx = max(range(len(sales)), key=lambda i: sales[i])
    ax.scatter([peak_idx], [sales[peak_idx]], color=CORAL, zorder=5, s=55)
    ax.annotate(
        f"Peak: {labels[peak_idx]}\n${sales[peak_idx]:.1f}K Sales",
        xy=(peak_idx, sales[peak_idx]),
        xytext=(peak_idx - 10, sales[peak_idx] + 8),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
        fontsize=9,
        fontweight="bold",
        color=DARK,
        bbox=dict(boxstyle="round,pad=0.3", fc="#FFF7ED", ec=CORAL, lw=0.8),
    )

    tick_idx = [i for i, (y, m) in enumerate(keys) if m in (1, 7)]
    ax.set_xticks(tick_idx)
    ax.set_xticklabels([labels[i] for i in tick_idx], rotation=30, ha="right", fontsize=8.5)
    ax.set_ylabel("Amount ($ Thousands USD)", fontsize=9.5, color=DARK)
    ax.legend(frameon=False, loc="upper left", fontsize=9.5)

    fig.suptitle(
        "Sales Grew 51% Over Four Years, With Strong Q4 Seasonality",
        fontsize=13,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Monthly Sales & Profit (USD), Jan 2014 – Dec 2017  |  Takeaway: Revenue rose from $484K (2014) to $733K (2017) with Nov/Dec surges.",
        fontsize=9,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart2_category(rows, out_path):
    cat = defaultdict(lambda: [0.0, 0.0])
    for r in rows:
        cat[r["Category"]][0] += r["_sales"]
        cat[r["Category"]][1] += r["_profit"]

    cats = sorted(cat.keys(), key=lambda c: cat[c][1])
    sales = [cat[c][0] / 1000.0 for c in cats]
    profit = [cat[c][1] / 1000.0 for c in cats]

    fig, ax = plt.subplots(figsize=(10, 4.8), dpi=160)
    y = list(range(len(cats)))
    h = 0.34
    ax.barh([i + h / 2 for i in y], sales, height=h, color=BLUE, label="Sales ($K)")
    ax.barh([i - h / 2 for i in y], profit, height=h, color=TEAL, label="Profit ($K)")

    for i, c in enumerate(cats):
        margin = cat[c][1] / cat[c][0] * 100
        ax.text(sales[i] + 10, i + h / 2, f"${sales[i]:.1f}K", va="center", fontsize=9, color=DARK)
        ax.text(profit[i] + 10, i - h / 2, f"${profit[i]:.1f}K ({margin:.1f}% margin)", va="center", fontsize=9, fontweight="bold", color=TEAL if margin > 5 else CORAL)

    ax.set_yticks(y)
    ax.set_yticklabels(cats, fontsize=10, fontweight="bold", color=DARK)
    ax.set_xlim(0, 1020)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", color=LIGHT_GRAY, linestyle="--", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_xlabel("Amount ($ Thousands USD)", fontsize=9.5, color=DARK)
    ax.legend(frameon=False, loc="lower right", fontsize=9.5)

    fig.suptitle(
        "Furniture Matches Office Supplies in Sales, but Delivers Almost No Profit",
        fontsize=12.5,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Total Sales vs. Profit (USD) by Category, 2014–2017  |  Takeaway: Technology & Office Supplies drive 93.6% of profit; Furniture earns just 2.5% margin.",
        fontsize=8.7,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart3_subcategory(rows, out_path):
    sub = defaultdict(float)
    for r in rows:
        sub[r["Sub-Category"]] += r["_profit"]

    items = sorted(sub.items(), key=lambda x: x[1])
    names = [k for k, _ in items]
    vals = [v / 1000.0 for _, v in items]
    colors = [CORAL if v < 0 else TEAL for v in vals]

    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=160)
    ax.barh(names, vals, color=colors, height=0.68)
    ax.axvline(0, color=DARK, linewidth=0.9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", color=LIGHT_GRAY, linestyle="--", linewidth=0.6)
    ax.set_axisbelow(True)

    for i, v in enumerate(vals):
        offset = 1.0 if v >= 0 else -1.0
        ha = "left" if v >= 0 else "right"
        ax.text(v + offset, i, f"${v:+.1f}K", va="center", ha=ha, fontsize=8.3, color=DARK, fontweight="bold" if v < 0 or v > 40 else "normal")

    ax.set_xlim(-28, 66)
    ax.set_xlabel("Total Profit ($ Thousands USD)", fontsize=9.5, color=DARK)
    ax.tick_params(axis="y", labelsize=9)

    fig.suptitle(
        "Tables and Bookcases Wipe Out $21K in Furniture Profits",
        fontsize=13,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.97,
    )
    ax.set_title(
        "Total Profit (USD) by Sub-Category, 2014–2017  |  Takeaway: Copiers (+$55.6K) & Phones (+$44.5K) lead; Tables (-$17.7K) & Bookcases (-$3.5K) lose money.",
        fontsize=8.5,
        color=GRAY,
        loc="left",
        pad=10,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart4_discount(rows, out_path):
    tiers = ["0% (No Disc)", "1%–20%", "21%–40%", ">40%"]
    agg = {t: [0.0, 0.0, 0] for t in tiers}
    for r in rows:
        d = r["_disc"]
        t = "0% (No Disc)" if d == 0 else ("1%–20%" if d <= 0.2 else ("21%–40%" if d <= 0.4 else ">40%"))
        agg[t][0] += r["_sales"]
        agg[t][1] += r["_profit"]
        agg[t][2] += 1

    profits = [agg[t][1] / 1000.0 for t in tiers]
    margins = [agg[t][1] / agg[t][0] * 100 for t in tiers]
    colors = [TEAL if p >= 0 else CORAL for p in profits]

    fig, ax = plt.subplots(figsize=(9.5, 5.0), dpi=160)
    bars = ax.bar(tiers, profits, color=colors, width=0.52)
    ax.axhline(0, color=DARK, linewidth=0.9)
    clean_axes(ax)

    for bar, p, m in zip(bars, profits, margins):
        y_pos = p + 10 if p >= 0 else p - 22
        ax.text(bar.get_x() + bar.get_width() / 2, y_pos, f"${p:+.1f}K\n({m:+.1f}% margin)", ha="center", va="bottom" if p >= 0 else "top", fontsize=9, fontweight="bold", color=DARK)

    ax.set_ylim(-145, 380)
    ax.set_ylabel("Total Profit ($ Thousands USD)", fontsize=9.5, color=DARK)

    fig.suptitle(
        "Discounts Above 20% Consistently Turn Profit Negative",
        fontsize=13,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Total Profit & Margin by Discount Tier, 2014–2017  |  Takeaway: 0% discount earns 29.5% margin (+$321K); >20% discounts lose -$135.4K combined.",
        fontsize=8.7,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart5_region(rows, out_path):
    reg = defaultdict(lambda: [0.0, 0.0, 0.0, 0])
    for r in rows:
        k = r["Region"]
        reg[k][0] += r["_sales"]
        reg[k][1] += r["_profit"]
        reg[k][2] += r["_disc"]
        reg[k][3] += 1

    regions = sorted(reg.keys(), key=lambda k: reg[k][1], reverse=True)
    profits = [reg[k][1] / 1000.0 for k in regions]
    margins = [reg[k][1] / reg[k][0] * 100 for k in regions]
    avg_discs = [reg[k][2] / reg[k][3] * 100 for k in regions]
    colors = [TEAL if m >= 12 else (BLUE if m >= 10 else CORAL) for m in margins]

    fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=160)
    bars = ax.bar(regions, profits, color=colors, width=0.5)
    clean_axes(ax)

    for bar, p, m, ad in zip(bars, profits, margins, avg_discs):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            p + 3,
            f"${p:.1f}K Profit\n{m:.1f}% Margin | {ad:.1f}% Avg Disc",
            ha="center",
            va="bottom",
            fontsize=8.8,
            fontweight="bold",
            color=DARK,
        )

    ax.set_ylim(0, 132)
    ax.set_ylabel("Total Profit ($ Thousands USD)", fontsize=9.5, color=DARK)

    fig.suptitle(
        "Central Region Lags at 7.9% Margin Due to 24% Average Discounting",
        fontsize=12.5,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Regional Profit, Margin & Avg Discount, US 2014–2017  |  Takeaway: West ($108.4K) & East ($91.5K) lead; Central drags due to Texas (-$25.7K) & Illinois (-$12.6K).",
        fontsize=8.3,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_mistake_screenshots(rows):
    # Mistake 1: 17-slice Pie Chart (unreadable, overlapping, wrong chart type)
    sub = defaultdict(float)
    for r in rows:
        sub[r["Sub-Category"]] += r["_sales"]
    labels = list(sub.keys())
    vals = [sub[k] for k in labels]

    fig, ax = plt.subplots(figsize=(8, 6), dpi=150)
    ax.pie(vals, labels=labels, autopct="%1.1f%%", startangle=90)
    ax.set_title("MISTAKE 1: Sales by Sub-Category (17-Slice Pie Chart)\nUnreadable overlapping labels & impossible to compare slice sizes", fontsize=11, fontweight="bold", color="#991B1B")
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_1_cluttered_pie_chart.png"), dpi=150)
    plt.close(fig)

    # Mistake 2: Truncated Y-Axis (Misleading Bar Chart)
    yr = defaultdict(float)
    for r in rows:
        yr[r["_date"].year] += r["_sales"]
    years = sorted(yr.keys())
    sales = [yr[y] / 1000.0 for y in years]

    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
    ax.bar([str(y) for y in years], sales, color=["#FF0000", "#00FF00", "#0000FF", "#FF00FF"])
    ax.set_ylim(450, 760)  # Truncated Y-axis!
    ax.set_ylabel("Sales ($K)")
    ax.set_title("MISTAKE 2: Truncated Y-Axis & Rainbow Colors\nY-axis starts at $450K, making 2017 look ~10x bigger than 2014 (actually +51%)", fontsize=10.5, fontweight="bold", color="#991B1B")
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_2_truncated_yaxis_rainbow.png"), dpi=150)
    plt.close(fig)

    # Mistake 3: Dual clutter - heavy gridlines, rotated text, no units/context
    reg = defaultdict(float)
    for r in rows:
        reg[r["Region"]] += r["_profit"]
    regs = list(reg.keys())
    profs = [reg[r] for r in regs]

    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
    ax.bar(regs, profs, color=["red", "orange", "yellow", "purple"], edgecolor="black", linewidth=2)
    ax.grid(True, which="both", color="black", linestyle="-", linewidth=1.2)
    ax.set_title("Profit", fontsize=14)
    ax.text(0.5, 0.85, "MISTAKE 3: No Context, No Units, Heavy Gridlines & Harsh Colors\nMissing timeframe, missing currency units, and zero business takeaway", transform=ax.transAxes, ha="center", fontsize=9.5, color="#991B1B", bbox=dict(fc="#FEE2E2", ec="#991B1B"))
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_3_clutter_no_context.png"), dpi=150)
    plt.close(fig)


def make_data_photos(rows):
    # Photo 1: Dataset Profile & KPI Snapshot Card
    fig, ax = plt.subplots(figsize=(10, 5.2), dpi=160)
    ax.axis("off")
    ax.text(0.02, 0.92, "Sample - Superstore.csv — Dataset Profile & KPI Snapshot (2014–2017)", fontsize=14, fontweight="bold", color=DARK)
    ax.text(0.02, 0.85, "9,994 Rows  |  21 Columns  |  0 Missing Values  |  5,009 Unique Orders  |  49 US States", fontsize=10, color=GRAY)

    kpis = [
        ("Total Sales", "$2,297,201", BLUE),
        ("Total Profit", "$286,397", TEAL),
        ("Profit Margin", "12.47%", BLUE),
        ("Units Sold", "37,873", GRAY),
        ("Avg Discount", "15.6%", CORAL),
    ]
    for i, (label, val, col) in enumerate(kpis):
        x0 = 0.02 + i * 0.195
        rect = plt.Rectangle((x0, 0.56), 0.175, 0.22, facecolor="#F9FAFB", edgecolor=col, linewidth=1.8)
        ax.add_patch(rect)
        ax.text(x0 + 0.0875, 0.69, val, ha="center", va="center", fontsize=13, fontweight="bold", color=col)
        ax.text(x0 + 0.0875, 0.60, label, ha="center", va="center", fontsize=9.5, color=GRAY)

    # Sample first 5 rows table preview
    cols = ["Order ID", "Order Date", "Region", "Category", "Sub-Category", "Sales", "Discount", "Profit"]
    table_data = [[r[c] for c in cols] for r in rows[:6]]
    tbl = ax.table(cellText=table_data, colLabels=cols, loc="bottom", bbox=[0.02, 0.04, 0.96, 0.44])
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8.2)
    for (row_idx, col_idx), cell in tbl.get_celld().items():
        if row_idx == 0:
            cell.set_facecolor(BLUE)
            cell.set_text_props(color="white", fontweight="bold")
        else:
            cell.set_facecolor("#FFFFFF" if row_idx % 2 else "#F3F4F6")
        cell.set_edgecolor("#E5E7EB")

    fig.savefig(os.path.join(DATA_PHOTOS_DIR, "data_photo_1_profile_and_sample.png"), dpi=160)
    plt.close(fig)

    # Photo 2: Top & Bottom States Profit Summary Table
    st = defaultdict(lambda: [0.0, 0.0, 0.0, 0])
    for r in rows:
        k = (r["State"], r["Region"])
        st[k][0] += r["_sales"]
        st[k][1] += r["_profit"]
        st[k][2] += r["_disc"]
        st[k][3] += 1
    top5 = sorted(st.items(), key=lambda x: x[1][1], reverse=True)[:5]
    bot5 = sorted(st.items(), key=lambda x: x[1][1])[:5]

    fig, ax = plt.subplots(figsize=(10, 5.2), dpi=160)
    ax.axis("off")
    ax.text(0.02, 0.92, "State-Level Profit Extremes — Top 5 Profitable vs. Bottom 5 Loss-Making States", fontsize=13, fontweight="bold", color=DARK)
    ax.text(0.02, 0.86, "United States (2014–2017)  |  Notice how Bottom 5 states all have 28%–39% average discounts", fontsize=9.5, color=GRAY)

    headers = ["Rank Group", "State", "Region", "Sales ($)", "Profit ($)", "Avg Discount"]
    tdata = []
    for (s_name, reg), (sa, pr, di, n) in top5:
        tdata.append(["Top 5", s_name, reg, f"${sa:,.0f}", f"+${pr:,.0f}", f"{di/n*100:.1f}%"])
    for (s_name, reg), (sa, pr, di, n) in bot5:
        tdata.append(["Bottom 5", s_name, reg, f"${sa:,.0f}", f"-${abs(pr):,.0f}", f"{di/n*100:.1f}%"])

    tbl = ax.table(cellText=tdata, colLabels=headers, loc="center", bbox=[0.02, 0.06, 0.96, 0.74])
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8.8)
    for (row_idx, col_idx), cell in tbl.get_celld().items():
        if row_idx == 0:
            cell.set_facecolor(DARK)
            cell.set_text_props(color="white", fontweight="bold")
        elif row_idx <= 5:
            cell.set_facecolor("#ECFDF5")
        else:
            cell.set_facecolor("#FEF2F2")
        cell.set_edgecolor("#E5E7EB")

    fig.savefig(os.path.join(DATA_PHOTOS_DIR, "data_photo_2_state_extremes.png"), dpi=160)
    plt.close(fig)


def make_pdf_report(chart_paths, out_pdf):
    with PdfPages(out_pdf) as pdf:
        # Cover / Storyboard Summary Page
        fig, ax = plt.subplots(figsize=(11, 8.5), dpi=150)
        ax.axis("off")
        ax.text(0.05, 0.92, "Superstore Sales & Profitability Visual Report (2014–2017)", fontsize=20, fontweight="bold", color=BLUE)
        ax.text(0.05, 0.87, "Task 2: Data Visualization & Storytelling  |  Dataset: Sample - Superstore.csv (9,994 orders)", fontsize=11, color=GRAY)

        story = [
            ("Executive Summary", "Over 2014–2017, Superstore generated $2.30M in sales and $286.4K in profit (12.47% margin).\nWhile revenue grew 51% across the four years, aggressive discounting (>20%) eroded profits."),
            ("1. Growth & Seasonality", "Sales grew from $484K (2014) to $733K (2017), with ~30% of annual sales arriving in Nov & Dec."),
            ("2. Category Margin Gap", "Technology (17.4% margin) and Office Supplies (17.0%) drive 93.6% of total profit.\nFurniture generates $742K in sales but only $18.5K in profit (2.5% margin)."),
            ("3. Loss-Making Sub-Categories", "Tables (-$17.7K), Bookcases (-$3.5K), and Supplies (-$1.2K) are net profit drags."),
            ("4. The 20% Discount Cliff", "0% discount orders earn 29.5% margin (+$321K). Discounts >20% lose -$135.4K combined."),
            ("5. Regional Action Plan", "West ($108.4K) & East ($91.5K) lead. Central (7.9% margin) lags due to Texas (37% avg disc) & Illinois (39%).\nRecommendation: Cap standard discounts at 20%, reprice Tables/Bookcases, and audit Central pricing."),
        ]
        y = 0.78
        for title, body in story:
            ax.text(0.05, y, title, fontsize=12, fontweight="bold", color=DARK)
            ax.text(0.05, y - 0.045, body, fontsize=10, color="#374151", va="top")
            y -= 0.125
        pdf.savefig(fig)
        plt.close(fig)

        # Add each chart image as a clean PDF page
        for p in chart_paths:
            img = plt.imread(p)
            fig, ax = plt.subplots(figsize=(11, 6.5), dpi=150)
            ax.imshow(img)
            ax.axis("off")
            plt.tight_layout()
            pdf.savefig(fig)
            plt.close(fig)


def main():
    rows = load_data()
    c1 = os.path.join(SCREENSHOTS_DIR, "chart_1_sales_profit_trend.png")
    c2 = os.path.join(SCREENSHOTS_DIR, "chart_2_category_sales_vs_profit.png")
    c3 = os.path.join(SCREENSHOTS_DIR, "chart_3_subcategory_profit_diverging.png")
    c4 = os.path.join(SCREENSHOTS_DIR, "chart_4_discount_tier_impact.png")
    c5 = os.path.join(SCREENSHOTS_DIR, "chart_5_regional_performance.png")

    make_chart1_trend(rows, c1)
    make_chart2_category(rows, c2)
    make_chart3_subcategory(rows, c3)
    make_chart4_discount(rows, c4)
    make_chart5_region(rows, c5)

    make_mistake_screenshots(rows)
    make_data_photos(rows)
    make_pdf_report([c1, c2, c3, c4, c5], os.path.join(BASE_DIR, "Superstore_Visual_Report.pdf"))
    print("All charts, mistake screenshots, data photos, and PDF report generated successfully!")


if __name__ == "__main__":
    main()
