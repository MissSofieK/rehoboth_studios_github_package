import pandas as pd
import numpy as np
from datetime import datetime
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows

# Financial Model for Rehoboth Studios
# Date: November 21, 2025

class StudioFinancialModel:
    def __init__(self):
        self.years = 5
        self.months_per_year = 12
        
        # Exchange rates
        self.czk_to_eur = 25
        self.czk_to_usd = 23
        
        # Tax rates
        self.corporate_tax_rate = 0.21
        self.vat_rate = 0.21
        self.employer_social_rate = 0.34
        
        # Initial investment
        self.initial_capex = 691500  # CZK
        
        # Depreciation (Group 2 - 5 years, accelerated method)
        self.depreciation_years = 5
        
    def calculate_depreciation_accelerated(self, acquisition_cost):
        """Calculate accelerated depreciation for Group 2 assets (5 years)"""
        depreciation = []
        net_book_value = acquisition_cost
        coefficient = 6
        
        # Year 1
        year1_dep = acquisition_cost / 5
        depreciation.append(year1_dep)
        net_book_value -= year1_dep
        
        # Years 2-5
        for year in range(2, 6):
            if year == 5:
                # Last year takes remaining value
                year_dep = net_book_value
            else:
                year_dep = (2 * net_book_value) / (coefficient - (year - 1))
            depreciation.append(year_dep)
            net_book_value -= year_dep
            
        return depreciation
    
    def build_revenue_model(self, scenario='realistic'):
        """Build revenue projections for 5 years"""
        
        # Utilization rates by scenario
        utilization_rates = {
            'conservative': [0.15, 0.25, 0.35, 0.45, 0.55],
            'realistic': [0.25, 0.40, 0.55, 0.65, 0.75],
            'optimistic': [0.35, 0.55, 0.70, 0.80, 0.85]
        }
        
        util_rates = utilization_rates[scenario]
        
        # Available hours per month
        # Recording studio: 22 days × 10 hours = 220 hours/month
        # Podcast studio: 22 days × 8 hours = 176 hours/month
        # Rehearsal room: 22 days × 8 hours = 176 hours/month
        
        available_hours = {
            'recording': 220,
            'podcast': 176,
            'rehearsal': 176
        }
        
        # Average rates (CZK per hour)
        rates = {
            'recording': 700,  # Mix of hourly and package rates
            'podcast': 700,
            'rehearsal': 300
        }
        
        # Revenue calculations
        revenue_data = []
        
        for year in range(1, self.years + 1):
            util_rate = util_rates[year - 1]
            
            # Recording studio revenue
            recording_hours = available_hours['recording'] * self.months_per_year * util_rate
            recording_revenue = recording_hours * rates['recording']
            
            # Podcast studio revenue
            podcast_hours = available_hours['podcast'] * self.months_per_year * util_rate
            podcast_revenue = podcast_hours * rates['podcast']
            
            # Rehearsal room revenue
            rehearsal_hours = available_hours['rehearsal'] * self.months_per_year * util_rate
            rehearsal_revenue = rehearsal_hours * rates['rehearsal']
            
            # Additional services (grows with utilization)
            mixing_mastering = recording_revenue * 0.3  # 30% of recording revenue
            equipment_rental = recording_revenue * 0.05  # 5% of recording revenue
            
            # Record label revenue (starts Year 3)
            if year >= 3:
                label_revenue = 200000 * (year - 2) * (1 if scenario == 'conservative' else 1.5 if scenario == 'realistic' else 2)
            else:
                label_revenue = 0
            
            # Grant income (starts Year 2, conservative approach)
            grant_income_rates = {
                'conservative': [0, 0, 0, 0, 0],
                'realistic': [0, 100000, 200000, 400000, 500000],
                'optimistic': [50000, 200000, 800000, 1200000, 1500000]
            }
            grant_income = grant_income_rates[scenario][year - 1]
            
            total_revenue = (recording_revenue + podcast_revenue + rehearsal_revenue + 
                           mixing_mastering + equipment_rental + label_revenue + grant_income)
            
            revenue_data.append({
                'Year': year,
                'Recording Studio': recording_revenue,
                'Podcast Studio': podcast_revenue,
                'Rehearsal Room': rehearsal_revenue,
                'Mixing & Mastering': mixing_mastering,
                'Equipment Rental': equipment_rental,
                'Record Label': label_revenue,
                'Grant Income': grant_income,
                'Total Revenue': total_revenue,
                'Utilization Rate': util_rate
            })
        
        return pd.DataFrame(revenue_data)
    
    def build_expense_model(self, scenario='realistic'):
        """Build expense projections for 5 years"""
        
        # Get revenue model for variable cost calculations
        revenue_df = self.build_revenue_model(scenario)
        
        expense_data = []
        
        for year in range(1, self.years + 1):
            # Fixed costs
            if year == 1:
                facility_cost = 549000  # Year 1 (pre-VAT)
                staff_fixed = 301200  # Part-time manager + bookkeeper
            else:
                facility_cost = 798000  # Year 2+ (with VAT)
                staff_fixed = 562800 if year >= 2 else 301200  # Full-time from Year 2
            
            # Marketing (decreases over time)
            marketing_budget = [180000, 120000, 96000, 96000, 96000]
            marketing = marketing_budget[year - 1]
            
            # Software and subscriptions
            software = 18000  # Annual
            
            # Insurance
            insurance = 24000  # Annual
            
            # Utilities (incremental)
            utilities = 96000  # Annual
            
            # Maintenance (2% of equipment value)
            equipment_value = self.initial_capex + (200000 if year >= 2 else 0) + (150000 if year >= 3 else 0)
            maintenance = equipment_value * 0.02
            
            # Variable costs (based on utilization)
            util_rate = revenue_df.loc[year - 1, 'Utilization Rate']
            
            # Freelance staff costs
            recording_hours = 220 * 12 * util_rate
            freelance_engineer = recording_hours * 0.5 * 600  # 50% of hours need engineer at 600 CZK/hour
            
            # Mixing costs (variable)
            tracks_per_year = [40, 80, 120, 160, 200]
            mixing_costs = tracks_per_year[year - 1] * 0.4 * 2500  # 40% outsourced at 2500 CZK/track
            
            # Producer costs (variable)
            producer_hours = [50, 100, 200, 300, 400]
            producer_costs = producer_hours[year - 1] * 1000
            
            # Podcast technician
            podcast_hours = 176 * 12 * util_rate * 0.3  # 30% need technician
            podcast_tech_costs = podcast_hours * 500
            
            # Record label costs (starts Year 3)
            if year >= 3:
                label_costs = 200000 * (year - 2)  # Artist development, marketing
            else:
                label_costs = 0
            
            # Consumables and misc
            consumables = revenue_df.loc[year - 1, 'Total Revenue'] * 0.02  # 2% of revenue
            
            # Depreciation
            depreciation_schedule = self.calculate_depreciation_accelerated(self.initial_capex)
            depreciation = depreciation_schedule[year - 1] if year <= 5 else 0
            
            # Additional equipment depreciation (Year 2 and 3 purchases)
            if year >= 2:
                year2_depreciation_schedule = self.calculate_depreciation_accelerated(200000)
                depreciation += year2_depreciation_schedule[year - 2] if (year - 2) < 5 else 0
            
            if year >= 3:
                year3_depreciation_schedule = self.calculate_depreciation_accelerated(150000)
                depreciation += year3_depreciation_schedule[year - 3] if (year - 3) < 5 else 0
            
            total_expenses = (facility_cost + staff_fixed + marketing + software + insurance + 
                            utilities + maintenance + freelance_engineer + mixing_costs + 
                            producer_costs + podcast_tech_costs + label_costs + consumables + 
                            depreciation)
            
            expense_data.append({
                'Year': year,
                'Facility Costs': facility_cost,
                'Staff (Fixed)': staff_fixed,
                'Marketing': marketing,
                'Software & Subscriptions': software,
                'Insurance': insurance,
                'Utilities': utilities,
                'Maintenance': maintenance,
                'Freelance Engineers': freelance_engineer,
                'Mixing Costs': mixing_costs,
                'Producer Costs': producer_costs,
                'Podcast Tech': podcast_tech_costs,
                'Record Label Costs': label_costs,
                'Consumables': consumables,
                'Depreciation': depreciation,
                'Total Expenses': total_expenses
            })
        
        return pd.DataFrame(expense_data)
    
    def build_pl_statement(self, scenario='realistic'):
        """Build Profit & Loss statement"""
        
        revenue_df = self.build_revenue_model(scenario)
        expense_df = self.build_expense_model(scenario)
        
        pl_data = []
        
        for year in range(1, self.years + 1):
            revenue = revenue_df.loc[year - 1, 'Total Revenue']
            expenses = expense_df.loc[year - 1, 'Total Expenses']
            depreciation = expense_df.loc[year - 1, 'Depreciation']
            
            # EBITDA (Earnings Before Interest, Taxes, Depreciation, Amortization)
            ebitda = revenue - (expenses - depreciation)
            
            # EBIT (Earnings Before Interest and Taxes)
            ebit = revenue - expenses
            
            # Tax
            tax = max(0, ebit * self.corporate_tax_rate)
            
            # Net Income
            net_income = ebit - tax
            
            # Margins
            gross_margin = (revenue - (expenses - depreciation - expense_df.loc[year - 1, 'Staff (Fixed)'])) / revenue if revenue > 0 else 0
            ebitda_margin = ebitda / revenue if revenue > 0 else 0
            net_margin = net_income / revenue if revenue > 0 else 0
            
            pl_data.append({
                'Year': year,
                'Total Revenue': revenue,
                'Total Expenses': expenses,
                'EBITDA': ebitda,
                'EBITDA Margin %': ebitda_margin * 100,
                'Depreciation': depreciation,
                'EBIT': ebit,
                'Tax (21%)': tax,
                'Net Income': net_income,
                'Net Margin %': net_margin * 100
            })
        
        return pd.DataFrame(pl_data)
    
    def build_balance_sheet(self, scenario='realistic'):
        """Build Balance Sheet"""
        
        pl_df = self.build_pl_statement(scenario)
        expense_df = self.build_expense_model(scenario)
        
        balance_data = []
        
        # Starting position
        cash = 500000  # Initial investor capital
        retained_earnings = 0
        equipment_cost = self.initial_capex
        accumulated_depreciation = 0
        
        for year in range(1, self.years + 1):
            # Assets
            # Cash flow
            net_income = pl_df.loc[year - 1, 'Net Income']
            depreciation = expense_df.loc[year - 1, 'Depreciation']
            
            # Equipment purchases
            if year == 2:
                equipment_cost += 200000
                cash -= 200000
            if year == 3:
                equipment_cost += 150000
                cash -= 150000
            
            # Cash changes
            cash += net_income + depreciation  # Add back non-cash depreciation
            
            # Accumulated depreciation
            accumulated_depreciation += depreciation
            
            # Net equipment value
            net_equipment = equipment_cost - accumulated_depreciation
            
            # Accounts receivable (1 month of revenue)
            accounts_receivable = pl_df.loc[year - 1, 'Total Revenue'] / 12
            
            # Total assets
            total_assets = cash + accounts_receivable + net_equipment
            
            # Liabilities
            # Accounts payable (1 month of expenses excluding depreciation)
            accounts_payable = (pl_df.loc[year - 1, 'Total Expenses'] - depreciation) / 12
            
            # Deferred revenue (prepaid packages)
            deferred_revenue = pl_df.loc[year - 1, 'Total Revenue'] * 0.05  # 5% of revenue
            
            total_liabilities = accounts_payable + deferred_revenue
            
            # Equity
            share_capital = 500000  # Initial investment
            retained_earnings += net_income
            
            total_equity = share_capital + retained_earnings
            
            # Check balance
            assert abs(total_assets - (total_liabilities + total_equity)) < 1, "Balance sheet doesn't balance!"
            
            balance_data.append({
                'Year': year,
                'Cash': cash,
                'Accounts Receivable': accounts_receivable,
                'Equipment (Gross)': equipment_cost,
                'Accumulated Depreciation': -accumulated_depreciation,
                'Equipment (Net)': net_equipment,
                'Total Assets': total_assets,
                'Accounts Payable': accounts_payable,
                'Deferred Revenue': deferred_revenue,
                'Total Liabilities': total_liabilities,
                'Share Capital': share_capital,
                'Retained Earnings': retained_earnings,
                'Total Equity': total_equity,
                'Total Liabilities + Equity': total_liabilities + total_equity
            })
        
        return pd.DataFrame(balance_data)
    
    def calculate_breakeven(self, scenario='realistic'):
        """Calculate breakeven point"""
        
        expense_df = self.build_expense_model(scenario)
        
        # Year 1 fixed costs (monthly)
        year1_fixed_monthly = (expense_df.loc[0, 'Facility Costs'] + 
                               expense_df.loc[0, 'Staff (Fixed)'] + 
                               expense_df.loc[0, 'Marketing'] + 
                               expense_df.loc[0, 'Software & Subscriptions'] + 
                               expense_df.loc[0, 'Insurance'] + 
                               expense_df.loc[0, 'Utilities']) / 12
        
        # Average contribution margin per hour
        avg_revenue_per_hour = 600  # Weighted average across all services
        avg_variable_cost_per_hour = 320  # Engineer + utilities + consumables
        contribution_margin = avg_revenue_per_hour - avg_variable_cost_per_hour
        
        # Breakeven hours per month
        breakeven_hours_monthly = year1_fixed_monthly / contribution_margin
        
        # Breakeven utilization
        total_available_hours = (220 + 176 + 176)  # Recording + Podcast + Rehearsal
        breakeven_utilization = breakeven_hours_monthly / total_available_hours
        
        return {
            'Fixed Costs (Monthly)': year1_fixed_monthly,
            'Contribution Margin per Hour': contribution_margin,
            'Breakeven Hours (Monthly)': breakeven_hours_monthly,
            'Total Available Hours (Monthly)': total_available_hours,
            'Breakeven Utilization %': breakeven_utilization * 100
        }
    
    def calculate_roi_metrics(self, scenario='realistic'):
        """Calculate ROI and payback period"""
        
        pl_df = self.build_pl_statement(scenario)
        
        # Initial investment
        initial_investment = self.initial_capex
        
        # Cumulative cash flow
        cumulative_cash_flow = 0
        payback_year = None
        
        for year in range(1, self.years + 1):
            net_income = pl_df.loc[year - 1, 'Net Income']
            depreciation = pl_df.loc[year - 1, 'Depreciation']
            cash_flow = net_income + depreciation  # Add back non-cash depreciation
            
            cumulative_cash_flow += cash_flow
            
            if payback_year is None and cumulative_cash_flow >= initial_investment:
                payback_year = year
        
        # ROI calculation (5-year)
        total_net_income = pl_df['Net Income'].sum()
        roi_5year = (total_net_income / initial_investment) * 100
        
        # Average annual ROI
        avg_annual_roi = roi_5year / self.years
        
        return {
            'Initial Investment': initial_investment,
            'Total Net Income (5 years)': total_net_income,
            'ROI (5 years) %': roi_5year,
            'Average Annual ROI %': avg_annual_roi,
            'Payback Period (years)': payback_year if payback_year else '>5'
        }

# Generate models for all scenarios
def generate_all_scenarios():
    model = StudioFinancialModel()
    
    scenarios = ['conservative', 'realistic', 'optimistic']
    results = {}
    
    for scenario in scenarios:
        print(f"\nGenerating {scenario.upper()} scenario...")
        
        results[scenario] = {
            'revenue': model.build_revenue_model(scenario),
            'expenses': model.build_expense_model(scenario),
            'pl': model.build_pl_statement(scenario),
            'balance_sheet': model.build_balance_sheet(scenario),
            'breakeven': model.calculate_breakeven(scenario),
            'roi': model.calculate_roi_metrics(scenario)
        }
    
    return results

if __name__ == "__main__":
    print("Rehoboth Studios - Financial Model Generator")
    print("=" * 60)
    
    results = generate_all_scenarios()
    
    # Save to Excel
    output_file = '/home/ubuntu/studio_business_case/financials/Rehoboth_Studios_Financial_Model.xlsx'
    
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        for scenario in ['conservative', 'realistic', 'optimistic']:
            # Revenue
            results[scenario]['revenue'].to_excel(writer, sheet_name=f'{scenario.title()}_Revenue', index=False)
            
            # Expenses
            results[scenario]['expenses'].to_excel(writer, sheet_name=f'{scenario.title()}_Expenses', index=False)
            
            # P&L
            results[scenario]['pl'].to_excel(writer, sheet_name=f'{scenario.title()}_PL', index=False)
            
            # Balance Sheet
            results[scenario]['balance_sheet'].to_excel(writer, sheet_name=f'{scenario.title()}_BS', index=False)
        
        # Summary sheet
        summary_data = []
        for scenario in ['conservative', 'realistic', 'optimistic']:
            pl_df = results[scenario]['pl']
            summary_data.append({
                'Scenario': scenario.title(),
                'Year 1 Revenue': pl_df.loc[0, 'Total Revenue'],
                'Year 5 Revenue': pl_df.loc[4, 'Total Revenue'],
                'Year 1 Net Income': pl_df.loc[0, 'Net Income'],
                'Year 5 Net Income': pl_df.loc[4, 'Net Income'],
                'Breakeven Utilization %': results[scenario]['breakeven']['Breakeven Utilization %'],
                'Payback Period (years)': results[scenario]['roi']['Payback Period (years)'],
                '5-Year ROI %': results[scenario]['roi']['ROI (5 years) %']
            })
        
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
    
    print(f"\nFinancial model saved to: {output_file}")
    print("\nSummary:")
    print(summary_df.to_string(index=False))

