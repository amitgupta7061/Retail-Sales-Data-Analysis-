# Retail Sales Data Analysis Project

# 1. Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Load dataset
# Replace 'retail_sales.csv' with your dataset path
df = pd.read_csv("retail_sales.csv")

# 3. Preview data
print("First 5 rows of dataset:")
print(df.head())
print("\nDataset info:")
print(df.info())
print("\nMissing values:")
print(df.isnull().sum())

# 4. Data Cleaning
# Drop rows with missing values (or you can fill with mean/median)
df = df.dropna()

# Convert date column if present
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'])

# 5. Basic Analysis
print("\nTotal Revenue:", (df['Quantity'] * df['Price']).sum())
print("Top 5 Products by Sales:")
print(df.groupby('Product')['Quantity'].sum().sort_values(ascending=False).head())

# 6. Visualization

# Sales by product
plt.figure(figsize=(8,5))
df.groupby('Product')['Quantity'].sum().sort_values(ascending=False).head(10).plot(kind='bar')
plt.title("Top 10 Products by Quantity Sold")
plt.ylabel("Units Sold")
plt.xlabel("Product")
plt.show()

# Sales trend over time
if 'Date' in df.columns:
    df.groupby('Date')['Quantity'].sum().plot(figsize=(10,5))
    plt.title("Sales Trend Over Time")
    plt.ylabel("Units Sold")
    plt.xlabel("Date")
    plt.show()

# Revenue by category (if column exists)
if 'Category' in df.columns:
    category_revenue = (df['Quantity'] * df['Price']).groupby(df['Category']).sum()
    category_revenue.plot(kind='bar', figsize=(8,5))
    plt.title("Revenue by Category")
    plt.ylabel("Revenue")
    plt.show()

