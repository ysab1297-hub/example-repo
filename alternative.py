sentence = " Hello World"

final_string = ""

for i in range(len(sentence)):

    if i % 2 == 1:
        final_string += sentence[i].upper()

    else:
        final_string += sentence[i].lower()

print(final_string)


word = " I am learning to code "
words = word.split()
new_sentence = []

print(words)

for i in range(len(words)):

    if i % 2 == 0:
        new_sentence.append(words[i].lower())
    else:
        new_sentence.append(words[i].upper())

word_sentence = " ".join(new_sentence)

print(word_sentence)




