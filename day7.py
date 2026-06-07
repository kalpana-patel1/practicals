#all about tuples important
data=[12,34,56,76,45,67,89,90]
data2=data
#
data.append(100)
print("After adding 100 to data:")
print("original data",data)
print("data2:",data2)
data2[1]=200
print("After modifying data2:",data2)
print("original data:",data)
print("copy:",data2)
#deep copy is cretae using assignmnet operator
#shallow copy is created using copy module
data3=data.copy()

data3.append(300)
print("After adding 300 to data3:")
print("original data:",data)
data2[1]=400
print("After modifying data2 again:")
print("data2:",data2)
print("data3:",data3)
#print nested tuples
emp_details=((101,"John",150000), 
             (102,"Jane",60000),
               (103,"Doe",55000),(
                   104,"Smith",70000
               ),(105,"Emily",65000),
    
)
for emp in emp_details:
    print(f"Employee ID: {emp[0]}, Name: {emp[1]}, Salary: {emp[2]}")
#total salary of all employees
total_salary=sum(emp[2] for emp in emp_details)
#comprrehension to calculate total salary of all employees
print(f"Total Salary of all employees: {total_salary}")
#search for an employee by employee id with all information
code=int(input("Enter the employee ID to search:"))
for emp in emp_details:
    if emp[0]==code:
        print(f"Employee Id:{emp[0]},Name:{emp[1]},Salary:{emp[2]}")
        break
else:
        print("Employee not found.")
 #disp the employee with who salry greater than 100000
if(emp[2]>100000):
     print(f"Employee ID: {emp[0]}, Name: {emp[1]}, Salary: {emp[2]}")
else:
     print("No emplyee has salary greater then 100000")
"""
list[],ordered,indexing/slicing,mutable:
adding =>only one single element
update=>it will update the element

modification deletion,heterogenous,allows duplicate elements
tuple(),ordered,indexing/slicing,immutable: no adding modification deletion,heterogenous,allows
duplicate elements
set{},unordered,no indexing/slicing,mutable:adding and deletion,heterogenous,does not allow duplicate elements,unique values

"""
#set
"""it will print randomly beacuse it is unorderd
remove duplicates from the list and store in set
discard the duplicate values and store only unique values in the set"""
myset={12,34,56,76,4,12,12,12,12,125,67,89,90}#unique values only
print(myset)
#myset1={12,34,56,76,4,[12,67,89],90}
#we can not add list in set because list is mutable but we can add tuple in set
myset2={12,34,56,76,4,(12,67,89),90}
print(myset2)
#type error int is not iterable means that we are trying to iterate over an integer which is not possible because integers are not iterable objects. This error typically occurs when we try to use a for loop or any other iteration method on an integer variable instead of a collection like a list, tuple, or set. To fix this error, we need to ensure that we are iterating over a valid iterable object rather than an integer.
"""d=10
for i in d:
    print(i)"""
myset2.add(100)
print(myset2)
#data.add(1,2,3)
print(myset2)
myset2.update([23,45,6666])
print(myset2)
myset={12,3,311,34,56,76,4,12,12,12,125,67,89,90}
myset.remove(12)#stop the application if the element is not found in the set
print(myset)
myset.discard(34)#wont stop the application if the element is not found in the set
myset.discard(111)
print(myset)
"""pop will remove the random element from the set 
clear will remove all the elements from the set
del will delete the set completely and we can not access it after that"""
"""myset3={12,34,56,76,4,12,67,89,90}
myset3.pop()
print(myset3)
myset3.clear()
print(myset3)
del myset3
print(myset3)"""
#union and intersection of sets
d1={1,2,3,4,5}
d2={4,5,6,7,8}
union=d1.union(d2)
union1=d2.union(d1)
print("Union of d1 and d2:",union)
print("Union of d2 and d1:",union1)
intersection=d1.intersection(d2)
print("Intersection ",intersection)
intersection1=d2.intersection(d1)
print("Intersection ",intersection1)