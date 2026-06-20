# Program: Sentence Analyzer
# Concepts Used: String, List, Loop, Conditions

sentence = input("Enter a sentence: ")

words = sentence.split()

word_count = len(words)

largest_word = words[0]
smallest_word = words[0]

total_length = 0

for word in words:
    total_length += len(word)

    if len(word) > len(largest_word):
        largest_word = word

    if len(word) < len(smallest_word):
        smallest_word = word

average_length = total_length / word_count

print("Total Words =", word_count)
print("Largest Word =", largest_word)
print("Smallest Word =", smallest_word)
print("Average Word Length =", round(average_length, 2))