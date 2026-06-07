"""n=int(input("Enter how many numbers you want to enter in the array: ") 
arr=[]
for i in range(10,120,3):

    arr.append(num)
print(arr))
data="today is a good day"
for i in data:
    print(i,end="#")"""

#prime number
"""sp=int(input("Enter the start point : "))
ep=int(input("Enter the end point: "))
for num in range(sp,ep+1):
    if num>1:
        for i in range(2,num):
            if num%i==0:
                break
        else:
            print(num)

sp=int(input("Enter the start point : ")   )
ep=int(input("Enter the end point: "))
for num in range(sp,ep+1):
    for i in range(1,11):
        print(f"{num}X{i}={num*i}")
   

myList=[[12,34,56],
[12,67,78],
[12,90,23]
]
print(myList)
for i in myList:
    print(i)

for r in myList:
    for c in r:
        print(c,end=" ")
    print()
    # this is used to print the next row in the new line
data1=[[1,2,3],
       [4,5,6],
       [7,8,9]]
data2=[[1,2,3],
       [4,5,6],
       [3,5,6]]
#adding two matrices
result=[[0,0,0],
        [0,0,0],
        [0,0,0]]       
 
for i in range(len(data1)):
    for j in range(len(data2[0])):
        result[i][j]=data1[i][j]+data2[i][j]
for x in result:
    print("result:",x)"""

numbers=[1,2,3,4,5,6,7,8,9]
numbers.append(10)
print(numbers)
days=["Monday","Tuesday","Wednesday","Friday"]
days.insert(2,"Thursday")#takes only two parameters index and value
print(days)
days.remove("Friday")
print(days)
web=["HTML","CSS","JavaScript"]
database=["MySQL","MongoDB","Oracle"]
web.extend(database)
print(web)
#create matrix using  enter the number of rows and columns from the user and store the values in 2 by 3 matrix and enter the numbers 
# for the matrix from the user and print the matrix and print matrix in the form of rows and columns

rows=int(input("Enter the number of rows: "))
cols=int(input("Enter the number of columns: "))
matrix=[]
for i in range(rows):
    row=[]
    for j in range(cols):
        num=int(input("Enter the number: "))
        row.append(num)
    matrix.append(row)
for r in matrix:
    for c in r:
        print(c,end=" ")
    print()
