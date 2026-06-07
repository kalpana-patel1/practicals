"""number=int(input("enter the number"))
start=int(input("enter the starting point"))
end=int(input("Enter the end point"))
while start<end:
    start,end=end
    print(f"{number}X {start}={number*start}")
    start+=1"""
arr=[]
n=int(input("Enter how many numbers you want to enter in the array: "))
for i in range(n):
    num=int(input("enter the numbers: "))
    arr.append(num)
arr.sort()
secondlargest=arr[-2]
secondsmallest=arr[1]
print("the numbers in the array are:",arr)
print(f"second largest number is:{secondlargest}and second smallest number is:{secondsmallest}")
#dictionaries
"""key-value
key must be unique
mutable unorderd,heterogenous keys are always unique but values can be duplicate

in order to add the new element or modify the element we can work with assignment
"""
dict={"data1":"php","data2":"java"}
print(dict)
dict["data1"]="Mongodb"
dict["data3"]="sql"
print(dict)
print()