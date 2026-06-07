"""slicing it is used to extract the set of characters
3 parameters start end and stepdifference
"""
letters="ABCDEFGHIJKLMOPQRSTUVWXYZ"
print(letters[3:12])
print(letters[3:13:1])
print(letters[1:12:2])
print(letters[2::2])
print(letters[::1])
print(letters[2::3])
print(letters[::3])
"""built in functions
upper,lower,title,capitalise,swapcase """
data="          today is a good day and you ahave an interview "
print(data.upper())
print(data.lower())
print(data.capitalize())
print(data.swapcase())
print(data.istitle())
print(data.find('T'))#this is not showing error and will not stop the application it will return -1 instaed of errror
#print(data.index('k'))# this will stop the application if it does not find the letter
print(data.find('y',2))

#print(data.find('y'+1
n="hfufyj5768u"

print(n.count("f"))
print(len(n))
"""isalpha
isnumeric 
isdigit """
data1="kalpana"
print(data1.isalpha())
print(data1.isalnum())
print(data1.isdigit())
print(data1.isnumeric())
num1="123"
print("isdigit")
print(num1.isdigit())
print(num1.isnumeric())
num1="123.5"
print("isnumeric")
print(num1.isdigit())
print(num1.isnumeric())
print(data.strip())
print(data.lstrip())
print(data.rstrip())
print(data.replace("t","o"))
