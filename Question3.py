n = int(input("Enter number: "))
total = 0

for i in range(1, n):
    if n % i == 0:
        total = total + i

if n > 0 and total == n:
    print("Perfect Number")
else:
    print("Not Perfect Number")