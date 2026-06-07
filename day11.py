"""my_set = {1, 2, 3} 
my_set.pop() 
print(my_set)
my_set = set()
my_set.add(10)
my_set.add(20) 
my_set.clear() 
print(my_set)
my_set = set([1, 2, 2, 3])
print(my_set)
set1 = {1, 2, 3} 
set2 = {1, 2} 
result = set1.issubset(set2)
print(result)
A = {1, 2, 3}
B = {4, 5, 6, 7, 8}
result = A - B
print(result)
set1 = {1, 2, 3} 
set2 = {3, 4, 5} 
result = set1 ^ set2
print(result)"""
#function are block of code which perform a specific task and can be reused in a program
#it is only execute when they are called
#types of function 
"""
function without argument and without return type
function with argument and without return type
function without argument and with return type
function with argument and with return type
Anonymous function or lambda function
lambda function are small anonymous function which can have any number of arguments but only one expression
functional argument
default argument
arbitrary argument
keyword argument
variable length argument

#factorial of a number using function
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
num=int(input("enter a number:"))
print("factorial of",num,"is",factorial(num))
#take dictionay and sort name on the basis of their name 
dict={"name":"kalpana"}
sorted_dict=sorted(dict.items(),key=lambda x:x[1])
print(sorted_dict)
list1=[1,2,3,4,5,6]
try:
      n=int(input("enter a index  number:"))
      value=list1[n]
      if n>6:
            raise IndexError("enter the number greater than 6")
      

except IndexError as e:
      print("index out of range",e)
except:
      print("an error occurred")
else:
      print(f"value at index {n} is {value}")
finally:
      print("it will execute always")

#write a program to accept the marks from user between 0 to 100
try:
      marks=int(input("enter the marks betweeen 0 to 100:"))
      if marks<0 or marks>=100:
            raise ValueError("marks should be between 0 to 100")
      print("marks entered is:",marks)
except:
      print("input is invalid")


###########################################"""
"""balance=50000

try:
    print( "1. check balance,2. withdraw,3. deposit")
    choice = input("Enter your choice: ")
    
    
    
    choice=int(input("enter your choice:"))
    if choice==1:
        print(f"your balance is {balance}")
    elif choice==2:
            withdraw=int(input("enter the amoount to withdraw:"))
            if withdraw > balance:
                    raise ValueError("insufficient balance")
            else:
                    print(f"withdrawal successful. remaining balance is {balance-withdraw}")
    elif choice==3:
          deposit=int(input("enter the amout to deposit:"))
          if deposit<=0:
                raise ValueError("deposit amount should be greater than zero")
          else:
                print(f"deposit successfull. updated balance is {balance+deposit}")

except ValueError as e:
    print(e)
except:
      print("an error occurred")"""
"""dictionary is a collection of key value pairs which is unordered,mutable and indexed
{}
heterogenous
Mutable
 adding:update,set,default,Assignment operator
deletion:pop,popitem,clear,del
Access:data.key



data={"data12":"c++","data2":"python","data3":"java","data4":"javascript"}
print(data)
data.pop("data2")
print(data)

data.popitem()
print(f"after popitem{data}")
data.clear()
print(f"after clear{data}")
del data["data1"]
print(f"after del{data}")
     
"""
"""
file handling is the process of reading and writing data to a file. it is an important aspect of programming as it allows us to store and retrieve data from files.
list=list()
Text=open("file.txt","r")#r for read,w for write,a for append
filename
relative path: if the python file and text file are isn the same directory
example of relative path: "file.txt"
 absolute path:if the python file and text file are in different directory
 example of absolute path: "C:/Users/DELL/Desktop/WEPP/file.txt"
 mode:
 r: read mode, it is used to read the contents of a file. if the file does not exist it will throw an error
 w: write mode, it is used to write data to a file. but in the file if something is already there it will overwrite the existing data
 a: append mode, it is used to write data to a file, but it wont erase the data

"""
"""list1=[21,23,45,67,89]
filter_list=(filter(lambda x:x%2==0,list1))
print(list(filter_list))"""
def evennumber(x):
      return x%2==0
values=[12,23,45,67,89]
data=filter(evennumber,values)
print(data)
print(list(data))
