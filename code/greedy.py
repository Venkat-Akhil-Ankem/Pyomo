
def get_cost(cost_tuple):
    return cost_tuple[1]

def greedy_solve(supply_by_supplier, demand_by_customer, cost_by_supplier_customer, verbose = False):

    flow_by_sup_cust = {}  #Create an empty dictionary to store flow by supplier-customer pairs

    rem_supply_by_sup = supply_by_supplier.copy()
    rem_demand_by_cust = demand_by_customer.copy()

    print(sorted(cost_by_supplier_customer.items(), key = get_cost))

    sorted_costs = sorted(cost_by_supplier_customer.items(), key = lambda x: x[1])

    for cost_tuple in sorted_costs:
        print(cost_tuple)

    for key, value in sorted_costs:
        print(key, value)

    # Greedy algorithm for the transportation problem (simplet version)

    for (s, c), cost in sorted_costs:
        print(s, c, cost)

        supply = rem_supply_by_sup[s]
        demand = rem_demand_by_cust[c]

        if supply > demand:
            quantity = demand
        elif demand > supply:
            quantity = supply
        else:
            quantity = supply  # or demand, they are equal

        print(f"quantity = {quantity}")
        flow_by_sup_cust[(s,c)] = quantity

        rem_supply_by_sup[s] -= quantity
        rem_demand_by_cust[c] -= quantity

    if verbose:
        print(f"Shipment plan : {flow_by_sup_cust}")
        print(f"Remaining supply : {rem_supply_by_sup}")
        print(f"Remaining demand : {rem_demand_by_cust}")

    return flow_by_sup_cust, rem_supply_by_sup, rem_demand_by_cust


#Copy the data structure from the previous file 
supply_by_supplier = {"s1": 10, "s2": 20}
#print(supply_by_supplier["s1"])
demand_by_customer = {"c1": 18, "c2": 12}

cost_by_supplier_customer = {("s1","c1"): 5, ("s1","c2"): 7,
                            ("s2","c1"): 4, ("s2","c2"): 6  }


flows, rem_sup, rem_dem = greedy_solve(supply_by_supplier, 
                                       demand_by_customer, 
                                       cost_by_supplier_customer
                                       , verbose=True)

print("flows", flows)
print("remaining supply", rem_sup)
print("remaining demand", rem_dem)


#Copy the data structure from the previous file 
supply_by_supplier = {"s1": 16, "s2": 14}
#print(supply_by_supplier["s1"])
demand_by_customer = {"c1": 18, "c2": 12}

cost_by_supplier_customer = {("s1","c1"): 8, ("s1","c2"): 7,
                            ("s2","c1"): 4, ("s2","c2"): 2 }


flows, rem_sup, rem_dem = greedy_solve(supply_by_supplier, 
                                       demand_by_customer, 
                                       cost_by_supplier_customer
                                       , verbose=True)