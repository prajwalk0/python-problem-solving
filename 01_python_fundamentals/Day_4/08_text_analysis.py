# Problem 08 — Text Analysis and Preprocessing

text = "Python is amazing! Python is powerful. Machine Learning is amazing, and Deep Learning is powerful. I love Python!"

# 1. convert the entire text to lowercase

lowercase_text = text.lower()
print("Lowercase text:", lowercase_text)
# 2. Remove punctuation marks (!, ., ,).
punctuations = ["!", ".", ","]
punctuation_free_text = lowercase_text
for punctuation in punctuations:
    punctuation_free_text = punctuation_free_text.replace(punctuation,"")

print("punctuation free text is:", punctuation_free_text)
# 3. Split the cleaned text into individual words.
words = punctuation_free_text.split()
print("cleaned text is:", words)
# 4. Count the total number of words.
print("total no. of words:", len(words))
# 5. Create a dictionary containing the frequency of each word.
words_frequency = {}
for word in words:
    if word in words_frequency:
        words_frequency[word] += 1
    else:
        words_frequency[word] = 1
print("Dictionary containing frequency of each word:", words_frequency)
# 6. Find the number of unique words.
print("The no. of unique words:", len(words_frequency))
# 7. Find the most frequently occurring word and its frequency.
highest_frequency = 0
most_frequent_word = ""
for word, frequency in words_frequency.items():
    if frequency > highest_frequency:
        highest_frequency = frequency
        most_frequent_word = word
print(f"Most frequently occurig word is '{most_frequent_word}' with '{highest_frequency}' frequency")
# 8. Extract all words that appear at least twice into a list.
frequent_words = []
for word, frequency in words_frequency.items():
    if frequency >= 2:
        frequent_words.append(word)
print("Words occurring at least twice:", frequent_words)
# 9. Create a dictionary mapping each unique word to its character length.
word_lengths = {
    word : len(word)
    for word in words_frequency
}
print("Dictionary mapping words to its character length:", word_lengths)