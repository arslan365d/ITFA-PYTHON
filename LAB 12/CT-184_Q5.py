print("Find the Factorial of a Number!")
num = int(input("Enter the number: "))

i = num
fact = 1

while(i>=1):
    fact = fact *i
    i = i-1

print(f"The Factorial of {num} is {fact}")