multiplication = 5
for i in range(1, 11):
    print(multiplication, "x", i, "=", (i * 5))


fact = 1
for i in range(1, 6):
    fact = fact * i

print("Factorial of 5 = ", fact)


total = 0
for i in range(11):
    total += i

print("Sum = ", total)


table = 5
i = 1
while i <= 10:
    print(table, "x", i, "=", table * i)
    i += 1


some_table = 5
factorial_starting = 1
i = 1
while i <= some_table:
    factorial_starting *= i
    i += 1
print("Factorial of", some_table, "=", factorial_starting)

i = 10
while i >= 1:
    print(i)
    i -= 1
