# Creating a list
a = [1,2,3,4,5]


#  append() is used  to add an  in the end of the list

# Adding element
a.append(6)

print("List after adding element:")
print(a)

# Removing element
a.remove(3)
#remove () is used to remove the first occurence ot the specified element from the list
print("List after removing element:")
print(a)



# Step 1: Create tuple
numbers = (10, 20, 30, 40)

print("Original Tuple:")
print(numbers)

# Step 2: Convert tuple into list
temp = list(numbers)

# Change element
temp[1] = 200

# Step 3: Convert list back into tuple
numbers = tuple(temp)

print("Updated Tuple:")
print(numbers)


