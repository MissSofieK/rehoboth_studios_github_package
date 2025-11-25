import pandas as pd
import numpy as np

class StudioFinancialModel:
    def __init__(self):
        self.years = 5
        self.initial_capex = 691500
        self.corporate_tax_rate = 0.21
        
    def calculate_depreciation_accelerated(self, acquisition_cost):
        """5-year accelerated depreciation"""
        depreciation = []
        nbv = acquisition_cost
        
        # Year 1: 20%
        dep1 = acquisition_cost * 0.20
        depreciation.append(dep1)
        nbv -= dep1
        
        # Year 2: 32%
        dep2 = nbv * 0.40
        depreciation.append(dep2)
        nbv -= dep2
        
        # Year 3: 24%
        dep3 = nbv * 0.333
        depreciation.append(dep3)
        nbv -= dep3
        
        # Year 4: 16%
        dep4 = nbv * 0.50
        depreciation.append(dep4)
        nbv -= dep4
        
        # Year 5: remaining
        depreciation.append(nbv)
        
        return depreciation
    
    def build_revenue_model(self, scenario='realistic'):
        utilization_rates = {
            'conservative': [0.15, 0.25, 0.35, 0.45, 0.55],
            'realistic': [0.25, 0.40, 0.55, 0.65, 0.75],
            'optimistic': [0.35, 0.55, 0.70, 0.80, 0.85]
        }
        
        util_rates = utilization_rates[scenario]
        revenue_data = []
        
        for year in range(1, 6):
            util = util_rates[year - 1]
            
            # Recording: 220 hrs/month × 12 × util × 700 CZK
            recording = 220 * 12 * util * 700
            
            # Podcast: 176 hrs/month × 12 × util × 700 CZK
            podcast = 176 * 12 * util * 700
            
            # Rehearsal: 176 hrs/month × 12 × util × 300 CZK
            rehearsal = 176 * 12 * util * 300
            
            # Additional services
            mixing = recording * 0.3
            equipment = recording * 0.05
            
            # Record label (Year 3+)
            label = 0
            if year >= 3:
                multiplier = 1 if scenario == 'conservative' else (1.5 if scenario == 'realistic' else 2)
                label = 200000 * (year - 2) * multiplier
            
            # Grants
            grant_rates = {
                'conservative': [0, 0, 0, 0, 0],
                'realistic': [0, 100000, 200000, 400000, 500000],
                'optimistic': [50000, 200000, 800000, 1200000, 1500000]
            }
            grants = grant_rates[scenario][year - 1]
            
            total = recording + podcast + rehearsal + mixing + equipment + label + grants
            
            revenue_data.append({
                'Year': year,
                'Recording Studio': recording,
                'Podcast Studio': podcast,
                'Rehearsal Room': rehearsal,
                'Mixing & Mastering': mixing,
                'Equipment Rental': equipment,
                'Record Label': label,
                'Grant Income': grants,
                'Total Revenue': total,
                'Utilization %': util * 100
            })
        
        return pd.DataFrame(revenue_data)
    
    def build_expense_model(self, scenario='realistic'):
        revenue_df = self.build_revenue_model(scenario)
        expense_data = []
        
        for year in range(1, 6):
            # Fixed costs
            facility = 549000 if year == 1 else 798000
            staff = 301200 if year == 1 else 562800
            marketing = [180000, 120000, 96000, 96000, 96000][year - 1]
            software = 18000
            insurance = 24000
            utilities = 96000
            
            # Equipment value for maintenance
            eq_value = self.initial_capex
            if year >= 2:
                eq_value += 200000
            if year >= 3:
                eq_value += 150000
            maintenance = eq_value * 0.02
            
            # Variable costs
            util = revenue_df.loc[year - 1, 'Utilization %'] / 100
            
            freelance = 220 * 12 * util * 0.5 * 600
            mixing_cost = [40, 80, 120, 160, 200][year - 1] * 0.4 * 2500
            producer = [50, 100, 200, 300, 400][year - 1] * 1000
            podcast_tech = 176 * 12 * util * 0.3 * 500
            
            label_cost = 0
            if year >= 3:
                label_cost = 200000 * (year - 2)
            
            consumables = revenue_df.loc[year - 1, 'Total Revenue'] * 0.02
            
            # Depreciation
            dep = self.calculate_depreciation_accelerated(self.initial_capex)[year - 1]
            if year >= 2:
                dep += self.calculate_depreciation_accelerated(200000)[year - 2]
            if year >= 3:
                dep += self.calculate_depreciation_accelerated(150000)[year - 3]
            
            total = (facility + staff + marketing + software + insurance + utilities + 
                    maintenance + freelance + mixing_cost + producer + podcast_tech + 
                    label_cost + consumables + dep)
            
            expense_data.append({
                'Year': year,
                'Facility': facility,
                'Staff (Fixed)': staff,
                'Marketing': marketing,
                'Software': software,
                'Insurance': insurance,
                'Utilities': utilities,
                'Maintenance': maintenance,
                'Freelance Engineers': freelance,
                'Mixing Costs': mixing_cost,
                'Producer Costs': producer,
                'Podcast Tech': podcast_tech,
                'Label Costs': label_cost,
                'Consumables': consumables,
                'Depreciation': dep,
                'Total Expenses': total
            })
        
        return pd.DataFrame(expense_data)
    
    def build_pl_statement(self, scenario='realistic'):
        revenue_df = self.build_revenue_model(scenario)
        expense_df = self.build_expense_model(scenario)
        
        pl_data = []
        
        for year in range(1, 6):
            revenue = revenue_df.loc[year - 1, 'Total Revenue']
            expenses = expense_df.loc[year - 1, 'Total Expenses']
            depreciation = expense_df.loc[year - 1, 'Depreciation']
            
            ebitda = revenue - (expenses - depreciation)
            ebit = revenue - expenses
            tax = max(0, ebit * self.corporate_tax_rate)
            net_income = ebit - tax
            
            ebitda_margin = (ebitda / revenue * 100) if revenue > 0 else 0
            net_margin = (net_income / revenue * 100) if revenue > 0 else 0
            
            pl_data.append({
                'Year': year,
                'Total Revenue': revenue,
                'Total Expenses': expenses,
                'EBITDA': ebitda,
                'EBITDA Margin %': ebitda_margin,
                'Depreciation': depreciation,
                'EBIT': ebit,
                'Tax (21%)': tax,
                'Net Income': net_income,
                'Net Margin %': net_margin
            })
        
        return pd.DataFrame(pl_data)
    
    def build_balance_sheet(self, scenario='realistic'):
        pl_df = self.build_pl_statement(scenario)
        expense_df = self.build_expense_model(scenario)
        
        balance_data = []
        cash = 500000
        retained_earnings = 0
        equipment_cost = self.initial_capex
        accumulated_dep = 0
        
        for year in range(1, 6):
            net_income = pl_df.loc[year - 1, 'Net Income']
            depreciation = expense_df.loc[year - 1, 'Depreciation']
            
            if year == 2:
                equipment_cost += 200000
                cash -= 200000
            if year == 3:
                equipment_cost += 150000
                cash -= 150000
            
            cash += net_income + depreciation
            accumulated_dep += depreciation
            net_equipment = equipment_cost - accumulated_dep
            
            accounts_receivable = pl_df.loc[year - 1, 'Total Revenue'] / 12
            total_assets = cash + accounts_receivable + net_equipment
            
            accounts_payable = (pl_df.loc[year - 1, 'Total Expenses'] - depreciation) / 12
            deferred_revenue = pl_df.loc[year - 1, 'Total Revenue'] * 0.05
            total_liabilities = accounts_payable + deferred_revenue
            
            share_capital = 500000
            retained_earnings += net_income
            total_equity = share_capital + retained_earnings
            
            balance_data.append({
                'Year': year,
                'Cash': cash,
                'Accounts Receivable': accounts_receivable,
                'Equipment (Net)': net_equipment,
                'Total Assets': total_assets,
                'Accounts Payable': accounts_payable,
                'Deferred Revenue': deferred_revenue,
                'Total Liabilities': total_liabilities,
                'Share Capital': share_capital,
                'Retained Earnings': retained_earnings,
                'Total Equity': total_equity
            })
        
        return pd.DataFrame(balance_data)
    
    def calculate_metrics(self, scenario='realistic'):
        pl_df = self.build_pl_statement(scenario)
        
        # Breakeven
        expense_df = self.build_expense_model(scenario)
        fixed_monthly = (expense_df.loc[0, 'Facility'] + expense_df.loc[0, 'Staff (Fixed)'] + 
                        expense_df.loc[0, 'Marketing'] + expense_df.loc[0, 'Software'] + 
                        expense_df.loc[0, 'Insurance'] + expense_df.loc[0, 'Utilities']) / 12
        
        contribution_margin = 600 - 320
        breakeven_hours = fixed_monthly / contribution_margin
        breakeven_util = breakeven_hours / 572 * 100
        
        # ROI
        cumulative_cf = 0
        payback = None
        for year in range(1, 6):
            net_income = pl_df.loc[year - 1, 'Net Income']
            depreciation = expense_df.loc[year - 1, 'Depreciation']
            cf = net_income + depreciation
            cumulative_cf += cf
            if payback is None and cumulative_cf >= self.initial_capex:
                payback = year
        
        total_net_income = pl_df['Net Income'].sum()
        roi_5year = (total_net_income / self.initial_capex) * 100
        
        return {
            'Breakeven Utilization %': breakeven_util,
            'Payback Period (years)': payback if payback else '>5',
            '5-Year ROI %': roi_5year,
            'Total Net Income (5 years)': total_net_income
        }

# Generate all scenarios
print("Rehoboth Studios - Financial Model")
print("=" * 60)

model = StudioFinancialModel()
results = {}

for scenario in ['conservative', 'realistic', 'optimistic']:
    print(f"\nGenerating {scenario.upper()} scenario...")
    results[scenario] = {
        'revenue': model.build_revenue_model(scenario),
        'expenses': model.build_expense_model(scenario),
        'pl': model.build_pl_statement(scenario),
        'balance_sheet': model.build_balance_sheet(scenario),
        'metrics': model.calculate_metrics(scenario)
    }

# Save to Excel
output_file = '/home/ubuntu/studio_business_case/financials/Rehoboth_Studios_Financial_Model.xlsx'

with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    for scenario in ['conservative', 'realistic', 'optimistic']:
        results[scenario]['revenue'].to_excel(writer, sheet_name=f'{scenario.title()}_Revenue', index=False)
        results[scenario]['expenses'].to_excel(writer, sheet_name=f'{scenario.title()}_Expenses', index=False)
        results[scenario]['pl'].to_excel(writer, sheet_name=f'{scenario.title()}_PL', index=False)
        results[scenario]['balance_sheet'].to_excel(writer, sheet_name=f'{scenario.title()}_BS', index=False)
    
    # Summary
    summary_data = []
    for scenario in ['conservative', 'realistic', 'optimistic']:
        pl = results[scenario]['pl']
        metrics = results[scenario]['metrics']
        summary_data.append({
            'Scenario': scenario.title(),
            'Year 1 Revenue (CZK)': f"{pl.loc[0, 'Total Revenue']:,.0f}",
            'Year 5 Revenue (CZK)': f"{pl.loc[4, 'Total Revenue']:,.0f}",
            'Year 1 Net Income (CZK)': f"{pl.loc[0, 'Net Income']:,.0f}",
            'Year 5 Net Income (CZK)': f"{pl.loc[4, 'Net Income']:,.0f}",
            'Breakeven Util %': f"{metrics['Breakeven Utilization %']:.1f}%",
            'Payback (years)': metrics['Payback Period (years)'],
            '5-Year ROI %': f"{metrics['5-Year ROI %']:.1f}%"
        })
    
    summary_df = pd.DataFrame(summary_data)
    summary_df.to_excel(writer, sheet_name='Summary', index=False)

print(f"\n✓ Financial model saved to: {output_file}")
print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
for row in summary_data:
    print(f"\n{row['Scenario'].upper()} SCENARIO:")
    for key, value in row.items():
        if key != 'Scenario':
            print(f"  {key}: {value}")
