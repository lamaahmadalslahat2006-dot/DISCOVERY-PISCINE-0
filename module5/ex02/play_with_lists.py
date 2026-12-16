#!/usr/bin/env python3
original = [2, 8, 9, 48, 8, 22, -12, 2]
new = []

for number in original:
    if number > 5:
        result = number + 2
        new.append(result)

print(original)
print(new)