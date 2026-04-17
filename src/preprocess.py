import pandas as pd
import os

def preprocess_data():
    print("Starting data cleaning and preprocessing...")
    
    input_path = 'data/expenses.csv'
    output_path = 'data/cleaned_expenses.csv'
    
    if not os.path.exists(input_path):
        print(f"Error: Raw data file {input_path} not found!")
        return
    
    # 1. Load data
    df = pd.read_csv(input_path)
    
    # 2. Check and handle missing values
    # Drop rows where critical fields are missing
    df = df.dropna(subset=['Date', 'Amount', 'Category', 'Type'])
    
    # 3. Type Conversion
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    
    # 4. Standardize text
    df['Category'] = df['Category'].astype(str).str.strip().str.title()
    df['Type'] = df['Type'].astype(str).str.strip().str.title()
    
    # 5. Feature Engineering
    df['Month'] = df['Date'].dt.month_name()
    df['Month_Num'] = df['Date'].dt.month
    df['Year'] = df['Date'].dt.year
    df['Day'] = df['Date'].dt.day
    df['Weekday'] = df['Date'].dt.day_name()
    df['YearMonth'] = df['Date'].dt.to_period('M').astype(str) # For plotting chronological trends easily
    
    # 6. Save cleaned data
    df.to_csv(output_path, index=False)
    print(f"Success! Data cleaned successfully. Shape: {df.shape}")
    print(f"Success! Saved cleaned dataset to {output_path}")

if __name__ == "__main__":
    preprocess_data()
