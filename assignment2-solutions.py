# ============================================================
#  ASSIGNMENT 2 — SOLUTIONS
# ============================================================

# ── MCQ ANSWER KEY ──────────────────────────────────────────
# Q1.  d (5)        — 2 += 3  → 5
# Q2.  b (True)     — False or True → True
# Q3.  b (False)    — not True → False
# Q4.  a (0)        — 1 & 2  → 0  (bitwise AND: 01 & 10 = 00)
# Q5.  d (3)        — 1 | 2  → 3  (bitwise OR:  01 | 10 = 11)
# Q6.  b (True)     — 'a' in 'apple' → True
# Q7.  b            — else block executes when condition is False
# Q8.  a            — while loops while condition is True
# Q9.  c (0 to 4)   — range(5) → 0,1,2,3,4
# Q10. b            — range(10,1,-1) → 10,9,…,2
# Q11. b            — condition always True + no exit update
# Q12. d            — break exits the loop
# Q13. d            — pass is a placeholder in an empty block
# Q14. d (*)        — 'ab' * 3 → 'ababab'
# Q15. b            — find() checks for a substring (also 'in' operator)
# Q16. d            — isdigit() checks for 0-9 only
# Q17. d ([])       — empty list literal
# Q18. d ([78,87,66]) — slice [:3] → indices 0,1,2
# Q19. b            — x[1] = 8  (0-based index)
# Q20. c            — x.pop(0) removes and returns item at index 0
# Q21. c            — max(x) built-in
# Q22. c            — b[-1][-1] → b[2][-1] → [80,90][-1] → 90
# Q23. d            — dict1.get('id') → 200
# Q24. c            — dict1.update({'Dept':'Finance'})
# Q25. d            — old value is replaced by the new value
# Q26. d (0)        — get('b', 0) returns default 0 when key absent
# Q27. c            — items() returns key-value pairs as tuples in dict_items
# Q28. a            — iterating over a dict yields keys
# Q29. d            — sets are unordered and hold no duplicates
# Q30. b            — A - B → elements in A but not in B
# Q31. a            — frozensets are IMMUTABLE (so "Mutable" is FALSE)
# Q32. d (String)   — only hashable types; str is hashable, list/dict/set are not


# ── Q33 ─────────────────────────────────────────────────────
# Find all indexes of 'p' in the string.

s1 = 'practice is important to perfectly learn python'
indexes = [i for i, ch in enumerate(s1) if ch == 'p']
print("Q33:", indexes)   # [0, 14, 25, 41]


# ── Q34 ─────────────────────────────────────────────────────
# Count strings with length > 2 that are palindromes.

def count_palindromes(lst):
    count = 0
    for word in lst:
        if len(word) > 2 and word == word[::-1]:
            count += 1
    return count

words = ["aba", "hi", "racecar", "noon", "ab", "level", "no"]
print("Q34:", count_palindromes(words))   # 4 (aba, racecar, noon, level)


# ── Q35 ─────────────────────────────────────────────────────
# Unique words with length >= 4 that start with 'w' or 'W'.

s1 = ("How much wood would a woodchuck chuck if a Woodcutter could "
      "chuck wood to build a wooden house to woo his wife")

seen = set()
result = []
for word in s1.split():
    if len(word) >= 4 and word[0] in ('w', 'W') and word not in seen:
        seen.add(word)
        result.append(word)

print("Q35:", result)
# ['wood', 'would', 'woodchuck', 'Woodcutter', 'wooden', 'wife']


# ── Q36 ─────────────────────────────────────────────────────
# Character frequency dictionary.

def char_frequency(s):
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    return freq

s1 = input("Q36 — Enter a string: ")
print(char_frequency(s1))
# e.g. "google.com" → {'g':2,'o':3,'l':1,'e':1,'.':1,'c':1,'m':1}


# ── Q37 ─────────────────────────────────────────────────────
# Find the costliest product.

products = {'soap': 50, 'oil': 200, 'laptop': 60000, 'phone': 25000, 'mouse': 500}
costliest = max(products, key=products.get)
print(f"Q37: Costliest product is {costliest}.")


# ── Q38 ─────────────────────────────────────────────────────
# Remove specified keys from dictionary.

d = {'name': 'Kelly', 'age': 25, 'salary': 8000, 'city': 'New york'}
keys_to_remove = ['name', 'salary']

for key in keys_to_remove:
    d.pop(key, None)

print("Q38:", d)   # {'age': 25, 'city': 'New york'}


# ── Q39 ─────────────────────────────────────────────────────
# Countdown from user input to 0.

n = int(input("\nQ39 — Enter a number to count down from: "))
while n >= 0:
    if n == 0:
        print("Blast!")
    else:
        print(n)
    n -= 1


# ── Q40 ─────────────────────────────────────────────────────
# Grade checker with loop.

print("\nWelcome to the grade checker program!")
while True:
    marks = float(input("Enter your marks (0-100): "))
    if marks >= 90:
        grade = "A+"
    elif marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 50:
        grade = "D"
    else:
        grade = "Fail"
    print(f"Your grade is {grade}")

    again = input("Do you want to check the grade for another marks?: ").strip().lower()
    if again != "yes":
        print("Thank you")
        break


# ── Q41 ─────────────────────────────────────────────────────
# FizzBuzz for a given number.

a = int(input("\nQ41 — Enter a number: "))
if a % 3 == 0 and a % 5 == 0:
    print("FizzBuzz")
elif a % 3 == 0:
    print("Fizz")
elif a % 5 == 0:
    print("Buzz")
else:
    print(a)


# ── Q42 ─────────────────────────────────────────────────────
# Password authentication — 3 attempts.

stored_password = "secure123"
attempts = 0

while attempts < 3:
    pwd = input("\nQ42 — Enter password: ")
    attempts += 1
    if pwd == stored_password:
        print("Access granted")
        break
    else:
        remaining = 3 - attempts
        if remaining > 0:
            print(f"Wrong password. {remaining} attempt(s) left.")
else:
    print("Access denied")


# ── Q43 ─────────────────────────────────────────────────────
# Simple Coin Toss Game.

import random

print("\nWelcome to the Simple Coin Toss Game!")
while True:
    # Validate input
    while True:
        guess = input("Guess 'heads' or 'tails': ").strip().lower()
        if guess in ("heads", "tails"):
            break
        print("Invalid input! Please enter 'heads' or 'tails'.")

    result = random.choice(["heads", "tails"])
    print(f"Coin shows: {result}")

    if guess == result:
        print("You guessed it right!")
    else:
        print("Wrong guess!")

    play_again = input("Do you want to play again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break
