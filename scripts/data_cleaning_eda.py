import os
import pandas as pd
import numpy as np

def run_data_cleaning_and_eda():
    raw_path = os.path.join("data", "raw_retail_sales.csv")
    clean_path = os.path.join("data", "retail_sales.csv")

    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"Raw dataset not found at {raw_path}. Run generate_dataset.py first.")

    print("=" * 60)
    print("RETAIL SALES DATASET - AUTOMATED DATA CLEANING & EDA PIPELINE")
    print("=" * 60)

    # 1. Load Raw Data
    df = pd.read_csv(raw_path)
    initial_rows = len(df)
    print(f"\n[1] INITIAL DATASET METRICS:")
    print(f"    - Total Rows Loaded: {initial_rows:,}")
    print(f"    - Total Columns: {df.shape[1]}")

    # 2. String Trimming & Formatting Clean-up
    str_cols = df.select_dtypes(include=['object']).columns
    for col in str_cols:
        df[col] = df[col].astype(str).str.strip()

    # 3. Duplicate Removal
    duplicate_count = df.duplicated().sum()
    print(f"\n[2] DUPLICATE AUDIT:")
    print(f"    - Exact Duplicate Rows Identified: {duplicate_count}")
    if duplicate_count > 0:
        df = df.drop_duplicates().reset_index(drop=True)
        print(f"    - Cleaned Row Count: {len(df):,}")

    # 4. Missing Value Imputation
    null_counts = df.isnull().sum()
    print(f"\n[3] MISSING VALUE AUDIT:")
    for col, null_n in null_counts.items():
        if null_n > 0:
            print(f"    - Column '{col}': {null_n} missing values")

    # Impute missing Postal Codes using City/State mode mapping
    if df['Postal Code'].isnull().sum() > 0 or (df['Postal Code'] == '').sum() > 0 or (df['Postal Code'] == 'nan').sum() > 0:
        df['Postal Code'] = df['Postal Code'].replace(['', 'nan'], np.nan)
        postal_mapping = df.groupby(['State', 'City'])['Postal Code'].transform(lambda x: x.mode()[0] if not x.mode().empty else '90001')
        df['Postal Code'] = df['Postal Code'].fillna(postal_mapping)
        print("    -> Successfully imputed missing Postal Codes based on State/City metadata.")

    # 5. Data Type Formatting & Validation
    print(f"\n[4] DATA TYPE & CHRONOLOGY VALIDATION:")
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])

    # Chronology Check: Ship Date >= Order Date
    invalid_dates = (df['Ship Date'] < df['Order Date']).sum()
    print(f"    - Chronology Violations (Ship Date < Order Date): {invalid_dates}")

    # Order Fulfillment Lead Time in Days
    df['Fulfillment Days'] = (df['Ship Date'] - df['Order Date']).dt.days

    # Numeric formatting
    df['Sales'] = df['Sales'].round(2)
    df['Profit'] = df['Profit'].round(2)
    df['Quantity'] = df['Quantity'].astype(int)
    df['Discount'] = df['Discount'].round(2)

    # 6. Outlier Analysis (IQR Method on Sales & Profit)
    print(f"\n[5] OUTLIER & ANOMALY DETECTION (IQR METHOD):")
    for field in ['Sales', 'Profit']:
        Q1 = df[field].quantile(0.25)
        Q3 = df[field].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = df[(df[field] < lower_bound) | (df[field] > upper_bound)]
        print(f"    - {field} IQR: [{Q1:.2f}, {Q3:.2f}] | Outliers (> Q3+1.5*IQR): {len(outliers):,} ({len(outliers)/len(df)*100:.1f}%)")

    # 7. Derived Business KPI Calculated Fields
    print(f"\n[6] CALCULATED FIELD ENRICHMENT:")

    # Cost Price & Unit Costs
    df['Cost Price'] = (df['Sales'] - df['Profit']).round(2)
    df['Unit Cost'] = (df['Cost Price'] / df['Quantity']).round(2)
    df['Profit Margin %'] = np.where(df['Sales'] > 0, (df['Profit'] / df['Sales'] * 100).round(2), 0.0)

    # Profit Status & Discount Tier
    df['Profit Status'] = np.where(df['Profit'] > 0, 'Profitable', np.where(df['Profit'] < 0, 'Loss Making', 'Break Even'))
    df['Discount Tier'] = pd.cut(
        df['Discount'],
        bins=[-0.01, 0.0, 0.15, 0.30, 1.0],
        labels=['No Discount', 'Low (1-15%)', 'Medium (16-30%)', 'High (>30%)']
    )

    print("    -> Added derived fields: Cost Price, Unit Cost, Profit Margin %, Profit Status, Discount Tier, Fulfillment Days")

    # 8. Export Cleaned Dataset
    df['Order Date'] = df['Order Date'].dt.strftime('%Y-%m-%d')
    df['Ship Date'] = df['Ship Date'].dt.strftime('%Y-%m-%d')
    df.to_csv(clean_path, index=False)

    print(f"\n[7] FINAL EXPORT:")
    print(f"    - Clean CSV File Saved: {clean_path}")
    print(f"    - Final Clean Records Count: {len(df):,}")

    # Summary KPI Printing
    print("\n" + "=" * 60)
    print("EXECUTIVE BUSINESS KPI SUMMARY")
    print("=" * 60)
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    total_orders = df['Order ID'].nunique()
    total_quantity = df['Quantity'].sum()
    avg_margin = (total_profit / total_sales) * 100
    aov = total_sales / total_orders

    print(f"  1. Total Sales:          ${total_sales:,.2f}")
    print(f"  2. Total Profit:         ${total_profit:,.2f}")
    print(f"  3. Overall Profit Margin: {avg_margin:.2f}%")
    print(f"  4. Total Orders:          {total_orders:,}")
    print(f"  5. Total Quantity Sold:   {total_quantity:,}")
    print(f"  6. Average Order Value:  ${aov:,.2f}")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    run_data_cleaning_and_eda()
