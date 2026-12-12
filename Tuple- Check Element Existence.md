# Tuple in Python: Check Element Existence

## 🎯 Aim
To write a Python program that checks if the element `'n'` and the element `8` exist within a given tuple.

## 🧠 Algorithm
1. Define a tuple `x` with some letters and numbers.
2. Use the `in` operator to check if the string `'n'` exists within the tuple.
3. Use the `in` operator to check if the integer `8` exists within the tuple.
4. Print the results.

## 🧾 Program

Source file: [`tuple_element_existence.py`](tuple_element_existence.py)

```python
x = ('p', 'y', 't', 'h', 'o', 'n', 5, 8)

print("Tuple:", x)
print("Is 'n' in tuple?", 'n' in x)
print("Is 8 in tuple?", 8 in x)
```

## Output

```text
Tuple: ('p', 'y', 't', 'h', 'o', 'n', 5, 8)
Is 'n' in tuple? True
Is 8 in tuple? True
```

![tuple_element_existence.py Output](tuple_element_existence_output.png)

## Result

Thus the Python program to check element existence in a tuple using the `in` operator was executed successfully and the output was verified.
