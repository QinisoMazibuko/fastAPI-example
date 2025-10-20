def isPalendrome(s: str) -> bool:
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]
    
# example
print(isPalendrome("A man, a plan, a canal: Panama"))
print(isPalendrome("race a car"))
print(isPalendrome(" "))
