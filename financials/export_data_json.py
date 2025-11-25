import pandas as pd
import json

# Load Excel file
excel_file = '/home/ubuntu/studio_business_case/financials/Rehoboth_Studios_Financial_Model.xlsx'

# Read all scenarios
scenarios = ['Conservative', 'Realistic', 'Optimistic']
data = {}

for scenario in scenarios:
    data[scenario] = {
        'revenue': pd.read_excel(excel_file, sheet_name=f'{scenario}_Revenue').to_dict('records'),
        'expenses': pd.read_excel(excel_file, sheet_name=f'{scenario}_Expenses').to_dict('records'),
        'pl': pd.read_excel(excel_file, sheet_name=f'{scenario}_PL').to_dict('records'),
        'balance_sheet': pd.read_excel(excel_file, sheet_name=f'{scenario}_BS').to_dict('records')
    }

# Read summary
data['summary'] = pd.read_excel(excel_file, sheet_name='Summary').to_dict('records')

# Add key metrics
data['metrics'] = {
    'initial_investment': 691500,
    'breakeven_utilization': 60.8,
    'equipment_upgrades': {
        'year_2': 200000,
        'year_3': 150000
    }
}

# Save to JSON
output_file = '/home/ubuntu/rehoboth_studios_dashboard/client/public/financial_data.json'
with open(output_file, 'w') as f:
    json.dump(data, f, indent=2)

print(f"✓ Financial data exported to: {output_file}")
print(f"  Data size: {len(json.dumps(data))} bytes")
print(f"  Scenarios: {', '.join(scenarios)}")
