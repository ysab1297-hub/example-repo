pattern = 5
rows = ( pattern * 2) - 1

for i in range(1,  rows + 1):
    if i <= pattern:
        print("*" * i)
    else:
        print("*" * (rows - i + 1))


 


    
    







