# A palindrome is a sequence of characters that reads the same forward and backward
"""
Docstring for two_pointer.is_palindrome_valid.is_palindrome_valid_brute_force
Given a string. determine if it's a palindrome after removing all non-alphanumeric 
characters. A character is alphanumeric if it's either a letter or a number. 
"""
# constraints: The string may include a combination of lowercase english letters
# numbers, spaces and  punctuations

def is_palindrome_valid(s: str) -> bool:
    left, right = 0, len(s) - 1

    while left < right:
        # Skip non-alphanumeric characters from the left
        while left < right and not s[left].isalnum():
            left += 1

        # Skip non-alphanumeric characters from the right
        while left < right and not s[right].isalnum():
            right -= 1

        # Compare characters (case-insensitive)
        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


# Example usage
print(is_palindrome_valid(123))                        # False

# Time complexity: O(n) - we perform approximately n iterations using the two-pointer technique
# Space complexity: O(1) - we only allocate a constant number of variables