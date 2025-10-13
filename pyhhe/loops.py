# for loop
for i in range(5):
    print(i)

# while loop
i = 0
while i < 5:
    print(i)
    i += 1

# for loop through list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# nested loop
for i in range(3):
    for j in range(2):
        print(i, j)

# loop with break
for i in range(10):
    if i == 5:
        break
    print(i)

# loop with continue
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)

# reverse loop
for i in range(5, 0, -1):
    print(i)

# while loop countdown
n = 5
while n > 0:
    print(n)
    n -= 1

# sum of numbers using loop
total = 0
for i in range(1, 6):
    total += i
print(total)

# loop through string
for ch in "hello":
    print(ch)
