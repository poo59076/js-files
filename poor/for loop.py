1.
for i in range(1, 11):
    print(i)

2.
total = 0
for i in range(1, 6):
    total += i
print(total)

3.
fruits = ['apple', 'banana', 'cherry']
for fruit in fruits:
    print(fruit)

4.
for i in range(2, 21, 2):
    print(i)
5.
text = "hello world"
count = 0
for char in text:
    if char in 'aeiouAEIOU':
        count += 1
print(count)

6.
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

7.
nums = [3, 7, 2, 9, 5]
max_val = nums[0]
for num in nums:
    if num > max_val:
        max_val = num
print(max_val)

8.
for i in range(1, 6):
    print(i ** 2)

9.
data = {'a': 1, 'b': 2, 'c': 3}
for key in data:
    print(key, data[key])

10.
word = "python"
for char in reversed(word):
    print(char, end='')
