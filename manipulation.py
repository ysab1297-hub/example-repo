str_manip = input(" please write a complete sentence ")
print(len(str_manip))
last_letter = str_manip[-1]
str_manip_1 = str_manip.replace(last_letter,"@")
print(str_manip_1)
last_three_char = str_manip[-3:]
print(last_three_char[::-1])
first_three_char = str_manip[:3]
last_two_char = str_manip[-2:]
print(first_three_char+last_two_char)
