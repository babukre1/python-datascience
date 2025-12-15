import pandas as pd

sales = pd.read_csv('sales.csv')

# Print the head of the sales DataFrame
print(sales.head())

# Print info
print(sales.info())

# Mean and median of weekly_sales
print(sales["weekly_sales"].mean())
print(sales["weekly_sales"].median())

# Custom IQR function
def iqr(column):
    return column.quantile(0.75) - column.quantile(0.25)

# Print IQR and median
print(sales[["temperature_c", "fuel_price_usd_per_l", "unemployment"]].agg([iqr, "median"]))

# ✅ Correct filtering
sales_1_1 = sales[(sales["department"] == 1) & (sales["store"] == 1)]

# Sort by date
sales_1_1 = sales_1_1.sort_values("date", ascending=True)

# Add cumulative columns
sales_1_1["cum_weekly_sales"] = sales_1_1["weekly_sales"].cumsum()
sales_1_1["cum_max_sales"] = sales_1_1["weekly_sales"].cummax()

# Show the new columns
print(sales_1_1[["date", "weekly_sales", "cum_weekly_sales", "cum_max_sales"]])
