print(" welcome to the Vente Buffet")
meal_cost = 29.00
tuesday_discount = 20
# the logical error is that it was added instead of calculated correctly 29 *.20  = 5.8 --> 29 - 5.8 = $23.2 = total
total = meal_cost + tuesday_discount

print(f" your price for discounted tuedays is ${total} ")