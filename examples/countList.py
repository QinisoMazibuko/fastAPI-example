from collections import Counter


transactions = ["apple", "banana", "apple", "orange", "banana", "banana"]

counts = Counter(transactions)
print(counts)

print(counts.most_common(2)) # fetch 2 most common items

print(counts["apple"]) # fetch count of apple

print(counts.items()) # fetch all items

print(counts.keys()) # fetch all keys

print(counts.values()) # fetch all values

print(counts.total()) # fetch total count

sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True) # sort items by count in descending order
print(sorted_counts)
