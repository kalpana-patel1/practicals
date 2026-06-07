data=[("kat",21),("kate",43)]
s=sorted(data,key=lambda x:x[0])
print (s)
data1=[1,2,3,4,5,6]
ans1=list(map(lambda x:x**2,data1))
print(ans1)
data=[23,43,23,42,4,1]
ans=list(filter(lambda x:x%2==0,data))
print(ans)
#exceptions are unwanted event ,dont use word called error  that occur during the execution of a program and can be handled using try and except blocks
#exceptions handling is important to prevent the program from crashing and to provide a better user experience
#types of exception compile time and runtime
#errors are always runtime ,system level,out of memory is error ,not exception
#exceptions are at program level can handled by developer
"""n1=int(input("enter the numerator :"))
n2=int(input("enter the denominator :"))"""#if it is zero it will throw error and  abnormally terminate the program
#address/locatio/stack trace -which line has error
#error name- what is the error
#descriptiom- describe the error
#ans=n1/n2
#print(ans)
"""try:
 it is a block of code where we have chances of getting error
 or it is  ablock of clode which throws error
        risky code
    except:
    it is a block of code which handles the error if we get the error in try block then it will execute except block
    #handled code
    else:

    if there is no error in try block then it will execute else block
    finally:
    #execute always
    #close the resources 
    #when finally will not execute in which case
    raise: is keyword
    #used to raise an exception explicitly
    throw:
    #used to throw an exception explicitly
"""
n1=int(input("enter the numerator :"))
n2=int(input("enter the denominator"))
"""try:
    a1=n1/n2
    print(a1)
except TypeError as e:
    print("type error",e)
    print(e.__class__)"""
try:
    a1=n1/n2
    print(a1)
except ZeroDivisionError as e:
    print("you cannot divide by zero")
else:
    print("it will execute if no exception occur")
finally:
    print("it will execute always")
#when finally will not execute when there is no





