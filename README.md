# Ireland-rental-affordability-analysis
County-level rental affordability analysis and 3-year forecast using RTB and CSO Ireland data
# Ireland Rental Affordability Crisis: A County-Level Analysis (2014–2028)

## Business Question
At current rent growth rates, when will your county become unaffordable — and which bedroom type will cross the line first?

## Key Findings
- **24 of 26 counties** were unaffordable for at least one property type in 2024
- **Dublin** average monthly rent reached **€2,226** in 2024 — nearly 3x Donegal (€833)
- Ireland crossed the national 30% affordability threshold in **2023**
- Monthly rent grew **2.4x faster** than monthly income between 2014 and 2024
- **COVID-19** temporarily reduced unaffordable counties from 13 (2019) to 9 (2020), but the crisis rebounded sharply
- By **2028**, all but 2 counties are projected to be unaffordable

## Data Sources
- **RTB (Residential Tenancies Board)** — Average monthly rent by county, bedroom type, and property type (2014–2024)
- **CSO (Central Statistics Office)** — Median annual earnings by county (2014–2024), Table EHQ21

## Methodology

### Affordability Calculation
- Monthly Income = Annual Earnings / 12
- Affordability % = (Monthly Rent / Monthly Income) x 100
- Affordable = below 30% | Unaffordable = above 30% (international standard)

### Forecasting (2026–2028)
- Calculated average yearly rent growth per county, bedroom type, and property type using: (2024 rent - 2014 rent) / 10
- Calculated average yearly income growth per county using: (2024 income - 2014 income) / 10
- Applied both growth rates forward to project 2026, 2027, and 2028 values
- Assumption: Growth rates continue at the same average pace as 2014–2024

### Data Cleaning
- Filtered income data to "Both sexes" and "15 years and over" for a representative working population figure
- Removed 1-bed detached and 1-bed semi-detached combinations due to insufficient county coverage (fewer than 5 counties reporting)
- Standardised county names across both datasets for accurate merging

## Tools Used
- **Python** (Pandas) — Data cleaning, merging, affordability calculation, and forecasting
- **SQL** (MySQL) — Business queries and data validation
- **Tableau Public** — Interactive dashboard and data visualisation

## Project Structure
```
ireland-rental-affordability-analysis/
├── Ireland_rent_analysis.py    # Python data pipeline
├── rent_queries.sql            # SQL business queries
├── ireland_rent_complete.csv   # Final clean dataset (2014–2028)
└── README.md                   # Project documentation
```

## SQL Queries Included
1. Counties unaffordable per year (2014–2024) — tracks the crisis spreading
2. Counties affordable per year
3. Top 5 most expensive counties in 2024
4. Top 5 cheapest counties in 2024
5. Affordability status breakdown by county in 2024
6. Most unaffordable bedroom type in 2024

## Dashboard
[View the live interactive dashboard on Tableau Public](https://public.tableau.com/app/profile/shanjai.c/viz/IrelandRentalAffordabilityCrisis/Dashboard2)

## Recommendations
Based on the analysis:
1. Counties within 5% of the 30% threshold should be priority areas for rent control policy before they cross the affordability line
2. Two-bed apartments remain the most affordable option in the majority of counties — targeted supply of this property type would have the widest impact
3. The east coast commuter belt (Dublin, Wicklow, Kildare, Meath, Louth) has been unaffordable since 2017 — transport investment to make western counties commutable could redistribute rental demand

## Author
**Shanjai Chinnamma Reddy**
- LinkedIn: [linkedin.com/in/shanjaic](https://linkedin.com/in/shanjaic)
- GitHub: [github.com/shanjai-Analytics](https://github.com/shanjai-Analytics)
