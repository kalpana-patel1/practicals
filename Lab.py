
#factorial of a given number
print("Factorial of a given number")
num = int(input("Enter a number: "))
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print(f"The factorial of {num} is {factorial}")

#prime Number
print("Prime Number")
num = int(input("Enter a number: "))
if num>1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a Prime Number")
            break
    else:
        print(num, "is a Prime Number")
else:
    print(num, "is not a Prime Number")


#pyramid pattern
print("Pyramid Pattern")
num = int(input("Enter a number: "))
for x in range(1,num+1):
    print("x"*x)
