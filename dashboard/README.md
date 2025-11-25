# Rehoboth Studios Dashboard

Interactive financial dashboard for visualizing business case data.

## Quick Start

```bash
# Install dependencies
pnpm install

# Run development server
pnpm dev

# Build for production
pnpm build
```

## Features

- Scenario comparison (Conservative/Realistic/Optimistic)
- Revenue and expense analysis
- P&L and Balance Sheet visualization
- Interactive charts and metrics
- Dark/light theme toggle
- Responsive design

## Technology Stack

- React 19
- Tailwind CSS 4
- shadcn/ui components
- Vite build tool

## Deployment

Deploy the `dist/` folder after building to:
- Vercel
- Netlify
- GitHub Pages
- Any static hosting service

## Data Files

Financial data is loaded from:
- `client/public/financial_data.json` - JSON data export
- `client/public/Rehoboth_Studios_Financial_Model.xlsx` - Excel model
- `client/public/chart_*.png` - Pre-generated charts

