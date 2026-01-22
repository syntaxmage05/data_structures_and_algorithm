def pair_sum_brute_force(arr, target):
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == target:
                return (i, j)
    return []

# Example usage:
nums = [2, 7, 11, 15]
target = 9
result = pair_sum_brute_force(nums, target)
print(result)  # Output: (0, 1) since nums[0] + nums[1] == 9