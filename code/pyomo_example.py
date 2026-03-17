from pyomo.environ import *
import pandas as pd

demand_df = pd.read_csv("data/demand_medium.csv")
supply_df = pd.read_csv("data/supply_medium.csv")
cost_df = pd.read_csv('data/costs_medium.csv')


supply_dict = supply_df.set_index("supplier").to_dict()["supply"]
demand_dict = demand_df.set_index("customer").to_dict()["demand"]   
costs_dict = cost_df.set_index(["supplier", "customer"]).to_dict()["cost"]

# Define the model
model = ConcreteModel()

model.S = Set(initialize = supply_dict.keys())
model.C = Set(initialize = demand_dict.keys())

model.x = Var(model.S, model.C, domain=NonNegativeReals)

# Objective

model.obj = Objective(expr = sum(costs_dict[(i,j)] * model.x[(i,j)]
                                 for i in model.S for j in model.C),
                                 sense = minimize)

# Constraints

model.sup_const = Constraint(model.S,
                             rule = lambda m, i: sum(m.x[i,j] 
                                                     for j in m.C) <= supply_dict[i])

model.dem_const = Constraint(model.C,
                                rule = lambda m, j: sum(m.x[i,j]
                                                        for i in m.S) >= demand_dict[j])

solver = SolverFactory('gurobi')

results = solver.solve(model, tee= True)

print(value(model.x["S1", "C8"]))
