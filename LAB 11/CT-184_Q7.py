a = int(input("Enter three numbers: "))
b = int(input())
c = int(input())

if a < b and a < c:
    print("The smallest number is ", a)
elif b < c and b < a:
    print("The smallest number is ", b)
else:
    print("The smallest number is ", c)