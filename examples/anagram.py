def find_anagrams(s: str, p: str) -> bool:
    if len(p) > len(s):
        return False
    counts = {}
    for char in p:
        counts[char] = counts.get(char, 0) + 1
    for ch in s:
        if ch not in counts:
            return False
        counts[ch] -= 1
        if counts[ch] == 0:
            del counts[ch]
    return len(counts) == 0

# example
print(find_anagrams("anagram", "nagaram"))
print(find_anagrams("rat", "car"))

    