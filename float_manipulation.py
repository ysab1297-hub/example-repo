import statistics

numbers =[]

print( " Please enter 10 numbers.")

for i in range (1,11):
    user_input = float(input(f" Please input number {i} : "))
    numbers.append(user_input)

    total = sum(numbers)
    print(f" The sum total is {total}.")

    maximium = max(numbers)
    print(f"the maximum number is {maximium}")

    minimum = min(numbers)
    print(f" the minimum number is { minimum}")

    average = statistics.mean(numbers)
    new_average = round(average, 2)
    print(f" the average number is {new_average}")

    middle = statistics.median(numbers)
    print(f" the median number is {middle}.")



 

