def pair_sum_brute_force(arr, target):
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == target:
                return (i, j)
    return []

# Example usage:
if __name__ == "__main__":
    arr = [2, 7, 11, 15]
    target = 9
    result = pair_sum_brute_force(arr, target)
    print(f"Indices of elements that sum to {target}: {result}")