n = int(input("Please enter the amount of students registering for the exam: "))

student_Id = []

for i in range(n):
    new_ID = input(" Enter student ID: ").strip()
    formatted_ID = new_ID + "............."

    student_Id.append(formatted_ID)

file = open("reg_form.txt", "w")

file_data = ("\n").join(student_Id)

file.write(file_data)
file.close()

print(" You are done! ")



