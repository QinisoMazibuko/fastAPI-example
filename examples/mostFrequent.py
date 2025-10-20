from collections import Counter

# return most frequent word and its count

def most_frequent_word(words: list[str]) -> tuple[str, int]:
    words = words.lower().split()
    counts = Counter(words)
    word, count = counts.most_common(1)[0]
    return word, count

# example
print(most_frequent_word("The quick brown fox jumps over the lazy dog")) # ('the', 2)
