# Day 1 — 19 December 2026

Softwire-style drill: 3 problems, easiest first, timed. No solutions in this file — solutions go in `solutions/`.

## Problem 1 — warm-up (10 min): loops + modulo

Write a function that takes a list of integers and returns how many of them are divisible by 3 but not by 5.

- Example: `[3, 5, 15, 9, 10, 6]` → `3` (3, 9, 6)
- Watch out: negative numbers and zero.

## Problem 2 — strings (15 min)

Write a function that takes a sentence and returns the longest word in it. If two words tie for longest, return the first one. Punctuation attached to a word counts as part of the word.

- Example: `"the quick brown fox jumps"` → `"quick"`
- Watch out: empty string, extra spaces.

## Problem 3 — arrays (20 min)

Write a function that takes a list of integers and returns a new list with duplicates removed, keeping the original order.

- Example: `[4, 2, 4, 7, 2, 9]` → `[4, 2, 7, 9]`
- Stretch: do it without a set/dictionary. What does that cost on a list of 10,000 numbers?
