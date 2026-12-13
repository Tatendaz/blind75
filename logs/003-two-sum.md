# 003. Two Sum

- **LeetCode:** [1](https://leetcode.com/problems/two-sum/)
- **Pattern:** Arrays & Hashing
- **Date solved:** 2026-12-14

## Problem

Given a list of numbers and a target, return the positions of the two numbers that add up to the target.

## My approach

Asked "Should I use a dict?" before answering, then: keep a dict with each number as the key and its position as the value. Loop through the list, and for each number look up target minus the current number. If it's in the dict, that stored position and the current position are the answer.

Order inside the loop: check first, then add the current number. The first value just gets added. (Worked through on [3, 2, 4] with target 6.)

## Complexity

- **Time:** said n → O(n), one pass with constant-time lookups.
- **Space:** said n − 1 → O(n) for the dict.
- **Brute force for comparison:** checking every pair is O(n²) time and O(1) space.

## Hints needed

- The prompt about what to store as the key and the value.
- Why the order matters: adding before checking would match 3 with itself on [3, 2, 4], target 6.

## Feedback

Correct approach and complexity. In Big O terms, n and n − 1 are both O(n). The one-pass hash map trades O(n) extra space for dropping from O(n²) to O(n) time. Worth stating the check-then-add order, and why, without a prompt next time.

## Code (optional)

Not written: solved in words.
