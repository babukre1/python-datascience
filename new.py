import pandas as pd;
sales = pd.read_csv('sales.csv')


# Missing values percentage
missing = sales.isnull().mean() * 100

print("Missing values (%):")
print(missing)