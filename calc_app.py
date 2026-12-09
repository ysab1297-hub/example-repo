saved_values = []

while True:
    print("\n--- Calculator Menu ---")
    print("Select 1 to access calculator")
    print("Select 2 to access previous calculations")
    print("Select 3 to exit")

    try:
        user_input = int(input("Please select 1, 2, or 3: "))
    except ValueError:
        print("Invalid Entry. Please enter a number (1, 2, or 3).")
        continue

    if user_input == 1:
        while True:
            try:
                x = float(input("Please enter your first number: "))
                break
            except ValueError:
                print("Invalid Entry")

        while True:
            try:
                y = float(input("Please enter your second number: "))
                break
            except ValueError:
                print("Invalid Entry")

        operation = input("Enter operation type (*, -, /, +): ").strip()
        while operation not in ["+", "-", "*", "/"]:
            print("Invalid Operation")
            operation = input("Enter operation type (*, -, /, +): ").strip()

        # Fixed: Moved these outside the validation while loop so they always execute
        if operation == "*":
            total = x * y
        elif operation == "/":
            if y == 0:
                print("Second integer cannot equal zero")
                continue
            total = x / y
        elif operation == "+":
            total = x + y
        elif operation == "-":
            total = x - y

        equation = f"{x} {operation} {y} = {total}"
        print("Result: ", equation)

        # Fixed: Changed "/n" to "\n"
        file = open('equations.txt', "a")
        file.write(equation + "\n")
        file.close()

    elif user_input == 2:
        try:
            file = open('equations.txt', "r")
            lines = file.readlines()  # Fixed: changed 'line' to 'lines' to match the loop
            file.close()

            print("\n--- Previous Calculations ---")
            if not lines:
                print("No previous calculations found.")
            else:
                for line in lines:
                    print(line.strip())
            print("-----------------------------")

        except FileNotFoundError:
            print("No previous calculations found. File not found.")

    elif user_input == 3:
        print("Goodbye!")
        break

    else:
        print("Invalid selection, You must select between the numbers 1, 2, and 3.")



        
        



    

