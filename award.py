S = int(input(" Please input your triathalon swimming time in minutes: "))
C = int(input(" Please input your triathalon cycling time in minutes: "))
R = int(input(" Please input your triathalon running time in minutes: "))
Total_time = (S+C+R)
print(f" Great job! Your time is {Total_time} minutes. ")
if Total_time <= 100:
    print(" Congratulations! You have earned the Provincial colours award! ")
elif Total_time >= 101 and Total_time <= 105:
    print(" Congratulations! You have earned the Provincial half colours award! ")
elif Total_time >= 106 and Total_time <= 110:
    print(" Congratulations! You have earned the Provincial scroll award! ")
else:
    print(" You have not qualified for an award. ")
