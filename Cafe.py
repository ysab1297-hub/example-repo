menu = [ "coffee", "tea", "water", "juice"]

stock = { "coffee" : 15,
        "tea" : 15,
         "water" : 10,
          "juice" : 10 
          }

price = { "coffee" : 8, 
         "tea" : 6,
         "water" : 2,
         "juice" : 3
}

c_v = stock["coffee"] * price["coffee"]
t_v = stock["tea"] * price["tea"]
w_v = stock["water"] * price["water"]
j_v = stock["juice"] * price["juice"]

total_value = c_v + t_v + w_v + j_v

print(f"${total_value} is the total value stock value.")