sentence = "The!quick!brown!fox!jumps!over!the!lazy!dog."
newreplace = sentence.replace("!", " ")
print(newreplace)
newuppersentence = newreplace.upper()
print(newuppersentence)
position = newuppersentence[ : :-1]
print(position)