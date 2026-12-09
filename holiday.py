
hotel_rate = 250
car_rate = 75
city_flight = input(" Which selected major city are you flying to? ").lower()
num_nights = int(input(" how many days do you select for your hotel rental? "))
rental_days = int(input(" How many days do ypu plan on renting this vehicle? "))

def hotel_cost(nights):
    total = nights * hotel_rate
    return total

def plane_cost(city):
    if city == "los angeles":
         return 600
    elif city == "boston":
        return 500
    elif  city == "new york" or  city == "new york city":
        return 700
    elif city == "houston":
        return 500
    elif city == "miami":
        return 800
    else:
        print( " Not a valid selection, flight cost set to $0 ")
    return 0

def car_rental(days):
    total = days * car_rate
    return total

def holiday_cost(hotel, flight, car):
    total = hotel + flight + car
    return total

total_hotel = hotel_cost(num_nights)
total_flight = plane_cost(city_flight)
total_car = car_rental(rental_days)
grand_total = holiday_cost(total_hotel, total_flight, total_car)


print(f" You have selected a room rate of ${hotel_rate} a day, which values to: ${total_hotel} ")
print(f" You have selected a car rental rate of $75 a day which values to: ${total_car} ")
print(f" Your plane cost is: ${total_flight} ")
print(f" Your trip is calculated at a grand total of: ${grand_total} ")
