def find_duplicates(nums:list[int]) -> list[int]:
    seen = set()
    duplicates = set()
    for n in nums:
        if n in seen:
            duplicates.add(n)
        else:
            seen.add(n)
    return list(duplicates)


# example
print(find_duplicates([1, 2, 3, 2, 1]))

    