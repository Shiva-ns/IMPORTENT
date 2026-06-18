#Creating a set 
'''set1 = set([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16])
print("\nprint the list Berfore the removing or discarding the elments in the Set  : ")
print(set1)

#removing the elemets in a set using the sremove function 
set1.remove(5)
set1.remove(15)
print("\nAfter the removing the elements : ")
print(set1)
#Removing the elements from set using the discard() method 
set1.discard(8)
set1.discard(6)
print("\nAfter discarding the elements in the set : ")
print(set1)

#removing the elements from set using iterator method 
for i in range (1,4):
    set1.remove(i)
print("\nAfter removing the elements in the set by using the iteration method : ", set1)'''

#using the pop to remove the elements in the set 
'''set2 = set([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16])
set2.pop()
print(set2)'''

#Typecasting Objects into Sets
#list -> set 
'''my_list = [1,2,3,4,5,56,6,1]
print("\nBefore the typecasting : ",my_list)
my_set1 = set(my_list)
print("\nAfter type casting : ", my_set1)
#string  -> set 
string = "helloshivareddy"
print("\nBefore the typecasting : ",string)
string_set = set(string)
print("\nAfter the typecasting : ",string_set)'''

#Example: Implementing All Functions
def create_set():
    my_set = {1, 2, 3, 4, 5}
    print(my_set)


def add_element():
    my_set = {1, 2, 3, 4, 5}
    my_set.add(6)
    print(my_set)


def remove_element():
    my_set = {1, 2, 3, 4, 5}
    my_set.remove(3)
    print(my_set)


def clear_set():
    my_set = {1, 2, 3, 4, 5}
    my_set.clear()
    print(my_set)


def set_union():
    set1 = {1, 2, 3}
    set2 = {4, 5, 6}
    my_set = set1.union(set2)
    print(my_set)


def set_intersection():
    set1 = {1, 2, 3, 4, 5}
    set2 = {4, 5, 6, 7, 8}
    my_set = set1.intersection(set2)
    print(my_set)


def set_difference():
    set1 = {1, 2, 3, 4, 5}
    set2 = {4, 5, 6, 7, 8}
    my_set = set1.difference(set2)
    print(my_set)


def set_symmetric_difference():
    set1 = {1, 2, 3, 4, 5}
    set2 = {4, 5, 6, 7, 8}
    my_set = set1.symmetric_difference(set2)
    print(my_set)


def set_subset():
    set1 = {1, 2, 3, 4, 5}
    set2 = {2, 3, 4}
    subset = set2.issubset(set1)
    print(subset)


def set_superset():
    set1 = {1, 2, 3, 4, 5}
    set2 = {2, 3, 4}
    superset = set1.issuperset(set2)
    print(superset)


if __name__ == '__main__':
    create_set()
    add_element()
    remove_element()
    clear_set()
    set_union()
    set_intersection()
    set_difference()
    set_symmetric_difference()
    set_subset()
    set_superset()
