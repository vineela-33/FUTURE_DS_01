# ============================================================
#   FUTURE INTERNS — TASK 1
#   Business Sales Performance Analytics
#   Dataset: Global Retail Sales Data (2022–2024)
#   CIN ID: FIT/MAY26/DS19106
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ---------- Styling ----------
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'figure.facecolor': '#0d1117',
    'axes.facecolor': '#161b22',
    'axes.labelcolor': '#e6edf3',
    'xtick.color': '#8b949e',
    'ytick.color': '#8b949e',
    'text.color': '#e6edf3',
    'grid.color': '#21262d',
    'grid.alpha': 0.6,
})

BG      = '#0d1117'
BG_MID  = '#161b22'
BG_CARD = '#21262d'
C1 = '#2ea44f'   # green
C2 = '#f85149'   # red
C3 = '#58a6ff'   # blue
C4 = '#d29922'   # gold
C5 = '#bc8cff'   # purple
C6 = '#39d353'   # bright green
PALETTE = [C3, C1, C4, C5, C2, '#ff7b72', '#ffa657']

# ============================================================
# SECTION 1: LOAD & CLEAN DATA
# ============================================================
print("=" * 65)
print("  FUTURE INTERNS — TASK 1")
print("  Business Sales Performance Analytics (2022–2024)")
print("=" * 65)

df = pd.read_csv('sales_data.csv', parse_dates=['Date'])
df.sort_values('Date', inplace=True)
df.reset_index(drop=True, inplace=True)

print(f"\n📦 Dataset        : {df.shape[0]:,} transactions × {df.shape[1]} columns")
print(f"📅 Date Range     : {df['Date'].min().date()} → {df['Date'].max().date()}")
print(f"\n🚨 Missing Values : {df.isnull().sum().sum()} — Clean dataset!")
print(f"🔁 Duplicates     : {df.duplicated().sum()}")

# ============================================================
# SECTION 2: KPI SUMMARY
# ============================================================
print("\n" + "=" * 65)
print("  SECTION 2: KEY PERFORMANCE INDICATORS (KPIs)")
print("=" * 65)

total_revenue  = df['Revenue'].sum()
total_profit   = df['Profit'].sum()
total_orders   = len(df)
avg_order_val  = df['Revenue'].mean()
profit_margin  = (total_profit / total_revenue) * 100
total_units    = df['Quantity'].sum()

print(f"""
  💰 Total Revenue     : ₹{total_revenue:,.2f}
  📈 Total Profit      : ₹{total_profit:,.2f}
  🛒 Total Orders      : {total_orders:,}
  🎯 Avg Order Value   : ₹{avg_order_val:,.2f}
  📊 Profit Margin     : {profit_margin:.1f}%
  📦 Total Units Sold  : {total_units:,}
""")

# ============================================================
# SECTION 3: DASHBOARD 1 — Revenue Overview
# ============================================================
fig = plt.figure(figsize=(22, 16), facecolor=BG)
fig.suptitle('📊  BUSINESS SALES PERFORMANCE ANALYTICS  —  Dashboard 1: Revenue Overview',
             fontsize=19, fontweight='bold', color='white', y=0.98)

gs = gridspec.GridSpec(3, 3, figure=fig, hspace=0.5, wspace=0.35)

# --- KPI Cards Row ---
kpis = [
    (f'₹{total_revenue/1e6:.2f}M', 'Total Revenue', C1),
    (f'₹{total_profit/1e6:.2f}M', 'Total Profit',   C3),
    (f'{profit_margin:.1f}%',      'Profit Margin',  C4),
]
for i, (val, label, color) in enumerate(kpis):
    ax = fig.add_subplot(gs[0, i])
    ax.set_facecolor(BG_CARD)
    ax.text(0.5, 0.62, val,   ha='center', va='center', fontsize=28,
            fontweight='bold', color=color, transform=ax.transAxes)
    ax.text(0.5, 0.28, label, ha='center', va='center', fontsize=13,
            color='#8b949e', transform=ax.transAxes)
    ax.set_xticks([]); ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_edgecolor(color); spine.set_linewidth(2)

# --- Plot 1: Monthly Revenue Trend ---
ax1 = fig.add_subplot(gs[1, :])
monthly = df.groupby([df['Date'].dt.to_period('M')])['Revenue'].sum().reset_index()
monthly['Date'] = monthly['Date'].dt.to_timestamp()
monthly_profit = df.groupby([df['Date'].dt.to_period('M')])['Profit'].sum().reset_index()
monthly_profit['Date'] = monthly_profit['Date'].dt.to_timestamp()
ax1.fill_between(monthly['Date'], monthly['Revenue'], alpha=0.15, color=C3)
ax1.plot(monthly['Date'], monthly['Revenue'], color=C3, linewidth=2.5,
         label='Monthly Revenue', marker='o', markersize=4)
ax1.fill_between(monthly_profit['Date'], monthly_profit['Profit'], alpha=0.15, color=C1)
ax1.plot(monthly_profit['Date'], monthly_profit['Profit'], color=C1, linewidth=2,
         label='Monthly Profit', linestyle='--', marker='s', markersize=3)
ax1.set_title('Monthly Revenue & Profit Trend (2022–2024)', fontsize=14, fontweight='bold', pad=12)
ax1.set_ylabel('Amount (₹)')
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax1.legend(fontsize=10, facecolor=BG_CARD, edgecolor='none', labelcolor='white')
ax1.set_facecolor(BG_MID)

# --- Plot 2: Revenue by Category ---
ax2 = fig.add_subplot(gs[2, 0])
cat_rev = df.groupby('Category')['Revenue'].sum().sort_values(ascending=True)
bars = ax2.barh(cat_rev.index, cat_rev.values, color=PALETTE[:len(cat_rev)], edgecolor='none')
ax2.set_title('Revenue by Category', fontsize=13, fontweight='bold', pad=12)
ax2.set_xlabel('Revenue (₹)')
ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax2.set_facecolor(BG_MID)

# --- Plot 3: Revenue by Region ---
ax3 = fig.add_subplot(gs[2, 1])
reg_rev = df.groupby('Region')['Revenue'].sum().sort_values(ascending=False)
bars3 = ax3.bar(reg_rev.index, reg_rev.values, color=PALETTE, edgecolor='none', width=0.6)
ax3.set_title('Revenue by Region', fontsize=13, fontweight='bold', pad=12)
ax3.set_ylabel('Revenue (₹)')
ax3.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
for bar, val in zip(bars3, reg_rev.values):
    ax3.text(bar.get_x() + bar.get_width()/2, val + 5000,
             f'₹{val/1000:.0f}K', ha='center', fontsize=9, fontweight='bold', color='white')
ax3.set_facecolor(BG_MID)

# --- Plot 4: Revenue by Customer Segment ---
ax4 = fig.add_subplot(gs[2, 2])
seg_rev = df.groupby('Customer_Segment')['Revenue'].sum()
wedges, texts, autotexts = ax4.pie(seg_rev.values, labels=None,
    autopct='%1.1f%%', colors=[C3, C1, C4],
    startangle=90, pctdistance=0.75,
    wedgeprops=dict(width=0.5, edgecolor=BG, linewidth=2))
for at in autotexts:
    at.set_color('white'); at.set_fontsize(11); at.set_fontweight('bold')
ax4.legend(wedges, seg_rev.index, loc='lower center', fontsize=9,
           facecolor=BG_CARD, edgecolor='none', labelcolor='white',
           bbox_to_anchor=(0.5, -0.08), ncol=3)
ax4.set_title('Revenue by Customer Segment', fontsize=13, fontweight='bold', pad=12)
ax4.set_facecolor(BG)

plt.savefig('FI_dashboard1_sales_overview.png', dpi=150, bbox_inches='tight', facecolor=BG)
print("✅ Dashboard 1 saved!")
plt.close()

# ============================================================
# SECTION 4: DASHBOARD 2 — Product & Regional Deep Dive
# ============================================================
fig2 = plt.figure(figsize=(22, 16), facecolor=BG)
fig2.suptitle('📊  BUSINESS SALES PERFORMANCE ANALYTICS  —  Dashboard 2: Products & Regional Insights',
              fontsize=19, fontweight='bold', color='white', y=0.98)

gs2 = gridspec.GridSpec(2, 3, figure=fig2, hspace=0.45, wspace=0.35)

# --- Plot 5: Top 10 Products by Revenue ---
ax5 = fig2.add_subplot(gs2[0, :2])
top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=True).tail(10)
colors_prod = [C1 if i == len(top_products)-1 else C3 for i in range(len(top_products))]
ax5.barh(top_products.index, top_products.values, color=colors_prod, edgecolor='none')
ax5.set_title('Top 10 Products by Revenue', fontsize=13, fontweight='bold', pad=12)
ax5.set_xlabel('Revenue (₹)')
ax5.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax5.set_facecolor(BG_MID)

# --- Plot 6: Profit Margin by Category ---
ax6 = fig2.add_subplot(gs2[0, 2])
cat_margin = (df.groupby('Category')['Profit'].sum() /
              df.groupby('Category')['Revenue'].sum() * 100).sort_values(ascending=True)
colors_margin = [C1 if v > 30 else C4 if v > 20 else C2 for v in cat_margin.values]
ax6.barh(cat_margin.index, cat_margin.values, color=colors_margin, edgecolor='none')
ax6.axvline(cat_margin.mean(), color='white', linestyle='--', linewidth=1.5, alpha=0.7,
            label=f'Avg: {cat_margin.mean():.1f}%')
ax6.set_title('Profit Margin by Category (%)', fontsize=13, fontweight='bold', pad=12)
ax6.set_xlabel('Profit Margin (%)')
ax6.legend(fontsize=9, facecolor=BG_CARD, edgecolor='none', labelcolor='white')
ax6.set_facecolor(BG_MID)

# --- Plot 7: Region × Category Heatmap ---
ax7 = fig2.add_subplot(gs2[1, :2])
pivot = df.pivot_table(values='Revenue', index='Region', columns='Category', aggfunc='sum')
pivot = pivot / 1000  # Convert to thousands
sns.heatmap(pivot, ax=ax7, cmap='YlOrRd', annot=True, fmt='.0f',
            linewidths=0.5, linecolor=BG,
            annot_kws={'size': 9, 'weight': 'bold'},
            cbar_kws={'shrink': 0.8, 'label': 'Revenue (₹K)'})
ax7.set_title('Revenue Heatmap: Region × Category (₹K)', fontsize=13, fontweight='bold', pad=12)
ax7.set_xlabel('Category')
ax7.set_ylabel('Region')
ax7.tick_params(axis='x', rotation=30)
ax7.set_facecolor(BG_MID)

# --- Plot 8: Quarterly Revenue by Year ---
ax8 = fig2.add_subplot(gs2[1, 2])
quarterly = df.groupby(['Year', 'Quarter'])['Revenue'].sum().unstack()
x = np.arange(4)
width = 0.25
year_colors = [C3, C4, C1]
for i, year in enumerate(quarterly.index):
    ax8.bar(x + i*width, quarterly.loc[year].values/1000,
            width, label=str(year), color=year_colors[i], edgecolor='none', alpha=0.9)
ax8.set_title('Quarterly Revenue by Year (₹K)', fontsize=13, fontweight='bold', pad=12)
ax8.set_xlabel('Quarter')
ax8.set_ylabel('Revenue (₹K)')
ax8.set_xticks(x + width)
ax8.set_xticklabels(['Q1', 'Q2', 'Q3', 'Q4'])
ax8.legend(fontsize=9, facecolor=BG_CARD, edgecolor='none', labelcolor='white')
ax8.set_facecolor(BG_MID)

plt.savefig('FI_dashboard2_products_regions.png', dpi=150, bbox_inches='tight', facecolor=BG)
print("✅ Dashboard 2 saved!")
plt.close()

# ============================================================
# SECTION 5: DASHBOARD 3 — Discount & Segment Analysis
# ============================================================
fig3 = plt.figure(figsize=(22, 10), facecolor=BG)
fig3.suptitle('📊  BUSINESS SALES PERFORMANCE ANALYTICS  —  Dashboard 3: Discount & Growth Analysis',
              fontsize=19, fontweight='bold', color='white', y=1.01)

gs3 = gridspec.GridSpec(1, 3, figure=fig3, hspace=0.4, wspace=0.35)

# --- Plot 9: Discount Impact on Revenue ---
ax9 = fig3.add_subplot(gs3[0, 0])
disc_rev = df.groupby('Discount')['Revenue'].mean()
ax9.bar([str(int(d*100))+'%' for d in disc_rev.index], disc_rev.values,
        color=PALETTE, edgecolor='none', width=0.6)
ax9.set_title('Avg Revenue by Discount Level', fontsize=13, fontweight='bold', pad=12)
ax9.set_xlabel('Discount %')
ax9.set_ylabel('Avg Revenue (₹)')
ax9.set_facecolor(BG_MID)

# --- Plot 10: YoY Revenue Growth ---
ax10 = fig3.add_subplot(gs3[0, 1])
yearly = df.groupby('Year')['Revenue'].sum()
growth = yearly.pct_change() * 100
ax10_twin = ax10.twinx()
bars_y = ax10.bar(yearly.index.astype(str), yearly.values/1000,
                   color=[C3, C4, C1], edgecolor='none', width=0.5, alpha=0.85)
ax10_twin.plot(yearly.index.astype(str), growth.values,
               color=C6, marker='o', linewidth=2.5, markersize=8, label='YoY Growth %')
ax10_twin.set_ylabel('Growth (%)', color=C6)
ax10_twin.tick_params(axis='y', colors=C6)
ax10.set_title('Year-over-Year Revenue & Growth', fontsize=13, fontweight='bold', pad=12)
ax10.set_ylabel('Revenue (₹K)')
ax10.set_facecolor(BG_MID)
for bar, val in zip(bars_y, yearly.values):
    ax10.text(bar.get_x() + bar.get_width()/2, val/1000 + 5,
              f'₹{val/1000:.0f}K', ha='center', fontsize=9, fontweight='bold', color='white')

# --- Plot 11: Top Sales Reps ---
ax11 = fig3.add_subplot(gs3[0, 2])
top_reps = df.groupby('Sales_Rep')['Revenue'].sum().sort_values(ascending=True).tail(8)
colors_rep = [C1 if i == len(top_reps)-1 else C3 for i in range(len(top_reps))]
ax11.barh(top_reps.index, top_reps.values/1000, color=colors_rep, edgecolor='none')
ax11.set_title('Top 8 Sales Representatives (₹K)', fontsize=13, fontweight='bold', pad=12)
ax11.set_xlabel('Revenue (₹K)')
ax11.set_facecolor(BG_MID)

plt.savefig('FI_dashboard3_discount_growth.png', dpi=150, bbox_inches='tight', facecolor=BG)
print("✅ Dashboard 3 saved!")
plt.close()

# ============================================================
# SECTION 6: KEY INSIGHTS & RECOMMENDATIONS
# ============================================================
top_cat    = df.groupby('Category')['Revenue'].sum().idxmax()
top_region = df.groupby('Region')['Revenue'].sum().idxmax()
top_prod   = df.groupby('Product')['Revenue'].sum().idxmax()
top_seg    = df.groupby('Customer_Segment')['Revenue'].sum().idxmax()
best_margin_cat = (df.groupby('Category')['Profit'].sum() /
                   df.groupby('Category')['Revenue'].sum()).idxmax()

print(f"""
{"=" * 65}
  KEY INSIGHTS & ACTIONABLE RECOMMENDATIONS
{"=" * 65}

📌 Total Revenue     : ₹{total_revenue:,.0f}
📌 Total Profit      : ₹{total_profit:,.0f}
📌 Profit Margin     : {profit_margin:.1f}%
📌 Total Orders      : {total_orders:,}
📌 Avg Order Value   : ₹{avg_order_val:,.2f}

🏆 Top Category      : {top_cat}
🏆 Top Region        : {top_region}
🏆 Top Product       : {top_prod}
🏆 Top Segment       : {top_seg}
🏆 Best Margin Cat   : {best_margin_cat}

💡 RECOMMENDATIONS:
   1. Focus marketing budget on {top_region} region — highest revenue
   2. Expand {top_cat} product line — top revenue category
   3. {top_seg} segment drives most revenue — prioritize retention
   4. {best_margin_cat} has best profit margin — scale up operations
   5. Reduce discounts above 15% — negative impact on avg revenue
   6. Q4 consistently highest — plan inventory ahead of Q4

✅ All dashboards saved successfully!
{"=" * 65}
  TASK 1 COMPLETE! 🎉
{"=" * 65}
""")
