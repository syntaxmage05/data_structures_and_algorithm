def triplet_sum_sorted(arr):
    triplets = []
    n = len(arr)
    arr.sort()

    for i in range(n):
        # Optimization: once arr[i] > 0, no triplet can sum to 0
        if arr[i] > 0:
            break

        # Skip duplicate values for a
        if i > 0 and arr[i] == arr[i - 1]:
            continue

        # Find pairs b, c such that b + c = -arr[i]
        pairs = pair_sum_sorted(arr, i + 1, -arr[i])

        for pair in pairs:
            triplets.append([arr[i], pair[0], pair[1]])

    return triplets


def pair_sum_sorted(nums, start, target):
    pairs = []
    left, right = start, len(nums) - 1

    while left < right:
        current_sum = nums[left] + nums[right]

        if current_sum == target:
            pairs.append([nums[left], nums[right]])
            left += 1

            # Skip duplicates for b
            while left < right and nums[left] == nums[left - 1]:
                left += 1

        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return pairs


# Example Usage
nums = [-1, 2, -2, 1, -1, 2]
print(triplet_sum_sorted(nums))
