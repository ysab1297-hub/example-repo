import math
x = int(input(" Please import side X for the triangle: "))
y = int(input(" Please import side Y for the triangle: "))
z = int(input(" Please import sode Z for the triangle: "))
s = ((x+y+z)/2)

area = math.sqrt((s * (s-x) * (s-y) * (s-z)))
print(f"Your triangle's area is: {area} ")
