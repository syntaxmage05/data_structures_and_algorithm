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