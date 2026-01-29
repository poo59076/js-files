1.
i = 1
while True:
    print(i)
    i += 1
    if i > 10:
        break

2.
total = 0
i = 1
while True:
    total += i
    i += 1
    if i > 5:
        break
print(total)

3.
while True:
    try:
        num = int(input("Enter a number: "))
        print(f"You entered: {num}")
        break
    except ValueError:
        print("Invalid input, try again.")

4.
i = 5
while True:
    print(i)
    i -= 1
    if i < 1:
        break

5.
nums = [1, 3, 5, 6, 7]
i = 0
while True:
    if nums[i] % 2 == 0:
        print(f"First even: {nums[i]}")
        break
    i += 1
    if i >= len(nums):
        print("No even number")
        break

6.
n = 5
fact = 1
i = 1
while True:
    fact *= i
    i += 1
    if i > n:
        break
print(fact)

7.
a, b = 0, 1
count = 0
while True:
    print(a, end=' ')
    a, b = b, a + b
    count += 1
    if count >= 10:
        break


8.
while True:
    print("1. Option A\n2. Exit")
    choice = input("Choose: ")
    if choice == '2':
        break
    print("You chose A")

9.
total = 0
while True:
    num = int(input("Enter positive number (0 to stop): "))
    if num <= 0:
        break
    total += num
print(f"Total: {total}")

10.
while True:
    print("Hello")
    break  
