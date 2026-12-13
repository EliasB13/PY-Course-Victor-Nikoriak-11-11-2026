# AI log: none

sentence = 'Knowledge becomes valuable when we share our knowledge with others'
words = sentence.lower().split()

unique_words = {word: words.count(word) for word in words}

print(unique_words)