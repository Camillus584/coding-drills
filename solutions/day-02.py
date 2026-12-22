# Day 2 solutions — solved 22 December 2026
# Written by Camillus Lawrence Tamizhmani


# Problem 1 — sum of numbers greater than 10
def sum_over_ten(numbers):
    total = 0
    for n in numbers:
        if n > 10:
            total += n
    return total


# Problem 2 — count vowels
def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count


# Problem 3 — find the largest number
def find_largest(numbers):
    largest = numbers[0]
    for n in numbers:
        if n > largest:
            largest = n
    return largest
