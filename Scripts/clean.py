import pandas as pd

# List of your exact Netflix file names
file_names = [
    'ContentSpend', 
    'NumSubscribers', 
    'NumSubscribersByRegion', 
    'Profit', 
    'Revenue', 
    'RevenueByRegion'
]

netflix_data = {}

print("=== DAY 2: DATA INSPECTION & CLEANING ==-\n")

for file in file_names:
    path = f'{file}.csv'
    df = pd.read_csv(path)
    
    print(f"--- Processing: {file}.csv ---")
    
    # 1. Standardize Column Names
    # Removes leading/trailing spaces, converts to lowercase, and replaces spaces with underscores
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    
    # 2. Check for Missing (Null) Values
    missing_values = df.isnull().sum().sum()
    print(f"Total missing values: {missing_values}")
    
    if missing_values > 0:
        # Example cleaning action: fill missing numeric values with 0
        df = df.fillna(0)
        print(" -> Action: Filled missing values with 0.")
    else:
        print(" -> Status: No missing values found.")
        
    # 3. Check Data Types
    print(" -> Data Types:")
    print(df.dtypes)
    print("-" * 40)
    
    # Store the cleaned dataframe
    netflix_data[file] = df

print("\n[SUCCESS] All datasets have been inspected and cleaned!")