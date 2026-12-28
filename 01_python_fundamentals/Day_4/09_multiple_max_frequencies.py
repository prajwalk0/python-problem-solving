# Problem 09 — Multiple Maximum Frequencies

words = [
    "python", "java", "python", "sql",
    "java", "python", "sql", "java",
    "sql", "rust", "go", "go"
]

# 1. Create a frequency dictionary.
word_frequencies = {}
for word in words:
    if word in word_frequencies:
        word_frequencies[word] += 1
    else:
        word_frequencies[word] = 1
print("Frequency Dictionary is:", word_frequencies)
# 2. Find the highest frequency.
highest_frequency = 0
for frequency in word_frequencies.values():
    if frequency > highest_frequency:
        highest_frequency = frequency
print("The highest frequency is:", highest_frequency)
# 3. Store all words having the highest frequency in a list.
most_frequent_words = []
least_frequent_word =[]
for word, frequency in word_frequencies.items():
    if frequency == highest_frequency:
        most_frequent_words.append(word)
    if frequency == 1:
        least_frequent_word.append(word)
print("All words having the highest frequency are:", most_frequent_words)
# 4. Store all words occurring exactly once in another list.
print("All words occuring exactly once:", least_frequent_word)

# Understanding 'is'
# is ---> 	Checks whether two variables refer to the same object
# == ---> 	Checks whether two values are equal 
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)  # True
print(a is b)  # False

c = a
print(a==c) # True
print(a is c) # True