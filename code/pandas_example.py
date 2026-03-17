import pandas as pd
from greedy import greedy_solve

demand_df = pd.read_csv("data/demand_medium.csv")
supply_df = pd.read_csv("data/supply_medium.csv")

cost_df = pd.read_csv('data/costs_medium.csv')

print(cost_df)

print(cost_df.head()) # first 5 rows
print(cost_df.head(7)) 
print(cost_df.tail()) # last 5 rows

print(cost_df["cost"])
print(cost_df["cost"].head(10))
print(type(cost_df["cost"]))
print(type(cost_df[["cost"]]))

print(cost_df[["supplier", "cost"]])


print(cost_df.loc[3])
print(cost_df.loc[[3,6], ["supplier", "cost"]])

print(cost_df.loc[3:6])


print(cost_df.describe())
print(cost_df["cost"].describe())

print(cost_df["cost"].mean())

print(cost_df[cost_df["cost"] > 10])
print(cost_df[(cost_df["cost"] > 10) & (cost_df["cost"] < 13)])


## Converting a DataFrame to a dictionary

print(supply_df.to_dict())
print(supply_df.set_index("supplier").to_dict()["supply"])

supply_dict = supply_df.set_index("supplier").to_dict()["supply"]
demand_dict = demand_df.set_index("customer").to_dict()["demand"]   

costs_dict = cost_df.set_index(["supplier", "customer"]).to_dict()["cost"]

print(costs_dict)

greedy_solve(supply_dict, demand_dict, costs_dict, verbose=True)