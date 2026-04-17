import pandas as pd
import numpy as np
import datetime
import random
import os

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

def generate_synthetic_data(num_records=500):
    print("Generating synthetic expense and income data...")
    
    # Define start and end date for the data generation (Last 1 year)
    end_date = datetime.date.today()
    start_date = end_date - datetime.timedelta(days=365)
    
    # Define categories
    expense_categories = {
        'Food & Dining': (50, 500, 0.3),    # (min_amt, max_amt, weight/frequency)
        'Transport': (20, 300, 0.2),
        'Rent': (10000, 25000, 0.05),
        'Utilities': (500, 3000, 0.05),
        'Entertainment': (200, 2000, 0.15),
        'Shopping': (500, 5000, 0.1),
        'Health': (300, 3000, 0.05),
        'Miscellaneous': (100, 1000, 0.1)
    }
    
    income_categories = {
        'Salary': (40000, 80000),      # typically 1 per month
        'Freelance': (5000, 20000),    # occasional
        'Investment Returns': (1000, 5000) # occasional
    }
    
    data = []
    
    # Generate Expense Records
    for _ in range(num_records):
        date = start_date + datetime.timedelta(days=random.randint(0, 365))
        
        # Pick category based on weight
        cat_labels = list(expense_categories.keys())
        cat_weights = [expense_categories[k][2] for k in cat_labels]
        category = random.choices(cat_labels, weights=cat_weights, k=1)[0]
        
        # Generate Amount based on category ranges
        min_amt, max_amt, _ = expense_categories[category]
        amount = round(random.uniform(min_amt, max_amt), 2)
        
        description = f"{category} expense"
        
        data.append([date, category, description, amount, 'Expense'])
        
    # Generate Monthly Salary and some occasional incomes
    for month in range(1, 13):
        # Salary is around 1st of every month
        month_start = datetime.date(year=start_date.year if month >= start_date.month else end_date.year, month=month, day=1)
        # Assuming fixed salary roughly for the person
        salary_amt = 60000 
        data.append([month_start, 'Salary', 'Monthly salary', salary_amt, 'Income'])
        
        # Add random freelance or investment
        if random.random() > 0.6:  # 40% chance of freelance income that month
            dt = month_start + datetime.timedelta(days=random.randint(1, 28))
            amt = round(random.uniform(*income_categories['Freelance']), 2)
            data.append([dt, 'Freelance', 'Freelance project', amt, 'Income'])

    # Create DataFrame
    df = pd.DataFrame(data, columns=['Date', 'Category', 'Description', 'Amount', 'Type'])
    
    # Sort chronologically
    df.sort_values('Date', inplace=True)
    
    # Make sure 'data' folder exists
    os.makedirs('data', exist_ok=True)
    
    # Save raw data to CSV
    output_path = 'data/expenses.csv'
    df.to_csv(output_path, index=False)
    print(f"Success! Generated {len(df)} records successfully. Saved at {output_path}")

if __name__ == "__main__":
    generate_synthetic_data()
