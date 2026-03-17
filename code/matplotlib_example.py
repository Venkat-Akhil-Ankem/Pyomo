import matplotlib.pyplot as plt
import pandas as pd

demand_df = pd.read_csv("data/demand_medium.csv")
supply_df = pd.read_csv("data/supply_medium.csv")
cost_df = pd.read_csv('data/costs_medium.csv')


supply_dict = supply_df.set_index("supplier").to_dict()["supply"]
demand_dict = demand_df.set_index("customer").to_dict()["demand"]   
costs_dict = cost_df.set_index(["supplier", "customer"]).to_dict()["cost"]

plt.plot(supply_dict.keys(), supply_dict.values(), marker='o', label = "Supply")
plt.plot(demand_dict.keys(), demand_dict.values(), marker='o', label = "Demand", color='orange')
plt.xlabel("Supplier")
plt.ylabel("Units")
plt.title("Supply")
plt.legend()

plt.bar(supply_dict.keys(), supply_dict.values(), label = "Supply")
plt.save("output/supply.png")
plt.show()
