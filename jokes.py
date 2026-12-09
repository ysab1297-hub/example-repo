
import random

jokes = [("What do you call a bear with no teeth?", "A gummy bear." ), ("Why did the computer go to the dentist?", "It had a byte that hurt!"),("Why did the golfer bring an extra pair of pants?", " In case he got a hole in one! "), ( " A termite walks into a bar and asks the room ", "Is the bar tender here?")]

setup, answer = random.choice(jokes)


print(" A random joke for you:")


print(setup)
print(answer)