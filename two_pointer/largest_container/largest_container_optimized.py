"""
    1. if the left line is smaller, move the left pointer inward
    2. if the right is smaller, move the right pointer inward
    3. if both lines have the same height, move both pointers inward
"""

def largest_container(heights):
    max_water = 0
    left, right = 0, len(heights) - 1
    while (left < right):
        # calculate the water contained between the current pair of
        # lines
        water = min(heights[left],heights[right]) * (right - left)
        max_water = max(max_water, water)
        # move the pointer inward, always moving the pointer at the
        # shorter line. If both lines have the same height, move both
        # pointers inward
        if(heights[left] < heights[right]):
            left += 1
        elif (heights[left] > heights[right]):
            right -= 1
        else:
            left += 1
            right -= 1
    return max_water

# Example usage:
heights = [2, 7, 8, 3, 7, 6]
print(largest_container(heights))

# Time complexity: O(n)
# Space complexity: O(1)