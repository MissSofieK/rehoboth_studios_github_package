# Rehoboth Studios - Business Case & Financial Analysis

**Comprehensive financial projections and business analysis for a scaled-down recording studio operation in Prague, Czech Republic**

---

## 📊 Executive Summary

This repository contains a complete, investment-ready business case for **Rehoboth Studios**, a professional recording studio featuring:

- **82% reduction in CAPEX** from original plan (3.9M CZK → 691,500 CZK)
- **Pay-as-you-go staffing model** minimizing fixed costs
- **Three financial scenarios** (Conservative, Realistic, Optimistic)
- **5-year projections** with Czech tax-compliant depreciation
- **Comprehensive risk analysis** with mitigation strategies
- **Interactive financial dashboard** for data visualization

### Key Metrics (Realistic Scenario)

| Metric | Value |
|--------|-------|
| **Initial Investment** | 691,500 CZK (~27,660 EUR) |
| **Breakeven Utilization** | 60.8% |
| **Year 1 Revenue** | 1,151,700 CZK |
| **Year 5 Revenue** | 4,855,100 CZK |
| **Payback Period** | 5 years |
| **5-Year ROI** | 0.6% (Realistic), 636.5% (Optimistic) |

---

## 📁 Repository Structure

```
studio_business_case/
├── financials/
│   ├── Rehoboth_Studios_Financial_Model.xlsx    # Complete financial model
│   ├── financial_model_v2.py                     # Python model generator
│   └── create_visualizations.py                  # Chart generation script
│
├── documents/
│   ├── operational_model_design.md               # Scaled-down operational model
│   └── risk_analysis.md                          # Comprehensive risk analysis
│
├── research/
│   ├── czech_studio_rates.md                     # Market rate research
│   ├── czech_freelance_rates.md                  # Freelance staff costs
│   ├── czech_tax_depreciation.md                 # Tax and depreciation rules
│   ├── equipment_costs_summary.md                # Equipment pricing
│   └── grant_opportunities.md                    # EU and Czech grant eligibility
│
├── assets/
│   ├── chart_revenue_comparison.png              # Revenue by scenario
│   ├── chart_net_income.png                      # Net income progression
│   ├── chart_revenue_breakdown.png               # Revenue by service
│   ├── chart_ebitda_margin.png                   # EBITDA margin trends
│   ├── chart_utilization.png                     # Utilization rates
│   ├── chart_cumulative_cashflow.png             # Cash flow analysis
│   └── chart_expense_breakdown.png               # Expense allocation
│
└── README.md                                      # This file
```

---

## 🎯 Business Model Overview

### Core Services

1. **Recording Studio** - Professional music recording (700-800 CZK/hour)
2. **Podcast Studio** - Podcast recording and production (600-800 CZK/hour)
3. **Rehearsal Room** - Band rehearsal space (300-350 CZK/hour)
4. **Post-Production** - Mixing, mastering, editing services
5. **Record Label** - Gospel artist development (Year 3+)

### Operational Model

**Lean Structure**:
- Part-time studio manager (Year 1) → Full-time (Year 2+)
- Outsourced bookkeeping
- **Pay-as-you-go freelance engineers** (no fixed technical staff costs)
- Flexible scaling based on demand

**Revenue Streams**:
- Studio services (primary)
- Mixing/mastering services
- Equipment rental
- Record label operations (Year 3+)
- Grant funding (supplementary)

### Target Market

- Independent artists (Czech and expat musicians)
- Gospel and church artists (Rehoboth Center network)
- Podcasters and content creators
- Bands (rehearsal services)
- Commercial clients (voiceovers, jingles)

---

## 💰 Financial Projections

### Three Scenarios

#### Conservative Scenario
- **Year 1 Utilization**: 15%
- **Year 5 Utilization**: 55%
- **Year 1 Revenue**: 691,020 CZK
- **Year 5 Revenue**: 3,133,740 CZK
- **Status**: Remains unprofitable through Year 5 (requires cost optimization)

#### Realistic Scenario (Base Case)
- **Year 1 Utilization**: 25%
- **Year 5 Utilization**: 75%
- **Year 1 Revenue**: 1,151,700 CZK | Net Loss: -558,864 CZK
- **Year 5 Revenue**: 4,855,100 CZK | Net Income: 745,824 CZK
- **Payback Period**: 5 years
- **5-Year ROI**: 0.6%

#### Optimistic Scenario
- **Year 1 Utilization**: 35%
- **Year 5 Utilization**: 85%
- **Year 1 Revenue**: 1,662,380 CZK | Net Loss: -169,278 CZK
- **Year 5 Revenue**: 6,615,780 CZK | Net Income: 2,021,347 CZK
- **Payback Period**: 3 years
- **5-Year ROI**: 636.5%

### Equipment Investment

| Year | Investment | Purpose |
|------|-----------|---------|
| **Year 1** | 691,500 CZK | Core studio setup (recording, podcast, rehearsal) |
| **Year 2** | 200,000 CZK | Premium microphones, preamps, plugins |
| **Year 3** | 150,000 CZK | Analog outboard gear, expanded mic collection |
| **Total** | 1,041,500 CZK | 3-year equipment investment |

### Czech Tax Treatment

- **Depreciation Method**: Accelerated (Group 2 - Audio-visual equipment)
- **Depreciation Period**: 5 years
- **Corporate Tax Rate**: 21%
- **VAT Rate**: 21%
- **Capitalization Threshold**: 80,000 CZK

---

## 📈 Key Visualizations

### Revenue Comparison by Scenario
![Revenue Comparison](assets/chart_revenue_comparison.png)

### Net Income Progression
![Net Income](assets/chart_net_income.png)

### Revenue Breakdown (Realistic Scenario)
![Revenue Breakdown](assets/chart_revenue_breakdown.png)

### Utilization Rates
![Utilization](assets/chart_utilization.png)

### Cumulative Cash Flow
![Cash Flow](assets/chart_cumulative_cashflow.png)

---

## 🎨 Interactive Dashboard

A professional web dashboard is included for interactive data exploration:

**Dashboard Features**:
- Scenario comparison (Conservative/Realistic/Optimistic)
- Revenue and expense analysis
- P&L statements and EBITDA tracking
- Balance sheet projections
- Key metrics and KPIs
- Dark/light theme toggle
- Responsive design

**Access Dashboard**:
- Dashboard files located in separate repository (see deployment section)
- Live preview available via Manus platform
- Deployable to any static hosting (Vercel, Netlify, GitHub Pages)

---

## 🔍 Research & Market Data

### Czech Studio Market Rates (2025)

| Studio | Rate (CZK/hour) | Positioning |
|--------|----------------|-------------|
| **Sunline Sound** | 700-1,200 | Mid-market |
| **The Barn** | 1,500-1,850 | Premium |
| **Budget Studios** | 500-800 | Entry-level |
| **Rehoboth Studios** | 700-800 | **Mid-market competitive** |

### Freelance Staff Costs

- **Sound Engineer**: 600 CZK/hour or 4,000 CZK/day
- **Mix Engineer**: 2,500-3,000 CZK/track
- **Music Producer**: 1,000 CZK/hour (project-based)
- **Podcast Technician**: 500 CZK/hour

### Grant Opportunities

**Eligible Programs**:
- **Creative Europe** (Culture sub-programme)
- **Culture Moves Europe** (artist mobility)
- **Czech Ministry of Culture** (cultural projects)
- **Czech Audiovisual Fund** (music video production)

**Projected Grant Income**:
- Conservative: 0 CZK (Years 1-5)
- Realistic: 0-500,000 CZK (Years 2-5)
- Optimistic: 50,000-1,500,000 CZK (Years 1-5)

---

## ⚠️ Risk Analysis

### High-Priority Risks

1. **Low Studio Utilization**
   - **Mitigation**: Pre-launch marketing, flexible pricing, built-in customer base (Rehoboth Center)
   - **Breakeven**: 60.8% utilization required

2. **Cash Flow Constraints**
   - **Mitigation**: Increase initial capital to 1,200,000 CZK, phased equipment purchases
   - **Year 1 cash requirement**: ~612,000 CZK

3. **Revenue Shortfall**
   - **Mitigation**: Revenue diversification, market expansion, pricing optimization
   - **Contingency**: Adjust pricing, increase marketing, explore new revenue streams

### Medium-Priority Risks

- Freelance staff availability
- Equipment failure
- Competitive pressure
- Economic downturn
- Record label underperformance

### Risk Management

- Weekly utilization and cash flow monitoring
- Quarterly risk review meetings
- Contingency plans for all high-priority risks
- Insurance coverage (equipment, liability, business interruption)

---

## 🛠️ Equipment List

### Recording Studio (415,000 CZK)

**Audio Interface**: Focusrite Scarlett 18i20 (25,000 CZK)

**Studio Monitors**: 2× Yamaha HS8 pairs (40,000 CZK)

**Microphones**:
- 2× Audio-Technica AT4050 (40,000 CZK)
- 1× Shure SM7B (10,000 CZK)
- 2× Shure SM57 (5,000 CZK)
- 2× Shure SM58 (5,000 CZK)

**Mixing Console**: PreSonus StudioLive 16 (30,000 CZK)

**Computer & Software**: Mac Mini M2 Pro + Logic Pro X + Plugins (50,000 CZK)

**Acoustic Treatment**: Panels, bass traps, diffusers (50,000 CZK)

**Accessories**: Cables, stands, headphones, etc. (70,000 CZK)

### Podcast Studio (64,000 CZK)

- 4× Rode PodMic microphones (16,000 CZK)
- Focusrite Scarlett 4i4 interface (8,000 CZK)
- 4× Rode PSA1+ boom arms (16,000 CZK)
- 4× Audio-Technica ATH-M50x headphones (16,000 CZK)
- Accessories (8,000 CZK)

### Rehearsal Room (151,000 CZK)

- PA system (Yamaha MG16XU + JBL EON615) (45,000 CZK)
- Pearl Export drum kit with cymbals (43,000 CZK)
- 2× Guitar amplifiers (16,000 CZK)
- Bass amplifier (12,000 CZK)
- Yamaha P-125 digital piano (18,000 CZK)
- Microphones and cables (17,000 CZK)

---

## 📊 Financial Model Usage

### Excel Model

Open `financials/Rehoboth_Studios_Financial_Model.xlsx` to view:

- Revenue projections (all scenarios)
- Expense breakdowns
- P&L statements
- Balance sheets
- Summary comparison

### Python Model Generator

```bash
cd financials
python3 financial_model_v2.py
```

Generates fresh financial model with all scenarios and exports to Excel.

### Visualization Generator

```bash
cd financials
python3 create_visualizations.py
```

Creates all charts and saves to `assets/` directory.

---

## 🚀 Dashboard Deployment

### Prerequisites

- Node.js 22+ and pnpm
- Modern web browser

### Local Development

```bash
cd rehoboth_studios_dashboard
pnpm install
pnpm dev
```

Visit `http://localhost:3000`

### Production Build

```bash
pnpm build
```

Deploy `dist/` folder to:
- **Vercel**: `vercel deploy`
- **Netlify**: Drag & drop `dist/` folder
- **GitHub Pages**: Push to `gh-pages` branch

---

## 📝 Documentation

### Key Documents

1. **Operational Model Design** (`documents/operational_model_design.md`)
   - Scaled-down business model
   - Staffing strategy (pay-as-you-go)
   - Service offerings and pricing
   - Record label approach
   - Facility requirements

2. **Risk Analysis** (`documents/risk_analysis.md`)
   - Operational, financial, market, strategic risks
   - Mitigation strategies
   - Contingency plans
   - Risk matrix and prioritization

3. **Market Research** (`research/` directory)
   - Czech studio rates and competition
   - Freelance staff costs
   - Equipment pricing
   - Tax and depreciation rules
   - Grant opportunities

---

## 🎯 Success Factors

### Critical Success Factors

1. **Quality of Service** - Professional, reliable, friendly
2. **Competitive Pricing** - Value for money
3. **Marketing Effectiveness** - Reaching target customers
4. **Operational Efficiency** - Maximizing utilization
5. **Financial Discipline** - Controlling costs, managing cash flow

### Competitive Advantages

1. **Lean Cost Structure** - Lower breakeven, competitive pricing
2. **Faith-Based Mission** - Unique positioning in market
3. **Flexible Service Model** - Accommodates various budgets
4. **Built-in Customer Base** - Rehoboth Center network (500+ members)
5. **Cultural Diversity** - European and African music focus
6. **Professional Quality** - No compromise on equipment/service

---

## 📞 Contact & Support

**Project**: Rehoboth Studios Business Case
**Location**: Prague, Czech Republic
**Organization**: Rehoboth Center

For questions or additional information about this business case, please contact the Rehoboth Center leadership team.

---

## 📄 License & Usage

This business case and financial model are proprietary to Rehoboth Studios and Rehoboth Center. All rights reserved.

**Permitted Use**:
- Internal review and decision-making
- Investor presentations
- Grant applications
- Strategic planning

**Prohibited Use**:
- Redistribution without permission
- Commercial use by third parties
- Modification without attribution

---

## 🙏 Acknowledgments

**Research & Analysis**: Based on comprehensive market research of Prague recording studio market, Czech tax regulations, and EU grant programs.

**Data Sources**:
- Czech recording studios (Sunline Sound, The Barn, etc.)
- PWC Czech Republic Tax Summaries
- Creative Europe Programme
- Czech Ministry of Culture
- Professional equipment retailers

**Methodology**: Conservative financial modeling with multiple scenarios, Czech tax-compliant depreciation, and comprehensive risk analysis.

---

**Last Updated**: November 21, 2025
**Version**: 1.0
**Status**: Investment-Ready Business Case
