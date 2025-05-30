import pandas as pd
import numpy as np

# LOAD THE DATASETS
sales = pd.read_csv('Sales.csv')
mine = pd.read_csv('Mine.csv')

#  CLEAN THE SALES DATASET

## 2.1 Handle missing values
# Fill missing 'Customer Name' with 'Unknown'
sales['Customer Name'] = sales['Customer Name'].fillna('Unknown')

# Fill missing 'Quantity', 'Unit Price', and 'Total Revenue' with 0 (or decide appropriate strategy)
sales['Quantity'] = sales['Quantity'].fillna(0)
sales['Unit Price'] = sales['Unit Price'].fillna(0)
sales['Total Revenue'] = sales['Total Revenue'].fillna(0)

## 2.2 Fix inconsistent date formats
sales['Order Date'] = pd.to_datetime(sales['Order Date'].astype(str).str.replace("'", ""), errors='coerce')

## 2.3 Remove duplicate rows
sales = sales.drop_duplicates()

## 2.4 Fix wrong data
# Remove rows with negative Quantity or Total Revenue
sales = sales[(sales['Quantity'] >= 0) & (sales['Total Revenue'] >= 0)]

## 2.5 Drop unnecessary columns
# (In this example, all columns are relevant, so no drops needed unless you decide otherwise.)

# 3️⃣ CLEAN THE MINE DATASET

## 3.1 Handle missing values
# Fill missing 'Pulse', 'Maxpulse' with median
mine['Pulse'] = mine['Pulse'].fillna(mine['Pulse'].median())
mine['Maxpulse'] = mine['Maxpulse'].fillna(mine['Maxpulse'].median())
mine['Calories'] = mine['Calories'].fillna(mine['Calories'].median())
mine['Date'] = mine['Date'].fillna('Unknown')

## 3.2 Fix inconsistent date formats
mine['Date'] = mine['Date'].astype(str).str.replace("'", "")
mine['Date'] = pd.to_datetime(mine['Date'], errors='coerce')

## 3.3 Remove duplicate rows
mine = mine.drop_duplicates()

## 3.4 Fix wrong data
# Remove rows with impossible Duration values (e.g. over 300 min unless that’s normal)
mine = mine[mine['Duration'] <= 300]
mine = mine[mine['Calories'] >= 0]

## 3.5 Drop unnecessary columns
# (Again, all columns are relevant here.)

# 4️⃣ SAVE CLEANED DATASETS
sales.to_csv('Cleaned_Sales.csv', index=False)
mine.to_csv('Cleaned_Mine.csv', index=False)

print("Cleaning complete. Cleaned datasets saved as 'Cleaned_Sales.csv' and 'Cleaned_Mine.csv'.")
