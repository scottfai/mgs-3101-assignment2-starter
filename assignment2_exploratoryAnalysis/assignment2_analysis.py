import pandas as pd

sales = pd.read_csv("data/Sales-Export_2019-2020.csv")

print(sales.shape)
print(sales.dtypes)
print(sales.columns)
print(sales.head())
print(sales.isna().sum())
print(sales["cost"].agg(["count", "mean", "median", "min", "max", "std"]))

print(sales.groupby("country")["cost"].mean())

highest_cost = sales["cost"].idxmax()
print(sales.loc[highest_cost])

lowest_cost = sales["cost"].idxmin()
print(sales.loc[lowest_cost])

average_cost = sales["cost"].mean()

cost_threshold = 50000

if average_cost > cost_threshold:
    print("Average cost is above the threshold.")
else:
    print("Average cost is below the threshold.")

print("Findings Summary")
print("The dataset contains 1,000 sales records from multiple countries.")
print("Average cost was analyzed across countries.")
print("The highest and lowest cost records were identified.")
print("These findings describe this dataset only.")