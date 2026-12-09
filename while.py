value = 0
value_input = int(input(" Please enter a number (enter -1 to exit) "))

while value_input != -1:
    value += value_input

    value_input = user_input = int(input(" Please enter a number (enter -1 to exit) "))

    if value_input == 0 :
         print(" 0 is an invalid input ")

    if value_input == -1:
          print(value)
          break





