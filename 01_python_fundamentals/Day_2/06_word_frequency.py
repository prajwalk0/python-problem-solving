# Problem 06 — Word Frequency Counter

words = [
    "python", "machine", "learning", "python",
    "data", "learning", "python", "AI",
    "data", "machine", "python", "AI",
    "deep", "learning"
]

# 1. Count the total number of words.
print("total no. of words",len(words))
# 2. Create a dictionary containing the frequency of each word.
frequency_word = {}
for word in words:
    if word in frequency_word:
        frequency_word[word] += 1
    else:
        frequency_word[word] = 1

print("Dictionary containing with its word frequency:", frequency_word)
# 3. Find the number of unique words.
print("The no. of unique words:", len(frequency_word))
# 4. Find the most frequently occurring word and its frequency.
highest_freq = 0
most_frequent_word = ""
for word,frequency in frequency_word.items():
    if frequency >highest_freq:
        highest_freq = frequency
        most_frequent_word = word
print("Most frequent words:", most_frequent_word)
print("Highest frequecy:", highest_freq)
# 5. Extract all words that appear more than twice into a list.
words_gt_two_times = []
for word, frequency in frequency_word.items():
    if frequency > 2 :
        words_gt_two_times.append(word)
print("All the words appearing more than twice are:", words_gt_two_times) 


## things to understand in dictionary
dict = {
    "python": 1,
    "machine": 1,
    "learning": 1
}
highest_f = 1
most_f_word = ""
for word, value in dict.items():
    if value>=1:
        most_f_word = word
        highest_f = value
print("most appearing word with frequency:", most_f_word, value)
