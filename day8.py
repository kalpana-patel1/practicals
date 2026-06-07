
"""#create two set
set1={1,2,3,4,5}
set2={4,5,6,7,8}
#show common elemnts in set1 and set2
common=set1.intersection(set2)
print("commn elements in set 1 and set2 :",common)
unique=set1.symmetric_difference(set2)
print("unique elements in set1 and set2 :",unique)"""
#take input from user and  find common and unique elements in set1 and set
num=int(input("Enter the number of elements:"))
set1=set()
set2=set()
print("Enter elements for set 1:")
for i in range(num):
    element=int(input("Enter element for set 1: "))
    set1.add(element)
print("Enter elements for set 2:")
for i in range(num):
    element=int(input("Enter element for set 2: "))
    set2.add(element)
common=set1.intersection(set2)
print("commn elements in set 1 and set2 :",common)
unique=set1.symmetric_difference(set2)
print("unique elements in set1 and set2 :",unique)

#variable which stores the string  use split function it and store it in set and then find common and unique characters in set1 and set2
data="""
tvkn kdkdnin
frih nrnir
nruihfwioh
nfi ifjeow 
"""
split_data=data.split()
print(split_data)

set1=set(split_data)
print(set1)

#find the longest word from string variable
longest_word=max(split_data,key=len)

print("Longest word:",longest_word)