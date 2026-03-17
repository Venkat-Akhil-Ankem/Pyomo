#from greedy import greedy_solve
import greedy as gr

#Copy the data structure from the previous file 
supply_by_supplier = {"s1": 16, "s2": 14}
#print(supply_by_supplier["s1"])
demand_by_customer = {"c1": 18, "c2": 12}

cost_by_supplier_customer = {("s1","c1"): 8, ("s1","c2"): 7,
                            ("s2","c1"): 4, ("s2","c2"): 2 }


flows, rem_sup, rem_dem = gr.greedy_solve(supply_by_supplier, 
                                       demand_by_customer, 
                                       cost_by_supplier_customer
                                       , verbose=True)

print("flows", flows)
print("remaining supply", rem_sup)
print("remaining demand", rem_dem)