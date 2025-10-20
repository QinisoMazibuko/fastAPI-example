def missingNumber(nums: list[int]) -> int:
    n = len(nums) + 1
    expected_sum = n * (n - 1) // 2
    return expected_sum - sum(nums)

# example
print(missingNumber([3, 0, 1]))
print(missingNumber([0, 1]))
print(missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]))
