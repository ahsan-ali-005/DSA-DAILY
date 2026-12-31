# [17. Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)

**Difficulty**: 🟡 Medium  
**Tags**: Hash Table, String, Backtracking

---

## Problem Description

Given a string `digits` containing digits from `2` to `9`, return all possible letter combinations that the number could represent, in **any order**.

Each digit maps to letters as on a phone keypad (`1` has no letters):

| Digit | Letters | Digit | Letters |
|-------|---------|-------|---------|
| 2 | abc | 6 | mno |
| 3 | def | 7 | pqrs |
| 4 | ghi | 8 | tuv |
| 5 | jkl | 9 | wxyz |

Example 1:

**Input:** digits = "23"  
**Output:** ["ad","ae","af","bd","be","bf","cd","ce","cf"]

Example 2:

**Input:** digits = "2"  
**Output:** ["a","b","c"]

**Constraints:**

- `1 <= digits.length <= 4`
- `digits[i]` is a digit in the range `['2', '9']`.

---

## Solution

- **Language**: Python3