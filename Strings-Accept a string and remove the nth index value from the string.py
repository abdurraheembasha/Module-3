def remove(s):
    n = int(input("Enter index to remove: "))
    a = ""
    for i in range(len(s)):
        if i != n:
            a = a + s[i]
    return a

text = input("Enter a string: ")
print(remove(text))
