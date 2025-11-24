import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
import os


df = pd.read_csv('../data/transactions.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month


df.dropna(inplace=True)


monthly_spend = df.groupby('Month')['Amount'].sum()
category_spend = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
merchant_spend = df.groupby('Merchant')['Amount'].sum().sort_values(ascending=False)

print("\n=== Monthly Spending ===")
print(monthly_spend)
print("\n=== Category Spending ===")
print(category_spend)
print("\n=== Merchant Spending ===")
print(merchant_spend)


model = IsolationForest(contamination=0.03, random_state=42)
df['fraud_score'] = model.fit_predict(df[['Amount']])
fraud = df[df['fraud_score'] == -1]

print("\n=== Suspicious Transactions (Top 10) ===")
print(fraud.head(10))

os.makedirs('../output', exist_ok=True)


monthly_spend.plot(kind='bar', title='Monthly Spending')
plt.savefig('../output/monthly_spend.png')
plt.close()

category_spend.plot(kind='pie', autopct='%1.1f%%', title='Category Spending')
plt.savefig('../output/category_spend.png')
plt.close()


fraud.to_csv('../output/fraud_transactions.csv', index=False)

print("\n All outputs saved in output/ folder")


