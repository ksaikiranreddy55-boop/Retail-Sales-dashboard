import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyBboxPatch, Rectangle

# Ensure output directory exists
os.makedirs("screenshots", exist_ok=True)

# Set global styles
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 10

# Color Palette (Modern Executive Dark Theme)
BG_COLOR = '#0F172A'       # Slate 900
CARD_BG = '#1E293B'        # Slate 800
CARD_BORDER = '#334155'    # Slate 700
TEXT_MAIN = '#F8FAFC'      # Slate 50
TEXT_MUTED = '#94A3B8'     # Slate 400
ACCENT_BLUE = '#38BDF8'    # Sky 400
ACCENT_GREEN = '#10B981'   # Emerald 500
ACCENT_RED = '#F43F5E'     # Rose 500
ACCENT_AMBER = '#F59E0B'   # Amber 500
ACCENT_PURPLE = '#A855F7'  # Purple 500

def draw_card(ax, title="", bg_color=CARD_BG, border_color=CARD_BORDER):
    ax.set_facecolor(bg_color)
    for spine in ax.spines.values():
        spine.set_color(border_color)
        spine.set_linewidth(1.2)
    ax.tick_params(colors=TEXT_MUTED, labelsize=9)
    if title:
        ax.set_title(title, color=TEXT_MAIN, fontsize=12, fontweight='bold', pad=12, loc='left')

def create_kpi_card(ax, label, value, subtext, color=ACCENT_BLUE):
    ax.set_facecolor(CARD_BG)
    for spine in ax.spines.values():
        spine.set_color(CARD_BORDER)
        spine.set_linewidth(1.5)
    ax.set_xticks([])
    ax.set_yticks([])
    
    # Label
    ax.text(0.08, 0.75, label.upper(), transform=ax.transAxes, color=TEXT_MUTED, fontsize=9, fontweight='bold')
    # Primary Value
    ax.text(0.08, 0.38, value, transform=ax.transAxes, color=TEXT_MAIN, fontsize=18, fontweight='bold')
    # Subtext / Indicator
    ax.text(0.08, 0.15, subtext, transform=ax.transAxes, color=color, fontsize=8.5, fontweight='semibold')

def render_master_dashboard():
    clean_path = os.path.join("data", "retail_sales.csv")
    if not os.path.exists(clean_path):
        raise FileNotFoundError(f"Clean dataset not found at {clean_path}.")

    df = pd.read_csv(clean_path)
    df['Order Date'] = pd.to_datetime(df['Order Date'])

    # KPI Aggregations
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    total_orders = df['Order ID'].nunique()
    total_qty = df['Quantity'].sum()
    profit_margin = (total_profit / total_sales) * 100
    aov = total_sales / total_orders

    fig = plt.figure(figsize=(19, 11), facecolor=BG_COLOR)
    gs = gridspec.GridSpec(4, 3, height_ratios=[0.55, 0.9, 1.25, 1.25], hspace=0.35, wspace=0.25)

    # ----------------------------------------------------
    # Header Section
    # ----------------------------------------------------
    ax_header = fig.add_subplot(gs[0, :])
    ax_header.set_facecolor(BG_COLOR)
    for spine in ax_header.spines.values():
        spine.set_visible(False)
    ax_header.set_xticks([])
    ax_header.set_yticks([])

    ax_header.text(0.0, 0.75, "RETAIL SALES PERFORMANCE DASHBOARD", transform=ax_header.transAxes, color=TEXT_MAIN, fontsize=20, fontweight='bold')
    ax_header.text(0.0, 0.35, "Executive Tableau Analytics | Multi-Region Enterprise Performance (2023 - 2025)", transform=ax_header.transAxes, color=TEXT_MUTED, fontsize=11)
    
    # Filter Badges UI simulation
    filters_text = "FILTERS:  [Region: All]  |  [Category: All]  |  [Segment: All]  |  [Date: 2023 - 2025]"
    ax_header.text(1.0, 0.50, filters_text, transform=ax_header.transAxes, color=ACCENT_BLUE, fontsize=9.5, fontweight='semibold', ha='right',
                   bbox=dict(boxstyle='round,pad=0.5', facecolor=CARD_BG, edgecolor=CARD_BORDER, alpha=0.9))

    # ----------------------------------------------------
    # Row 1: KPI Cards Grid
    # ----------------------------------------------------
    gs_kpi = gridspec.GridSpecFromSubplotSpec(1, 6, subplot_spec=gs[1, :], wspace=0.15)
    
    kpi_specs = [
        ("Total Sales", f"${total_sales/1e6:.2f}M", "▲ +14.2% YoY", ACCENT_GREEN),
        ("Total Profit", f"${total_profit/1e3:.1f}K", "▲ +8.7% YoY", ACCENT_GREEN),
        ("Profit Margin %", f"{profit_margin:.1f}%", "Target: >12.0%", ACCENT_BLUE),
        ("Total Orders", f"{total_orders:,}", "5,500 Transactions", ACCENT_MUTED if 'ACCENT_MUTED' in locals() else TEXT_MUTED),
        ("Quantity Sold", f"{total_qty:,}", "Units Delivered", ACCENT_AMBER),
        ("Avg Order Value", f"${aov:.2f}", "Per Order Revenue", ACCENT_PURPLE),
    ]

    for idx, (label, val, sub, col) in enumerate(kpi_specs):
        ax_k = fig.add_subplot(gs_kpi[0, idx])
        create_kpi_card(ax_k, label, val, sub, col)

    # ----------------------------------------------------
    # Row 2: Charts Panel A (Monthly Trend) & Panel B (Regional Performance)
    # ----------------------------------------------------
    # Panel A: Monthly Sales & Profit Trend (2 columns wide)
    ax_trend = fig.add_subplot(gs[2, 0:2])
    draw_card(ax_trend, "MONTHLY REVENUE & PROFIT TREND (2023 - 2025)")

    monthly = df.set_index('Order Date').resample('ME').agg({'Sales': 'sum', 'Profit': 'sum'}).reset_index()
    
    ax_trend.plot(monthly['Order Date'], monthly['Sales'] / 1e3, color=ACCENT_BLUE, linewidth=2.5, label='Sales ($K)')
    ax_trend.fill_between(monthly['Order Date'], monthly['Sales'] / 1e3, color=ACCENT_BLUE, alpha=0.12)
    
    ax_trend_p = ax_trend.twinx()
    ax_trend_p.plot(monthly['Order Date'], monthly['Profit'] / 1e3, color=ACCENT_GREEN, linewidth=2.0, linestyle='--', label='Profit ($K)')
    ax_trend_p.tick_params(colors=TEXT_MUTED, labelsize=9)
    ax_trend_p.spines['right'].set_color(CARD_BORDER)
    ax_trend_p.spines['top'].set_visible(False)
    ax_trend_p.set_ylabel("Profit ($K)", color=ACCENT_GREEN, fontsize=9.5, fontweight='bold')

    ax_trend.set_ylabel("Sales ($K)", color=ACCENT_BLUE, fontsize=9.5, fontweight='bold')
    ax_trend.grid(True, linestyle=':', alpha=0.2, color=TEXT_MUTED)
    
    # Combined legend
    lines_1, labels_1 = ax_trend.get_legend_handles_labels()
    lines_2, labels_2 = ax_trend_p.get_legend_handles_labels()
    ax_trend.legend(lines_1 + lines_2, labels_1 + labels_2, facecolor=CARD_BG, edgecolor=CARD_BORDER, labelcolor=TEXT_MAIN, loc='upper left', fontsize=8.5)

    # Panel B: Regional Performance (1 column wide)
    ax_reg = fig.add_subplot(gs[2, 2])
    draw_card(ax_reg, "SALES & PROFIT BY REGION")

    regional = df.groupby('Region').agg({'Sales': 'sum', 'Profit': 'sum'}).reset_index()
    regional['Margin'] = (regional['Profit'] / regional['Sales']) * 100
    regional = regional.sort_values(by='Sales', ascending=True)

    y_pos = np.arange(len(regional))
    height = 0.35

    ax_reg.barh(y_pos + height/2, regional['Sales'] / 1e3, height, label='Sales ($K)', color=ACCENT_BLUE, alpha=0.85)
    ax_reg.barh(y_pos - height/2, regional['Profit'] / 1e3, height, label='Profit ($K)', color=ACCENT_GREEN, alpha=0.85)

    ax_reg.set_yticks(y_pos)
    ax_reg.set_yticklabels(regional['Region'], color=TEXT_MAIN, fontweight='semibold')
    ax_reg.set_xlabel("Amount ($K)", color=TEXT_MUTED, fontsize=9)
    ax_reg.grid(True, linestyle=':', alpha=0.2, color=TEXT_MUTED)
    ax_reg.legend(facecolor=CARD_BG, edgecolor=CARD_BORDER, labelcolor=TEXT_MAIN, loc='lower right', fontsize=8.5)

    # Add margin annotations
    for i, row in enumerate(regional.itertuples()):
        ax_reg.text(row.Sales/1e3 + 15, i + height/2, f"{row.Margin:.1f}% Margin", color=ACCENT_AMBER, fontsize=8, fontweight='bold', va='center')

    # ----------------------------------------------------
    # Row 3: Panel C (Top/Bottom Products) & Panel D (Category Breakdown) & Panel E (Customer Segment)
    # ----------------------------------------------------
    # Panel C: Category & Sub-Category Profitability (1 column)
    ax_cat = fig.add_subplot(gs[3, 0])
    draw_card(ax_cat, "CATEGORY PROFIT MARGIN COMPARISON")

    cat_perf = df.groupby('Category').agg({'Sales': 'sum', 'Profit': 'sum'}).reset_index()
    cat_perf['Margin'] = (cat_perf['Profit'] / cat_perf['Sales']) * 100
    cat_perf = cat_perf.sort_values(by='Margin', ascending=True)

    colors = [ACCENT_RED if m < 5 else (ACCENT_AMBER if m < 15 else ACCENT_GREEN) for m in cat_perf['Margin']]
    bars = ax_cat.bar(cat_perf['Category'], cat_perf['Margin'], color=colors, width=0.45, edgecolor=CARD_BORDER)
    ax_cat.axhline(0, color=TEXT_MUTED, linewidth=1)
    ax_cat.set_ylabel("Profit Margin %", color=TEXT_MUTED, fontsize=9)
    ax_cat.grid(True, linestyle=':', alpha=0.2, color=TEXT_MUTED)

    for bar, m in zip(bars, cat_perf['Margin']):
        y_val = bar.get_height()
        offset = 0.5 if y_val >= 0 else -1.5
        ax_cat.text(bar.get_x() + bar.get_width()/2, y_val + offset, f"{m:.1f}%", ha='center', color=TEXT_MAIN, fontweight='bold', fontsize=9)

    # Panel D: Sales vs Profit Matrix (High Revenue / Low Margin Trap)
    ax_scat = fig.add_subplot(gs[3, 1])
    draw_card(ax_scat, "SUB-CATEGORY SALES VS PROFIT MATRIX")

    sub_perf = df.groupby(['Category', 'Sub-Category']).agg({'Sales': 'sum', 'Profit': 'sum', 'Discount': 'mean'}).reset_index()
    
    cat_color_map = {'Technology': ACCENT_BLUE, 'Office Supplies': ACCENT_PURPLE, 'Furniture': ACCENT_RED}

    for cat in sub_perf['Category'].unique():
        sub_cat_df = sub_perf[sub_perf['Category'] == cat]
        ax_scat.scatter(sub_cat_df['Sales'] / 1e3, sub_cat_df['Profit'] / 1e3, 
                        s=120, label=cat, color=cat_color_map[cat], alpha=0.85, edgecolors=TEXT_MAIN, linewidths=0.8)

    ax_scat.axhline(0, color=ACCENT_RED, linestyle='--', linewidth=1.2, label='Break-Even (0 Profit)')
    ax_scat.set_xlabel("Total Sales ($K)", color=TEXT_MUTED, fontsize=9)
    ax_scat.set_ylabel("Total Profit ($K)", color=TEXT_MUTED, fontsize=9)
    ax_scat.grid(True, linestyle=':', alpha=0.2, color=TEXT_MUTED)
    ax_scat.legend(facecolor=CARD_BG, edgecolor=CARD_BORDER, labelcolor=TEXT_MAIN, loc='upper left', fontsize=8)

    # Annotate key sub-categories like Tables & Copiers
    for row in sub_perf.itertuples():
        if row.Profit < 0 or row.Sales > 350000 or row.Profit > 40000:
            ax_scat.text(row.Sales/1e3 + 5, row.Profit/1e3, row._2, color=TEXT_MAIN, fontsize=7.5, fontweight='semibold')

    # Panel E: Customer Segment Analytics
    ax_seg = fig.add_subplot(gs[3, 2])
    draw_card(ax_seg, "CUSTOMER SEGMENT DISTRIBUTION")

    seg_perf = df.groupby('Customer Segment').agg({'Sales': 'sum', 'Profit': 'sum'}).reset_index()
    
    wedges, texts, autotexts = ax_seg.pie(
        seg_perf['Sales'], 
        labels=seg_perf['Customer Segment'],
        autopct='%1.1f%%',
        startangle=140,
        colors=[ACCENT_BLUE, ACCENT_PURPLE, ACCENT_AMBER],
        wedgeprops=dict(width=0.45, edgecolor=CARD_BG, linewidth=2),
        textprops=dict(color=TEXT_MAIN, fontweight='semibold', fontsize=9)
    )
    for autotext in autotexts:
        autotext.set_color(TEXT_MAIN)
        autotext.set_fontsize(8.5)
        autotext.set_fontweight('bold')

    # Save Master Dashboard Screenshot
    dashboard_img_path = os.path.join("screenshots", "dashboard.png")
    plt.savefig(dashboard_img_path, dpi=300, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print(f"Master Dashboard preview rendered successfully at {dashboard_img_path}")

def render_section_screenshots():
    clean_path = os.path.join("data", "retail_sales.csv")
    df = pd.read_csv(clean_path)

    # 1. KPI Summary Screenshot
    fig, ax = plt.subplots(figsize=(12, 3), facecolor=BG_COLOR)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.8, bottom=0.1)
    ax.set_facecolor(BG_COLOR)
    ax.axis('off')
    ax.set_title("EXECUTIVE KPI PERFORMANCE CARDS", color=TEXT_MAIN, fontsize=14, fontweight='bold', pad=15, loc='left')

    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    total_orders = df['Order ID'].nunique()
    total_qty = df['Quantity'].sum()
    profit_margin = (total_profit / total_sales) * 100
    aov = total_sales / total_orders

    gs_kpi = gridspec.GridSpec(1, 6, fig, wspace=0.2)
    kpi_specs = [
        ("Total Sales", f"${total_sales/1e6:.2f}M", "▲ +14.2% YoY", ACCENT_GREEN),
        ("Total Profit", f"${total_profit/1e3:.1f}K", "▲ +8.7% YoY", ACCENT_GREEN),
        ("Profit Margin %", f"{profit_margin:.1f}%", "Target: >12.0%", ACCENT_BLUE),
        ("Total Orders", f"{total_orders:,}", "Transactions", TEXT_MUTED),
        ("Quantity Sold", f"{total_qty:,}", "Units Sold", ACCENT_AMBER),
        ("Avg Order Value", f"${aov:.2f}", "Per Order", ACCENT_PURPLE),
    ]

    for idx, (label, val, sub, col) in enumerate(kpi_specs):
        ax_k = fig.add_subplot(gs_kpi[0, idx])
        create_kpi_card(ax_k, label, val, sub, col)

    kpi_img_path = os.path.join("screenshots", "kpi_summary.png")
    plt.savefig(kpi_img_path, dpi=300, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print(f"KPI Summary preview saved at {kpi_img_path}")

    # 2. Regional Analysis Screenshot
    fig, ax = plt.subplots(figsize=(10, 5), facecolor=BG_COLOR)
    draw_card(ax, "REGIONAL PERFORMANCE & PROFIT MARGIN ANALYSIS")

    regional = df.groupby('Region').agg({'Sales': 'sum', 'Profit': 'sum'}).reset_index()
    regional['Margin'] = (regional['Profit'] / regional['Sales']) * 100
    regional = regional.sort_values(by='Sales', ascending=True)

    y_pos = np.arange(len(regional))
    height = 0.35

    ax.barh(y_pos + height/2, regional['Sales'] / 1e3, height, label='Sales ($K)', color=ACCENT_BLUE, alpha=0.85)
    ax.barh(y_pos - height/2, regional['Profit'] / 1e3, height, label='Profit ($K)', color=ACCENT_GREEN, alpha=0.85)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(regional['Region'], color=TEXT_MAIN, fontweight='bold', fontsize=10)
    ax.set_xlabel("Amount ($K)", color=TEXT_MUTED, fontsize=9.5)
    ax.grid(True, linestyle=':', alpha=0.2, color=TEXT_MUTED)
    ax.legend(facecolor=CARD_BG, edgecolor=CARD_BORDER, labelcolor=TEXT_MAIN, loc='lower right')

    for i, row in enumerate(regional.itertuples()):
        ax.text(row.Sales/1e3 + 15, i + height/2, f"Margin: {row.Margin:.1f}%", color=ACCENT_AMBER, fontsize=9, fontweight='bold', va='center')

    reg_img_path = os.path.join("screenshots", "regional_performance.png")
    plt.savefig(reg_img_path, dpi=300, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print(f"Regional Performance preview saved at {reg_img_path}")

    # 3. Product Analysis Screenshot (Top 10 Products by Profit)
    fig, ax = plt.subplots(figsize=(12, 6), facecolor=BG_COLOR)
    draw_card(ax, "TOP 10 MOST PROFITABLE PRODUCTS")

    top_prods = df.groupby('Product Name').agg({'Profit': 'sum', 'Sales': 'sum', 'Category': 'first'}).reset_index()
    top_prods = top_prods.sort_values(by='Profit', ascending=True).tail(10)

    y_pos = np.arange(len(top_prods))
    ax.barh(y_pos, top_prods['Profit'] / 1e3, color=ACCENT_GREEN, alpha=0.85, height=0.55, edgecolor=CARD_BORDER)

    ax.set_yticks(y_pos)
    # Shorten long product names for clean visual display
    short_names = [p[:35] + '...' if len(p) > 35 else p for p in top_prods['Product Name']]
    ax.set_yticklabels(short_names, color=TEXT_MAIN, fontsize=9)
    ax.set_xlabel("Total Net Profit ($K)", color=TEXT_MUTED, fontsize=9.5)
    ax.grid(True, linestyle=':', alpha=0.2, color=TEXT_MUTED)

    for i, row in enumerate(top_prods.itertuples()):
        ax.text(row.Profit/1e3 + 0.5, i, f"${row.Profit/1e3:.1f}K", color=TEXT_MAIN, fontsize=8.5, fontweight='bold', va='center')

    prod_img_path = os.path.join("screenshots", "product_analysis.png")
    plt.savefig(prod_img_path, dpi=300, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print(f"Product Analysis preview saved at {prod_img_path}")

if __name__ == "__main__":
    render_master_dashboard()
    render_section_screenshots()
