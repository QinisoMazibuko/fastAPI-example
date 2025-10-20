
def flattenList(nestedList: list[list[int]]) -> list[int]:
    flat = []
    for item in nestedList:
        if isinstance(item, list):
            flat.extend(flattenList(item)) #recursive call to flatten nested lists
        else:
            flat.append(item) #append non-list items
    return flat
        
# example
print(flattenList([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
