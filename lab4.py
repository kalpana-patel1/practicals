# Define two sets
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print("Set A =", A)
print("Set B =", B)

# Union
print("\nUnion of A and B:")
print(A | B)

# Intersection
print("\nIntersection of A and B:")
print(A & B)

# Difference
print("\nDifference of A - B:")
print(A - B)

print("\nDifference of B - A:")
print(B - A)

# Symmetric Difference
print("\nSymmetric Difference of A and B:")
print(A ^ B)

# Subset
print("\nIs A subset of B?")
print(A.issubset(B))

# Superset
print("\nIs A superset of B?")
print(A.issuperset(B))

# Disjoint Sets
print("\nAre A and B disjoint sets?")
print(A.isdisjoint(B))



#33333333333333333333333333333333333333333333333
# Create a set
numbers = {10, 20, 30, 40, 50}

print("Original Set:")
print(numbers)

# 1. remove() method
numbers.remove(20)
print("\nAfter remove(20):")
print(numbers)

# 2. discard() method
numbers.discard(30)
print("\nAfter discard(30):")
print(numbers)

# 3. pop() method
numbers.pop()
print("\nAfter pop():")
print(numbers)

# 4. clear() method
numbers.clear()
print("\nAfter clear():")
print(numbers)