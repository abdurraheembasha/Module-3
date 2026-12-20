# Strings-Palindrome Check in Python (Without Built-in Functions)

## 🎯 AIM

To write a Python program to check whether the string `"google"` is a **palindrome** or not, without using built-in palindrome checking functions.

## 🧠 ALGORITHM

1. Assign the string `"google"` to a variable.
2. Reverse the string manually using slicing (`[::-1]`).
3. Compare the original string with the reversed string.
4. If both are equal, print `"Palindrome"`.
5. Otherwise, print `"Not Palindrome"`.
6. End the program.

## 💻 PROGRAM

```python
s = "google"
rev = s[::-1]

if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
```

## 📤 OUTPUT

```text
Not Palindrome
```

## ✅ RESULT

Thus, the Python program to check whether the string `"google"` is a **palindrome** or not using string slicing was executed successfully.
