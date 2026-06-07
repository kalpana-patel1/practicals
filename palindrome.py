# Python program to check palindrome number

num = input("Enter a number: ")

# Reverse the number
reverse = num[::-1]

# Check palindrome
if num == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")