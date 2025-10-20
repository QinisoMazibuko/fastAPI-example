def longest_substring(s: str) -> int:
    last_seen = {}
    start = 0
    max_length = 0
    for i, c in enumerate(s):
        if c in last_seen and last_seen[c] >= start:
            start = last_seen[c] + 1
        last_seen[c] = i
        max_length = max(max_length, i - start + 1)
    return max_length

# example
print(longest_substring("abcabcbb")) # 3 (abc)
print(longest_substring("bbbbb")) # 1 (b)
print(longest_substring("pwwkew")) # 3 (wke)
