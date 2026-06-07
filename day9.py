def print_name():
    print("kalpana patel")

#print_name()


"""def sum_numbers(a,b,c,d,e,f,g,h,i,j):
    return a+b+c+d+e+f+g+h+i+j


print(sum_numbers(2,23,12,12,12,12,1,2,7,9))"""
def sum_numbers2(*args):
    for num in args:
        print(num-1)
    #return sum(args)
#print(sum_numbers2(2,23,12,12,12,12,1,2,7,9))
def square(num):
    return num**2 , num**3
print(square(10) )
def square(num):
    num1=num**2
    num2=num**3
    return num1,num2
sq,cube=square(10)
print(sq,cube)
#lambda function are small anonymous function which can have any number of arguments but only one expression
#kwargs are used to pass a variable number of keyword arguments to a function
#advantages of lamda function and disadvantages of lambda 
#
square=lambda a:a**2
print(square)

