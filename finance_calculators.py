import math

print("Investment - to calculate the amount of interest you'll earn on your investment.")
print("Bond - to calculate the amount you'll have to pay on a home loan. ")

investment_selection = input("either select investment or bond from the menu above to proceed: ").lower()


if investment_selection == "investment":

    P = float(input(" How much money do you plan to deposit? "))
    investment_interest = float(input(" What is your selected interest rate(%)? "))
    r = float( investment_interest / 100 )
    t = float(input(" Please enter the amount of years you plan on investing? "))
    interest = input(" Please select between the words compound or simple, to select your interest type: ").lower()

    if interest == "simple":
            A = P * ( 1 + r * t )
            print(f" The amount you will earn for this simple investment selection, during a {t} year period is ${A}. ")
    elif interest == "compound":
            A = P * math.pow((1+r),t)
            print(f" The amount you earn for this compound investment selection, during a {t} year period is ${A}. ")
    else:
            print(" invalid answer ")
        

elif investment_selection == "bond":
        P = float(input(" Please enter the present value of the house: "))
        bond_interest = float(input( " Please enter the annual interest rate(%)? "))
        i = (bond_interest/ 100) / 12
        n = float(input(" Please enter the number of months that the bond will be repaid. "))

        repayment = ((i * P) / (1 - ((1+i)**(-n))))
        print(f"The amount you will have to repay on a home loan each month is ${repayment}. ")
       
else:
       print(" invalid input. Please chooser either 'investment' or 'bond'. ")
       


        






                             
                               