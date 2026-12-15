
sentence = input (" enter a sentence: ")
characters = len(sentence.replace(" ", ""))
words = len(sentence.split())
vowels = sum(1 for char in sentence if char.lower() in 'aeiou')
print(" characters:", characters)
print(" words:", words)
print(" vowels:", vowels)