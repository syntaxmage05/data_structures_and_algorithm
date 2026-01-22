# Two Pointer Technique

## What is the Two Pointer Technique?

The **two pointer technique** is an algorithmic approach where two variables (pointers) are used to iterate over a data structure—most commonly an array or a string—to solve problems efficiently. Instead of using nested loops, two pointers help reduce time complexity, often from **O(n²)** to **O(n)**.

The pointers usually move toward each other or in the same direction based on specific conditions.

---

## Why Use Two Pointers?

* Improves performance by avoiding unnecessary comparisons
* Simple and intuitive once understood
* Frequently used in coding interviews
* Common in problems involving arrays, strings, or linked lists

---

## Types of Two Pointer Techniques

There are **three common types** of two pointer patterns:

---

### 1. Inward Strategy (Opposite Direction)

**Description:**

* One pointer starts at the beginning
* The other pointer starts at the end
* Both pointers move inward toward each other

**Common Use Cases:**

* Palindrome checking
* Finding a pair with a target sum in a sorted array
* Reversing arrays or strings

**How it Works:**

* Compare values at both pointers
* Move the left pointer right or the right pointer left based on conditions
* Stop when pointers meet or cross

---

### 2. Unidirectional Strategy (Same Direction)

**Description:**

* Both pointers start at the beginning
* Both move in the same direction
* One pointer may move faster than the other

**Common Use Cases:**

* Removing duplicates from sorted arrays
* Detecting cycles in linked lists
* Finding the middle of a linked list

**How it Works:**

* The fast pointer scans ahead
* The slow pointer updates when conditions are met
* Ensures efficient single-pass solutions

---

### 3. Staged Strategy (Sliding Window)

**Description:**

* Uses two pointers to represent a window
* Window grows and shrinks in stages
* Pointers move forward only

**Common Use Cases:**

* Longest or shortest subarray problems
* Substring problems with constraints
* Maximum or minimum window calculations

**How it Works:**

* Expand the window by moving the right pointer
* Shrink the window by moving the left pointer
* Maintain required conditions within the window

---

## Summary

| Type                    | Pointer Movement           | Common Problems             |
| ----------------------- | -------------------------- | --------------------------- |
| Inward Strategy         | Toward each other          | Pair sum, palindrome        |
| Unidirectional Strategy | Same direction             | Cycle detection, duplicates |
| Staged Strategy         | Window expands and shrinks | Subarray/substring problems |

---

## Conclusion

The two pointer technique is a powerful and efficient approach for solving many array and string problems. Understanding the different patterns helps in quickly identifying the right strategy for a problem and writing optimal solutions.
