print('Hello, World!') # Hashtag is used for comments in Python

# supplier capacity
s1 = 10
s2 = 20

# customer demand
c1 = 18
c2 = 12

#cost matrix
s1_c1 = 5
s1_c2 = 7
s2_c1 = 4
s2_c2 = 6

print(type(s1))
print(type("my string"))

print(f"s1={s1}")

supply = [10,20]
demand = [18,12]
costs = [5,7,4,6] 

mixed = [5, "test", 3.14, [3, 54.6, "hello"]]

len(demand) # give the number of elements in a list
# max and min can give the maximum and minimum values in a list

# print(list(range(100,0,-2))) # The last element is always excluded

supply.append(5)
print(supply)
supply.pop() # removes the last element
print(supply)

supply_by_supplier = {"s1": 10, "s2": 20}
#print(supply_by_supplier["s1"])
demand_by_customer = {"c1": 18, "c2": 12}

costs_by_supplier_customer = {("s1","c1"): 5, ("s1","c2"): 7,
                            ("s2","c1"): 4, ("s2","c2"): 6  }

print(costs_by_supplier_customer[("s1","c2")])

print(costs_by_supplier_customer.keys())
print(costs_by_supplier_customer.values())
print(costs_by_supplier_customer.items())