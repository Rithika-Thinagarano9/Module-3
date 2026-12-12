s = "google"
rev = s[::-1]

print("Original string:", s)
print("Reversed string:", rev)

if s == rev:
    print(s, "is a palindrome")
else:
    print(s, "is not a palindrome")
