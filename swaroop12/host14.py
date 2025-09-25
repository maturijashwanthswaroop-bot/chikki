# teja = int(input("Enter a number: "))
# num = [2,5,8,6,1]
# if teja == num:
#     print(teja, "is the num")
# else:
#     print(teja)
num = [1,3,2,9,5,4]
for number in num:
    if num % 2 == 0:
        print(num,'is the first even number')
        break
    else:
        print("no even number")