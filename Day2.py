'''Arithmetic operators =7'''
num1=21
num2=2
print("Addition",num1+num2)
print("Subtraction",num1-num2)
print("Multiplication",num1*num2)
print("Division",num1/num2)
print("Floor division",num1//num2)
print("exponent",num1**num2)
print("Modulus",num1%num2)
'''boolean operators returns either true or false'''
'''comparison operators/Relational=6 true ad false'''
n1=12
n2=12
print(n1==n2)
print(n1!=n2)
print(n1<n2)
print(n1>n2)
print(n1>=n2)
print(n1<=n2)

"""logical operators =6 and -returns true if both statements are true
or-returns true if any one the conditions are true 
not -returns true if the statement is false"""
print("Logical operators")
c1=True
c2=False
print(c1 and c2)
print(c1 or c2)
print(not c1)
print(not c2)
"""Assignment operators"""
print("Assignment operators")
a=10
a+=5
print(a)
num=2
num3=5
num3+=num
print(num3)
"""membership operators=2
in-returns true if a sequence with the specified value is present in the object
not in-returns true if a sequence with the specified value is not present in the object"""
print("membership operator")
data="water"
print( "o" in data)
print( "o" not in data)
"""Identity operators=2
is-returns true if both variables are the same object
is not-returns true if both variables are not the same object"""
print("Identity operator")
a=[1,2,3]
b=[1,2,3]
c=b
print(a==b)#true because the values are same
print(a is b)#false because they are different objects in memory
print(a is not b)#true because they are different objects in memory
print(b is c)#true because they are same objects in memory
"""string is a collection of ordered elements,collection of characters ,
enclosed in single or double quotes and they are immutable-we cannot modify the string once it is created
indexing- to access the individual characters in a string we use indexing and it starts with 0
slicing- to access a range of characters in a string we use slicing and it is done
"""
print("String")
str1="Hello World"
print(id(str1))
print(str1)
str1="kalpana"
print(id(str1))
print(str1)
data1='rehan is good boy said his sister\'s'
print(data1)
data2="rehan is good boy said by his sister's"
print(data2)
print(type(data1))
print(type(data2))
poem="""roses are red 
violets are blue 
sugar is sweet
and so are you"""
print(poem)
"""python is ordered starting from the index value 0
indexing: it is used to access the individual characters in a string and it starts with 0
slicing: it is used to access a range of characters in a string and it is done
negative indexing starts from the end of the string and it starts with -1
"""
print("Indexing and slicing")
str2="Python programming"
print(str2[0])#P
print(str2[7])#p
print(str2[-1])#g