correct_name = ["john"]
incorrect_name = []

while True:

    user_input = input( " Enter your name: ").lower()

    if user_input.lower() in correct_name:
        break
    else: 
        incorrect_name.append(user_input)

print(incorrect_name)