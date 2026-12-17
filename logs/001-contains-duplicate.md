# 001. Contains Duplicate

- **LeetCode:** [217](https://leetcode.com/problems/contains-duplicate/)
- **Pattern:** Arrays & Hashing
- **Date solved:** 2026-12-18

## Problem

Given a list of numbers, return true if any value appears at least twice, and false if every value is distinct.

## My approach

"I would use a set since it only stores unique numbers." Loop through the list. If the number is already in the set, return true; otherwise add it to the set. If the loop reaches the end of the list, return false.

## Complexity

- **Time:** O(n), one pass with constant-time set lookups.
- **Space:** O(n) for the set.
- **Brute force for comparison:** given as the O(1)-space option: for each item, loop the list again looking for a duplicate, which is O(n²) time.

## Hints needed

None.

## Feedback

Correct approach and complexity, with an early return as soon as a duplicate shows up. For the O(1)-extra-space follow-up, the stronger answer is to sort first and compare each number with its neighbour: O(n log n) time, O(1) extra space if sorting in place is allowed. Worth naming that trade-off (it changes the input) in an interview.

## Code (optional)

Not written: solved in words.
