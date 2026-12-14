import pandas as pd
import os

print("=== DAY 3: FEATURE ENGINEERING & MERGING ==-\n")

# 1. Load and clean column names for all 6 datasets
file_names = ['ContentSpend', 'NumSubscribers', 'NumSubscribersByRegion', 'Profit', 'Revenue', 'RevenueByRegion']
netflix_data = {}

for file in file_names:
    path = f'{file}.csv'
    df = pd.read_csv(path)
    # Standardize column headers to lowercase with underscores
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    netflix_data[file] = df

# 2. Merge Global Financial & Subscriber Datasets on 'year'
# Start with the Revenue dataframe
df_global = netflix_data['Revenue']

# Iteratively merge Profit, NumSubscribers, and ContentSpend
for file in ['Profit', 'NumSubscribers', 'ContentSpend']:
    df_global = pd.merge(df_global, netflix_data[file], on='year', how='outer')

# Sort chronologically by year and reset index
df_global = df_global.sort_values('year').reset_index(drop=True)

# 3. Feature Engineering: Create New Analytical Metrics
# Profit Margin Percentage = (Profit / Revenue) * 100
df_global['profit_margin_%'] = (df_global['profit'] / df_global['revenue']) * 100

# ARPU (Average Revenue Per User) = (Revenue in millions / Subscribers in millions)
df_global['arpu'] = (df_global['revenue'] * 1000) / df_global['subscribers']

print("--- Master Global Dataset Preview ---")
print(df_global.head())
print("\n" + "="*50 + "\n")

# 4. Export Cleaned Datasets for Power BI
# Create an output directory named 'cleaned_data'
os.makedirs('cleaned_data', exist_ok=True)

# Save global and regional tables
df_global.to_csv('cleaned_data/Master_Global_Metrics.csv', index=False)
netflix_data['NumSubscribersByRegion'].to_csv('cleaned_data/Master_Subscribers_Region.csv', index=False)
netflix_data['RevenueByRegion'].to_csv('cleaned_data/Master_Revenue_Region.csv', index=False)

 