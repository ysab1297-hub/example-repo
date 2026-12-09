user_name = input(" Please input your name: ")
user_eyes = input( "Please input colour eyes: ")
user_age = int(input(" Please input your age: "))
user_haircolour = input(" Please input hair colour: ")

class Adult():
    def __init__ (self, name, age, eye_color, hair_color):
        self.name = user_name
        self.age = user_age
        self.eye_color = user_eyes
        self.hair_color = user_haircolour

    def can_drive(self):
        print(f"{self.name} is old enough to drive")

class Child(Adult):
    def can_drive(self):
        print(f"{self.name} is not old enough to drive")


if user_age < 18:
    person = Child(user_name, user_age, user_eyes, user_haircolour)
else:
     person = Adult(user_name, user_age, user_eyes, user_haircolour)


person.can_drive()






    



    

