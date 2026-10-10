import pandas as pd

sales = pd.read_csv("data/Sales-Export_2019-2020.csv")

print(sales.shape)
print(sales.dtypes)
print(sales.head())