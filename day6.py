"""data=[1,2,3,4,5,6,7,8,9]
data[0]=10
print(data)
data[1:4]=[20,30,40,78,98]#this will replace the values from index 1 to 3 with the new values
print(data)#and add the new values to the list but extend the list by 2 more values if the new values are more than the old values
#in case of list and dictioonary we can add  or modify the new values using indexing and slicing
#in order to delete the elements we use following methods
Remove() method is used to remove the first occurrence of a specified value from the list. If the value is not found, it raises a ValueError.
Syntax: list.remove(value)
Example:
my_list = [1, 2, 3, 4, 5]   
my_list.remove(3)  # This will remove the first occurrence of 3 from the list
print(my_list)  # Output: [1, 2, 4, 5]  
Pop() method is used to remove an element at a specified index and return it. If no index is specified, it removes and returns the last item in the list.
Syntax: list.pop(index)
Example:
my_list = [1, 2, 3, 4, 5]
removed_element = my_list.pop(2)  # This will remove the element at index 2 (which is 3) and return it
print(my_list)  # Output: [1, 2, 4, 5]
print(removed_element)  # Output: 3
Del statement is used to delete an element at a specified index or to delete the entire list.
Syntax: del list[index] or del list to delete the entire list

Example:
my_list = [1, 2, 3, 4, 5]       
del my_list[1]  # This will delete the element at index 1 (which is 2)

mydata=["java","python","c++","javascript"]
#mydata.remove("html")#this will remove the first occurrence of c++ from the list
print(mydata)
mydata.pop(2) #this will remove the element at index 2 which is javascript and return it
print(mydata)
mydata.pop() #this will remove the last element from the list which is python and return it
print(mydata)
mydata=["java","python","c++","javascript","html","css","sql" ]
#del mydata[1] #this will delete the element at index 1 which is python
print(mydata)
del mydata[1:4]
print(mydata)
#accept the 10 friuts from the user and store ina listafter that remove the user specific element mention by user if elemt by user if elemnt is not found then print the message element not found
fruits=[]
for i in range(5):
    fruit=input("Enter the name sof fruits:")
    fruits.append(fruit)
print(fruits)
fr=int(input("Enter the name of the fruit you want to remove:"))
for x in fruits:
    if x==fr:
        fruits.remove(x)
        print(f"{fr} has been removed from the list.")
        
    else: 
         print(f"{fr} not found in the list.")  
print(fruits)

#write aprogram to find the avaerage of n numbers entered by the user
num=[2,4,3,3,2,24.4,4.5,5,6,7]
print(num)
total=sum(num)
average=total//len(num)
print(f"The average of the entered numbers is: {average}")
data=[1,2,23,34,5,6,73,68,9]
print(data)
print("the toatl number of elements in the list is:",len(data))
print("the sum of the elements in the list is:",sum(data))
print("the maximum number in the list is:",max(data))
print("the minimum number in the list is:",min(data))
print("the average of the elements in the list is:",round(sum(data)/len(data),2))
data.sort()
print("the sorted list is:",data)
data.sort(reverse=True)
print("the sorted list in descending order is:",data)
data.reverse()
print("the sorted list in ascending order is:",data)
list is ordered, mutable, and allows duplicate elements. It is defined using square brackets [] and can contain elements of different data types.heterogenous
tuple is orderd ,heterogenous and immutable. It is defined using parentheses () and can contain elements of different data types.
mutable-adding delete,
sorting and reversing is not possible in tuples
data=(1,2,3,4,5,6,7,8,9)
data.sort()#this will give an error because tuples are immutable and do not support sorting
data=1,2,3,44,4
print(type(data))#this will give an error because tuples are immutable and do not support sorting"""
tuple1=(1,2,3,4,5)
print(tuple1)


#packaging and unpacking of tuples
