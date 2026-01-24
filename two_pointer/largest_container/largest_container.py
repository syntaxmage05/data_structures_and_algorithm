"""
You are given an array of numbers, each representing the height of a vertical line on a graph, 
A container can be ~rmed with any pair of these lines, along with the x-axis o'f the graph, 
Return the amount of water which the largest container can hold. 
"""
# the brute force way
def largest_container_brute_force(heights):
    n = len(heights)
    max_water = 0
    # Find the maximum amount of water stored between all pairs of
    # lines.
    for i in range(n):
        for j in range(i + 1, n):
            water = min(heights[i], heights[j]) * (j -i)
            max_water = max(max_water, water)
    return max_water

# Example usage
heights = [2, 7, 8, 3, 7, 6]
print(largest_container_brute_force(heights))

# Time complexity: O(n^2)