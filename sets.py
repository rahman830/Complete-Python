set = {1, 2, 3, 4, 5}

print(set)


print(type(set))  # Output: <class 'set'>

set.add(6)  # Add an element to the set

set.remove(3)  # Remove an element from the set

set.discard(7)  # Remove an element from the set (no error if not present)

set.pop()  # Remove and return an arbitrary element from the set

set.clear()  # Remove all elements from the set

print(set)  # Output: {1, 2, 4, 5, 6}


num1 = {1, 2, 3}
num2 = {3, 4, 5}

num1.union(num2)  # Output: {1, 2, 3, 4, 5}

print(num1.union(num2))  # Output: {1, 2, 3, 4, 5}



my_set = set()
my_set.add(8)
my_set.add(9)
print(my_set)  # Output: {8, 9}
print(type(my_set))  # Output: <class 'set'>



