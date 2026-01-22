def pair_sum_sorted(arr, target):
    left, right = 0, len(arr) - 1

    while left < right:
        sum = arr[left] + arr[right]
        if sum < target:
            left += 1
        elif sum > target:
            right -= 1
        else:
            return [left, right]
    return []

# Example usage:
nums = [2, 7, 11, 15]
target = 9
result = pair_sum_sorted(nums, target)
print(result)  # Output: (0, 1) since nums[0] + nums[1] == 9