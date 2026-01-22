def triplet_sum_brute_force(arr):
    n = len(arr)
    triplets = set()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if arr[i] + arr[j] + arr[k] == 0:
                    triplet = tuple(sorted((arr[i], arr[j], arr[k])))
                    triplets.add(triplet)
    return [list(triplet) for triplet in triplets]

                    
# Example usage:
nums = [-1, 0, 1, 2, -1, -4]
result = triplet_sum_brute_force(nums)
print(result)  # Output: [[-1, -1, 2], [-1, 0, 1]]