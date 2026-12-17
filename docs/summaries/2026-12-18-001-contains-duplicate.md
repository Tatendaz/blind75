# Log problem 1: Contains Duplicate

**Branch:** log/001-contains-duplicate
**Date:** 2026-12-18

## Prompts
1. "I would use a set since it on stores a unique number. Loop though the list and add it each number to the set if it's not in the set if it is already in the set return true otherwise if we reach the end of the list loop return false"
2. "O(n) time and space. O(n)^2 time becuase we would loop the list for each item in the list looking for a duplicate"

## Steps taken
- Wrote the Contains Duplicate log from the practice chat (solved around 12:56 AM Moscow on Dec 18, answered in words).
- Marked row 1 solved and set the count to 2 / 75.
- Ran the tests and `scripts/check_progress.py`.

## Decisions
- Logged the nested-loop answer as the brute-force comparison, and noted sort-then-compare as the stronger O(1)-extra-space answer in the feedback.
