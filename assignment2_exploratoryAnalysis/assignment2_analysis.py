import pandas as pd

sales = pd.read_csv("data/Sales-Export_2019-2020.csv")
sales.columns = sales.columns.str.strip().str.replace(" ", "_")
sales["order_value_EUR"] = sales["order_value_EUR"].str.replace(",", "").astype(float)
print(sales.shape)
print(sales.dtypes)
print(sales.columns)
print(sales.head())
print(sales.isna().sum())
print(sales[["cost", "order_value_EUR"]].agg(["count", "mean", "median", "min", "max", "std"]))
print(sales.groupby("country")["cost"].mean())
print(sales.groupby("country")["cost"].sum())
highest_cost = sales["cost"].idxmax()
print(sales.loc[highest_cost])
print(sales.nlargest(5, "cost"))

lowest_cost = sales["cost"].idxmin()
print(sales.loc[lowest_cost])

average_cost = sales["cost"].mean()

# Use 50,000 as a benchmark to evaluate average cost.
cost_threshold = 50000

if average_cost > cost_threshold:
    print("Average cost is above the threshold.")
else:
    print("Average cost is below the threshold.")

print("Findings Summary")
print("The dataset contains 1,000 sales records with no missing values.")
print("The average cost is 94,369.31.")
print("The average order value is 113,361.74 EUR.")
print("Luxembourg has the highest average cost.")
print("Denmark has the lowest average cost.")
print("These findings are limited to the 2019-2020 dataset.")