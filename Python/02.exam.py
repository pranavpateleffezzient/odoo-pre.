# Question 2: Write a function count_unique_words(text) that takes a paragraph as input
# and returns a dictionary with:
# Total words
# Total unique words
# Frequency of each word (ignore case, strip punctuation)

def count_unique_words(text):
    array = text.split(" ")
    unique_word = set(array)
    dict = {}

    for i in unique_word:
        dict[i] = array.count(i)

    return {
        "total_words" : len(array),
        "unique_word": len(unique_word),
        "frequency": dict
    }

print(count_unique_words(input("enter text :- ")))