import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import numpy as np

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 7)
plt.rcParams['font.size'] = 10

# Load data
excel_file = '/home/ubuntu/studio_business_case/financials/Rehoboth_Studios_Financial_Model.xlsx'

# Read all scenarios
scenarios = ['Conservative', 'Realistic', 'Optimistic']
revenue_dfs = {}
pl_dfs = {}

for scenario in scenarios:
    revenue_dfs[scenario] = pd.read_excel(excel_file, sheet_name=f'{scenario}_Revenue')
    pl_dfs[scenario] = pd.read_excel(excel_file, sheet_name=f'{scenario}_PL')

# Chart 1: Revenue Comparison by Scenario
fig, ax = plt.subplots(figsize=(12, 7))
x = np.arange(1, 6)
width = 0.25

for i, scenario in enumerate(scenarios):
    revenue = revenue_dfs[scenario]['Total Revenue'] / 1000000  # Convert to millions
    ax.bar(x + (i - 1) * width, revenue, width, label=scenario, alpha=0.8)

ax.set_xlabel('Year', fontweight='bold')
ax.set_ylabel('Revenue (Million CZK)', fontweight='bold')
ax.set_title('5-Year Revenue Projections by Scenario', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels([f'Year {i}' for i in range(1, 6)])
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('/home/ubuntu/studio_business_case/assets/chart_revenue_comparison.png', dpi=300, bbox_inches='tight')
print("✓ Chart 1: Revenue Comparison saved")

# Chart 2: Net Income Progression
fig, ax = plt.subplots(figsize=(12, 7))

for scenario in scenarios:
    net_income = pl_dfs[scenario]['Net Income'] / 1000000
    ax.plot(x, net_income, marker='o', linewidth=2, label=scenario, markersize=8)

ax.axhline(y=0, color='red', linestyle='--', linewidth=1, alpha=0.5)
ax.set_xlabel('Year', fontweight='bold')
ax.set_ylabel('Net Income (Million CZK)', fontweight='bold')
ax.set_title('5-Year Net Income Projections by Scenario', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels([f'Year {i}' for i in range(1, 6)])
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('/home/ubuntu/studio_business_case/assets/chart_net_income.png', dpi=300, bbox_inches='tight')
print("✓ Chart 2: Net Income Progression saved")

# Chart 3: Revenue Breakdown (Realistic Scenario)
fig, ax = plt.subplots(figsize=(12, 7))
realistic_rev = revenue_dfs['Realistic']

categories = ['Recording Studio', 'Podcast Studio', 'Rehearsal Room', 'Mixing & Mastering', 'Record Label', 'Grant Income']
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b']

bottom = np.zeros(5)
for i, category in enumerate(categories):
    values = realistic_rev[category].values / 1000
    ax.bar(x, values, label=category, bottom=bottom, color=colors[i], alpha=0.85)
    bottom += values

ax.set_xlabel('Year', fontweight='bold')
ax.set_ylabel('Revenue (Thousand CZK)', fontweight='bold')
ax.set_title('Revenue Breakdown by Service (Realistic Scenario)', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels([f'Year {i}' for i in range(1, 6)])
ax.legend(loc='upper left')
ax.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('/home/ubuntu/studio_business_case/assets/chart_revenue_breakdown.png', dpi=300, bbox_inches='tight')
print("✓ Chart 3: Revenue Breakdown saved")

# Chart 4: EBITDA Margin Progression
fig, ax = plt.subplots(figsize=(12, 7))

for scenario in scenarios:
    ebitda_margin = pl_dfs[scenario]['EBITDA Margin %']
    ax.plot(x, ebitda_margin, marker='s', linewidth=2, label=scenario, markersize=8)

ax.axhline(y=0, color='red', linestyle='--', linewidth=1, alpha=0.5)
ax.set_xlabel('Year', fontweight='bold')
ax.set_ylabel('EBITDA Margin (%)', fontweight='bold')
ax.set_title('5-Year EBITDA Margin by Scenario', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels([f'Year {i}' for i in range(1, 6)])
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('/home/ubuntu/studio_business_case/assets/chart_ebitda_margin.png', dpi=300, bbox_inches='tight')
print("✓ Chart 4: EBITDA Margin saved")

# Chart 5: Utilization Rates
fig, ax = plt.subplots(figsize=(12, 7))

for scenario in scenarios:
    utilization = revenue_dfs[scenario]['Utilization %']
    ax.plot(x, utilization, marker='D', linewidth=2, label=scenario, markersize=8)

ax.axhline(y=60.8, color='red', linestyle='--', linewidth=1.5, alpha=0.7, label='Breakeven (60.8%)')
ax.set_xlabel('Year', fontweight='bold')
ax.set_ylabel('Utilization Rate (%)', fontweight='bold')
ax.set_title('Studio Utilization Rates by Scenario', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels([f'Year {i}' for i in range(1, 6)])
ax.set_ylim(0, 100)
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('/home/ubuntu/studio_business_case/assets/chart_utilization.png', dpi=300, bbox_inches='tight')
print("✓ Chart 5: Utilization Rates saved")

# Chart 6: Cumulative Cash Flow (Realistic Scenario)
fig, ax = plt.subplots(figsize=(12, 7))

realistic_pl = pl_dfs['Realistic']
realistic_exp = pd.read_excel(excel_file, sheet_name='Realistic_Expenses')

cumulative_cf = []
cf_sum = -691500  # Initial investment

for year in range(5):
    net_income = realistic_pl.loc[year, 'Net Income']
    depreciation = realistic_exp.loc[year, 'Depreciation']
    cash_flow = net_income + depreciation
    
    # Subtract equipment purchases
    if year == 1:  # Year 2
        cash_flow -= 200000
    if year == 2:  # Year 3
        cash_flow -= 150000
    
    cf_sum += cash_flow
    cumulative_cf.append(cf_sum / 1000000)

ax.plot(x, cumulative_cf, marker='o', linewidth=3, color='#2ca02c', markersize=10)
ax.axhline(y=0, color='red', linestyle='--', linewidth=1.5, alpha=0.7, label='Breakeven Point')
ax.fill_between(x, cumulative_cf, 0, where=np.array(cumulative_cf) < 0, alpha=0.3, color='red', label='Negative Cash Flow')
ax.fill_between(x, cumulative_cf, 0, where=np.array(cumulative_cf) >= 0, alpha=0.3, color='green', label='Positive Cash Flow')

ax.set_xlabel('Year', fontweight='bold')
ax.set_ylabel('Cumulative Cash Flow (Million CZK)', fontweight='bold')
ax.set_title('Cumulative Cash Flow - Realistic Scenario', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels([f'Year {i}' for i in range(1, 6)])
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('/home/ubuntu/studio_business_case/assets/chart_cumulative_cashflow.png', dpi=300, bbox_inches='tight')
print("✓ Chart 6: Cumulative Cash Flow saved")

# Chart 7: Expense Breakdown (Realistic Scenario, Year 1)
fig, ax = plt.subplots(figsize=(10, 10))

realistic_exp_y1 = pd.read_excel(excel_file, sheet_name='Realistic_Expenses')
expense_categories = ['Facility', 'Staff (Fixed)', 'Marketing', 'Freelance Engineers', 
                     'Mixing Costs', 'Producer Costs', 'Utilities', 'Depreciation']
expense_values = [realistic_exp_y1.loc[0, cat] for cat in expense_categories]

colors_pie = plt.cm.Set3(range(len(expense_categories)))
explode = [0.05 if v == max(expense_values) else 0 for v in expense_values]

ax.pie(expense_values, labels=expense_categories, autopct='%1.1f%%', startangle=90,
       colors=colors_pie, explode=explode, textprops={'fontsize': 10})
ax.set_title('Year 1 Expense Breakdown (Realistic Scenario)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/ubuntu/studio_business_case/assets/chart_expense_breakdown.png', dpi=300, bbox_inches='tight')
print("✓ Chart 7: Expense Breakdown saved")

print("\n✓ All visualizations created successfully!")
print(f"  Location: /home/ubuntu/studio_business_case/assets/")
