import math
num = int(input("Enter a number "))
temp = num
total = 0 
while temp > 0:
        digit = temp % 10
        total +=math.favtoral(digit)
        temp //=10
if total == num:
    print(num, "is a strong number")
else:
    print(num, "is not a strong number")