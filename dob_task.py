

names = []
birthdates = []

file = open("DOB.txt", "r")

for line in file:
        parts = line.strip().split()
        if parts: 
            dob = " ".join(parts[-3:])
            name = " ".join(parts[:-3])

            names.append(name)
            birthdates.append(dob)
file.close()

print("Name")
for name in names:
      print(name)

      print()


      print("Birthdate")
      for dob in birthdates:
            print(dob)
