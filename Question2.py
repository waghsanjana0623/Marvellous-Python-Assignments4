n = int(input("Enter number: "))
count = 0

n = abs(n)

if n == 0:
    count = 1

while n > 0:
    count += 1
    n = n // 10

print(count)