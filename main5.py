num = int(input())

original = num
n = len(str(num))
total = 0

while num > 0:
    digit = num % 10
    total = total + digit ** n
    num = num // 10

if total == original:
    print("Armstrong number")
else:
    print("Not Armstrong number")