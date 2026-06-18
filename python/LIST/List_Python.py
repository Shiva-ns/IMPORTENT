#Python Lists are just like dynamically sized arrays, declared in other languages (vector in C++ and ArrayList in Java). In simple language, a list is a collection of things, enclosed in [ ] and separated by commas. 

'''var = ["geeks","for","geeks"]
print(var)'''

#Creating a list in python
#Example 1

#creatin a list
'''List = []
print("print the mt strings : ")
print (List)
#create the list of numbers 
list = [10,20,30]
print("print the list of numbers : ")
print(list)
#create the list of strings and accessing the index 
lsit = ["shiva", "reddy","muni","venkat"]
print("The list of string",list,"and indexes string :", list[2])'''



#Example 2 creating a list with multiple disticnt or duplicate elements
#creating the list with the use of numbers
#having the duplicate elements 
'''list = [1,2,3,4,5,3,6,2,1,1,2]
print("duploicate elements : ", list)
 #creating a list with mixed datatypes values 
 #having numbera and strings
list = [1,2,3,"shivq","reddy","venkat",'d','r',5,6,"skfjef",'euheiuqhs']
print("list with the use of mixed values : ", list)'''

#getting the size of python list 
#creating a list 
'''list = []
print(len(list))
#creating a list numbers 
list1 = [10,4,8,5]
print(len(list1))'''

#accessing elements from single dimensiion 
'''list = [30,80,"reddy",'g',34,78]
print("Accessing the single dimensssion list : ",list[2],list[5])'''

#accessing the multi dimenssion in the list 
'''list = [1,3,5,7,"shiva",12,45,"reddy"]
print("accessing multi dimenssion list : ")
print ("print the 'v'  in the string in shiva, reddy, in reddy r : ",list[4][3],list[7], list[7][0])'''

#negative indexing
'''list = [1,2,'school','4','for','6','geeks']
print("Accessing element using native indexes : ")
print("print the last elements of list :", list[-1])
print("print the last third element os list : ", list[-3])
#negative indexes with 2 dimenssional array 
print("print the char h in 'school' : ",list[-5][-4])'''

#taking input of a list 
'''list = input("Enter the student info : ")
List = list.split()
print(List)'''
# input the list as string
'''string = input("Enter elements (Space-Separated): ")

# split the strings and store it to a list
lst = string.split()  
print('The list is:', lst)   # printing the list'''


#input size of the list
n = int(input("Enter the size of list : "))
#store the integers in a list using map,
#split and strip functions
lst = list(map(int, input("Enter the integer\Elements : ").strip().split()))[:n]
#map(int, ...) means that map() will apply the int function to each element in the input. This converts each input string into an integer.
#  strip() removes any leading and trailing whitespace (spaces, tabs, newlines) from a string.
#print the list 
print("The list is : ", lst)
print("type 1: ", type(lst[1]))
print("type 2: ", type(lst[2]))
print("type 3: ", type(lst[3]))
