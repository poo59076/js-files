1.
for i in range(1, 6):
    print(i)

2.
nums = [1, 2, 3, 4, 5]
total = 0
for num in nums:
    total += num
print(total)

3.
for i in range(2, 11, 2):
    print(i)

4.

i = 5
while i > 0:
    print(i)
    i -= 1

5.
n = 5
fact = 1
while n > 0:
    fact *= n
    n -= 1
print(fact)

6.
nums = [1, 3, 5, 6, 7]
i = 0
while i < len(nums):
    if nums[i] % 2 == 0:
        print(nums[i])
        break
    i += 1

7.
i = 1
while True:
    print(i)
    i += 1
    if i > 3:
        break
