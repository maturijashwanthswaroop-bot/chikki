num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number:"))
num3 = int(input("Enter a number: "))
if num1 == num2 == num3:
    print("Equilateral Triangle")
elif num1 == num2 or num1 == num3 or num2 == num3:
    print("isocelous Traingle ")
elif num1 !=num2 or num1 !=num2 or num2 != num3:
    print("scalar Triangle")
    