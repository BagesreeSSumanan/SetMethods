# 1.Write a program to remove 10,20,30 from set1 = {10, 20, 30, 40, 50}
set1 = {10, 20, 30, 40, 50}
set1.difference_update({10,20,30})

print(set1)

# 2.Write a program to return a set of elements present in set1 or set2, but not both, Also print the common elements if there is any element
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

final_set = set1.symmetric_difference(set2)
common =set1.intersection(set2)
print(final_set)
print(common)

# 3.Write a Python program to return a new set with unique items from both sets by removing duplicates.
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

newSet = set1.union(set2)
print(newSet)

# 4.Write a program to print the elements using for loop
languages = {'Python', 'Ruby', 'Java', 'C#', 'C', 'c++'}

for i in languages:
    print(i)

