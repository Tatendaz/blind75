# Blind 75

My Blind 75 practice for coding interviews (forward deployed engineer and SRE/infra roles), worked one problem a day, grouped by pattern.

Each solved problem gets its own pull request that adds a log in [`logs/`](logs/) and fills in its row below. The log records my approach in my own words, the time and space complexity, any hints I needed, and feedback. Code is optional: most problems are talked through first.

<!-- progress:start -->
**Solved: 2 / 75**
<!-- progress:end -->

## How a problem gets logged

1. Talk through the approach, then the complexity (then code, if any).
2. Copy [`logs/TEMPLATE.md`](logs/TEMPLATE.md) to `logs/NNN-problem-slug.md`, where `NNN` is the problem's number in this list (for example `logs/003-two-sum.md`).
3. Fill in the date solved and link the log in the problem's row, and bump the solved count above.
4. Add the two docs entries the PR gate needs, named after the branch: for branch `log/003-two-sum`, add `docs/features/YYYY-MM-DD-003-two-sum.md` and `docs/summaries/YYYY-MM-DD-003-two-sum.md` (the `log/` prefix is dropped).
5. Open a PR. CI runs `python scripts/check_progress.py`, the tests and the docs gate, then the PR is merged.

## Progress

### Arrays & Hashing

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 1 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | 217 | 2026-12-18 | [log](logs/001-contains-duplicate.md) |
| 2 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | 242 | | |
| 3 | [Two Sum](https://leetcode.com/problems/two-sum/) | 1 | 2026-12-14 | [log](logs/003-two-sum.md) |
| 4 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | 49 | | |
| 5 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | 347 | | |
| 6 | [Encode and Decode Strings](https://leetcode.com/problems/encode-and-decode-strings/) | 271 | | |
| 7 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | 238 | | |
| 8 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | 128 | | |

### Two Pointers

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 9 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | 125 | | |
| 10 | [3Sum](https://leetcode.com/problems/3sum/) | 15 | | |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | 11 | | |

### Sliding Window

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 12 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | 121 | | |
| 13 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | 3 | | |
| 14 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | 424 | | |
| 15 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | 76 | | |

### Stack

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 16 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | 20 | | |

### Binary Search

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 17 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | 153 | | |
| 18 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | 33 | | |

### Linked List

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 19 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | 206 | | |
| 20 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | 21 | | |
| 21 | [Reorder List](https://leetcode.com/problems/reorder-list/) | 143 | | |
| 22 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | 19 | | |
| 23 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | 141 | | |
| 24 | [Merge K Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | 23 | | |

### Trees

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 25 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | 226 | | |
| 26 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | 104 | | |
| 27 | [Same Tree](https://leetcode.com/problems/same-tree/) | 100 | | |
| 28 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | 572 | | |
| 29 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | 235 | | |
| 30 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | 102 | | |
| 31 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | 98 | | |
| 32 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | 230 | | |
| 33 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | 105 | | |
| 34 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | 124 | | |
| 35 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | 297 | | |

### Tries

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 36 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | 208 | | |
| 37 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | 211 | | |
| 38 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | 212 | | |

### Heap / Priority Queue

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 39 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | 295 | | |

### Backtracking

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 40 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | 39 | | |
| 41 | [Word Search](https://leetcode.com/problems/word-search/) | 79 | | |

### Graphs

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 42 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | 200 | | |
| 43 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | 133 | | |
| 44 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | 417 | | |
| 45 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | 207 | | |
| 46 | [Graph Valid Tree](https://leetcode.com/problems/graph-valid-tree/) | 261 | | |
| 47 | [Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) | 323 | | |

### Advanced Graphs

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 48 | [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) | 269 | | |

### 1-D Dynamic Programming

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 49 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | 70 | | |
| 50 | [House Robber](https://leetcode.com/problems/house-robber/) | 198 | | |
| 51 | [House Robber II](https://leetcode.com/problems/house-robber-ii/) | 213 | | |
| 52 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | 5 | | |
| 53 | [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | 647 | | |
| 54 | [Decode Ways](https://leetcode.com/problems/decode-ways/) | 91 | | |
| 55 | [Coin Change](https://leetcode.com/problems/coin-change/) | 322 | | |
| 56 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | 152 | | |
| 57 | [Word Break](https://leetcode.com/problems/word-break/) | 139 | | |
| 58 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | 300 | | |

### 2-D Dynamic Programming

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 59 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | 62 | | |
| 60 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | 1143 | | |

### Greedy

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 61 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | 53 | | |
| 62 | [Jump Game](https://leetcode.com/problems/jump-game/) | 55 | | |

### Intervals

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 63 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | 57 | | |
| 64 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | 56 | | |
| 65 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | 435 | | |
| 66 | [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) | 252 | | |
| 67 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | 253 | | |

### Math & Geometry

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 68 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | 48 | | |
| 69 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | 54 | | |
| 70 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | 73 | | |

### Bit Manipulation

| # | Problem | LeetCode | Solved | Log |
|---|---|---|---|---|
| 71 | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | 191 | | |
| 72 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | 338 | | |
| 73 | [Reverse Bits](https://leetcode.com/problems/reverse-bits/) | 190 | | |
| 74 | [Missing Number](https://leetcode.com/problems/missing-number/) | 268 | | |
| 75 | [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) | 371 | | |
