# Regex in Python: Filter Words Without the Letter 'e'

## 🎯 AIM

To write a Python program that filters out and returns all elements from a list **that do not contain the letter `'e'`**, using **regular expressions (regex)**.

## 🧠 ALGORITHM

1. Import the `re` module.
2. Initialize an empty list `l1` to store results.
3. Define a list of words: `items = ['goal', 'new', 'user', 'sit', 'eat', 'dinner']`.
4. Iterate through each word in the list.
5. Use `re.search(r"e", i)` to check whether the word contains `'e'`.
6. If the word does not contain `'e'`, append it to `l1`.
7. Print the final filtered list.

## 💻 PROGRAM

```python
import re

l1 = []
items = ['goal', 'new', 'user', 'sit', 'eat', 'dinner']

for i in items:
    if not re.search(r"e", i):
        l1.append(i)

print(l1)
```

## 📤 OUTPUT

```text
['goal', 'sit']
```

## ✅ RESULT

Thus, the Python program to filter and display list elements that do not contain the letter `'e'` using **regular expressions** was executed successfully.
