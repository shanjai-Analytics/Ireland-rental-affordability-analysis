import pandas as pd

rent = pd.read_csv('RIA02.20260430T120441.csv', encoding='utf-8-sig')

income = pd.read_csv('population.csv', encoding='utf-8-sig')

print("RENT DATA:")
print(rent.head())

print("\nINCOME DATA:")
print(income.head())
import os
os.chdir(r'C:\Users\SHANJ\PyCharmMiscProject')

import pandas as pd

rent = pd.read_csv('RIA02.20260430T120441.csv', encoding='utf-8-sig')
income = pd.read_csv('population.csv', encoding='utf-8-sig')

print("RENT DATA:")
print(rent.head())

print("\nINCOME DATA:")
print(income.head())
# Filter income data - keep only Both sexes and 15 years and over
income = income[
    (income['Sex'] == 'Both sexes') &
    (income['Age Group'] == '15 years and over')
]

print("FILTERED INCOME DATA:")
print(income.head(10))
print("Total rows after filter:", len(income))
# Convert annual income to monthly
income['Monthly_Income'] = income['VALUE'] / 12

print("INCOME WITH MONTHLY:")
print(income[['County', 'Year', 'VALUE', 'Monthly_Income']].head(10))
# Remove 'Co. ' from county names
income['County'] = income['County'].str.replace('Co. ', '', regex=False)

print("CLEANED COUNTIES:")
print(income['County'].unique())
income = income[income['County'] != 'Ireland']
print("Total rows:", len(income))
print(income['County'].unique())

# Rename Location to County in rent data
rent = rent.rename(columns={'Location': 'County'})

print(rent.columns.tolist())

# Rename VALUE column in each table to be clear
rent = rent.rename(columns={'VALUE': 'Monthly_Rent'})
income = income.rename(columns={'VALUE': 'Annual_Income'})

print("Rent columns:", rent.columns.tolist())
print("Income columns:", income.columns.tolist())
# Merge rent and income data on County and Year
merged = pd.merge(rent, income, on=['County', 'Year'])

print("MERGED DATA:")
print(merged.head())
print("Total rows:", len(merged))
print(merged.columns.tolist())

# Keep only the columns we need
merged = merged[['Year', 'County', 'Number of Bedrooms', 'Property Type', 'Monthly_Rent', 'Annual_Income', 'Monthly_Income']]

print(merged.head())

print(merged.columns.tolist())

merged['Affordability_pct']=merged['Monthly_Rent']/merged['Monthly_Income']*100
print(merged[['County', 'Year', 'Monthly_Rent', 'Monthly_Income', 'Affordability_pct']].head(10))
print(merged.columns.tolist())

import numpy as np
merged['Affordability_Status'] = np.where(merged['Affordability_pct'] > 30, 'Unaffordable', 'Affordable')
print(merged[['County', 'Year', 'Affordability_pct', 'Affordability_Status']].head(10))

# Save the final cleaned data
merged.to_csv('ireland_rent_affordability.csv', index=False)

print("File saved successfully!")


# Calculate average yearly rent growth per county, bedroom type, property type
def calculate_growth(x):
    data_2014 = x.loc[x['Year'] == 2014, 'Monthly_Rent'].values
    data_2024 = x.loc[x['Year'] == 2024, 'Monthly_Rent'].values
    if len(data_2014) == 0 or len(data_2024) == 0:
        return None
    return (data_2024[0] - data_2014[0]) / 10

growth = merged.groupby(['County', 'Number of Bedrooms', 'Property Type']).apply(
    calculate_growth
).reset_index()

growth.columns = ['County', 'Number of Bedrooms', 'Property Type', 'Yearly_Growth']

# Remove combinations with no growth data
growth = growth.dropna(subset=['Yearly_Growth'])

print(growth.head(10))
print("Total combinations:", len(growth))

def calculate_income_growth(x):
    data_2014 = x.loc[x['Year'] == 2014, 'Monthly_Income'].values
    data_2024 = x.loc[x['Year'] == 2024, 'Monthly_Income'].values
    if len(data_2014) == 0 or len(data_2024) == 0:
        return None
    return (data_2024[0] - data_2014[0]) / 10
income_growth = income.groupby('County').apply(calculate_income_growth).reset_index()

income_growth.columns = ['County', 'Yearly_Income_Growth']
income_growth = income_growth.dropna(subset=['Yearly_Income_Growth'])

print(income_growth)

# Get 2024 rent for each combination
rent_2024 = merged[merged['Year'] == 2024][['County', 'Number of Bedrooms', 'Property Type', 'Monthly_Rent', 'Monthly_Income']]

# Merge 2024 rent with growth rates
forecast_base = pd.merge(rent_2024, growth, on=['County', 'Number of Bedrooms', 'Property Type'])

# Merge income growth into forecast base
forecast_base = pd.merge(forecast_base, income_growth, on='County')
print("Forecast base columns:", forecast_base.columns.tolist())
print("Forecast base rows:", len(forecast_base))

# Forecast 2026, 2027, 2028
forecast_rows = []
for year in [2026, 2027, 2028]:
    years_ahead = year - 2024
    temp = forecast_base.copy()
    temp['Year'] = year
    temp['Monthly_Rent'] = temp['Monthly_Rent'] + (temp['Yearly_Growth'] * years_ahead)
    temp['Monthly_Income'] = temp['Monthly_Income'] + (temp['Yearly_Income_Growth'] * years_ahead)
    temp['Affordability_pct'] = (temp['Monthly_Rent'] / temp['Monthly_Income']) * 100
    temp['Affordability_Status'] = np.where(temp['Affordability_pct'] > 30, 'Unaffordable', 'Affordable')
    forecast_rows.append(temp)

forecast = pd.concat(forecast_rows)
print(forecast[['County', 'Year', 'Number of Bedrooms', 'Property Type', 'Monthly_Rent', 'Monthly_Income', 'Affordability_pct', 'Affordability_Status']].head(15))
print("Total forecast rows:", len(forecast))

forecast.to_csv('forecasting.csv', index=False)

print("Forecast saved successfully!")

# Drop growth rate columns from forecast
forecast = forecast.drop(columns=['Yearly_Growth', 'Yearly_Income_Growth'])

# Combine historical and forecast data
final = pd.concat([merged, forecast], ignore_index=True)

print("Final dataset shape:", final.shape)
print(final['Year'].unique())

# Save final combined file
final.to_csv('ireland_rent_complete.csv', index=False)
print("Complete file saved!")

# Remove 1-bed detached and 1-bed semi detached due to insufficient county coverage
final = final[~((final['Number of Bedrooms'] == 'One bed') &
                (final['Property Type'] == 'Detached house'))]

final = final[~((final['Number of Bedrooms'] == 'One bed') &
                (final['Property Type'] == 'Semi detached house'))]

print("Rows after removing low coverage combinations:", len(final))
print()
# Save again
final.to_csv('ireland_rent_complete.csv', index=False)
print("File saved!")