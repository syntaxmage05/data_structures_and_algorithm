def triplet_sum_sorted(arr):
    triplets = []
    n = len(arr)
    arr.sort()

    for i in range(n):
        # optimize: triplets consisting of only zeros
        if arr[i] > 0:
            break

        # skip duplicates
        if i > 0 and arr[i] == arr[i - 1]:
            continue

        # Find all pairs that sum to a target
        pairs = pair_sum_sorted(arr, -arr[i], i + 1)
        for pair in pairs:
            triplets.append([arr[i] + pair])
    return triplets

def pair_sum_sorted(nums, start, target):
    pairs = []
    left, right = start, len(nums) - 1
    while left < right:
        sum = nums[left] + nums[right]
        if sum == target:
            pairs.append([nums[left], nums[right]])
            left += 1
            # To avoid duplicate '[b, c]' pairs 
            while left < right and nums[left] == nums[left - 1]:
                left += 1
        elif sum < target:
            left += 1
        else:
            right -= 1
    return pairs

# Example Usage
nums = [ -1, 2, -2, 1, -1, 2 ]
print(triplet_sum_sorted(nums))
