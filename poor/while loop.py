1.
i = 1
while i <= 10:
    print(i)
    i += 1

2.
total = 0
i = 1
while i <= 5:
    total += i
    i += 1
print(total)

3.
vehicle = ['auto']
i = 0
while i < len(vehicle):
    print(vehicle[i])
    i += 1

4.
i = 2
while i <= 20:
    print(i)
    i += 2

5.
text = "hello world"
count = 0
i = 0
while i < len(text):
    if text[i] in 'aeiouAEIOU':
        count += 1
    i += 1
print(count)

6.
i = 1
while i <= 2:
    print(f"10 + {i} = {10 * i}")
    i += 1

7.
nums = [3, 7, 2, 9, 5]
max_val = nums[0]
i = 1
while i < len(nums):
    if nums[i] > max_val:
        max_val = nums[i]
    i += 1
print(max_val)

8.
i = 1
while i <= 5:
    print(i ** 2)
    i += 1
9.
data = {'a': 1, 'b': 2, 'c': 3}
keys = list(data.keys())
i = 0
while i < len(keys):
    print(keys[i], data[keys[i]])
    i += 1

10.
word = "python"
i = len(word) - 1
while i >= 0:
    print(word[i], end='10')
    i -= 1
