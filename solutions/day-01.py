# Day 1 solutions — 19 December 2026
# Written by Camillus Lawrence Tamizhmani


# Problem 1 — loops + modulo
def count_numbers(numbers):
    count = 0
    for n in numbers:
        if n % 3 == 0 and n % 5 != 0:
            count = count + 1
    return count


# Problem 2 — strings
def longest_word(sentence):
    longest = ""
    for word in sentence.split():
        if len(word) > len(longest):
            longest = word
    return longest


# Problem 3 — arrays
def remove_duplicates(numbers):
    result = []
    for n in numbers:
        if n not in result:
            result.append(n)
    return result
