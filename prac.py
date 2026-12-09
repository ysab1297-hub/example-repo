file = open("example.txt", "r")
content = file.readlines()
for line in content:
    temp = line.strip()
    temp = temp.split(" , ")

    print(temp[0])
