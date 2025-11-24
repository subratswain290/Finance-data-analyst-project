import pandas as pd
import numpy as np
from random import choice, randint
from datetime import datetime, timedelta
import os

# Settings
num_rows = 300  # number of transactions
categories = ['Food', 'Shopping', 'Travel', 'Bills', 'Entertainment', 'Salary']
merchants = ['Amazon', 'Flipkart', 'Zomato', 'Netflix', 'Uber', 'Local Market', 'Salary Bank']
payment_modes = ['Card', 'UPI', 'Cash']

data = []
start_date = datetime(2025, 1, 1)

for _ in range(num_rows):
    date = start_date + timedelta(days=randint(0, 330))
    amount = round(np.random.uniform(50, 5000), 2)
    category = choice(categories)
    merchant = choice(merchants)
    mode = choice(payment_modes)
    type_ = 'Credit' if category == 'Salary' else 'Debit'
    data.append([date.strftime('%Y-%m-%d'), amount, type_, merchant, category, mode])

df = pd.DataFrame(data, columns=['Date', 'Amount', 'Type', 'Merchant', 'Category', 'Payment_Mode'])

# Make sure data folder exists
os.makedirs('../data', exist_ok=True)
df.to_csv('../data/transactions.csv', index=False)

print("Dataset generated at data/transactions.csv")

