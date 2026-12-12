# Strings-Palindrome Check in Python (Without Built-in Functions)

## 🎯 Aim
To write a Python program to check whether the string `"google"` is a **palindrome** or not, without using built-in palindrome checking functions.

## 🧠 Algorithm
1. Assign the string `"google"` to a variable.
2. Reverse the string manually using slicing (`[::-1]`).
3. Compare the original string with the reversed string.
   - If they are equal, print that the string is a palindrome.
   - Otherwise, print that it is not a palindrome.
4. Execute the program.

## 🧾 Program

Source file: [`string_palindrome_check.py`](string_palindrome_check.py)

```python
s = "google"
rev = s[::-1]

print("Original string:", s)
print("Reversed string:", rev)

if s == rev:
    print(s, "is a palindrome")
else:
    print(s, "is not a palindrome")
```

## Output

```text
Original string: google
Reversed string: elgoog
google is not a palindrome
```

![string_palindrome_check.py Output](string_palindrome_check_output.png)

## Result

Thus the Python program to check whether the string `"google"` is a palindrome without built-in palindrome functions was executed successfully and the output was verified.
