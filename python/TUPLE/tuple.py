#create an empty tuple
'''tuple1 = ()
print("Initial empty tuple : ")
print(tuple1)
print(type(()))'''

#creating a tuple 
#with the use of string 
'''tuple1 = ("geeks","for","1",5)
print("\nTuple with the use of string :")
print(tuple1)'''

#creating a tuple with 
#the use of list 
'''list1 = [1,2,3,4,5,6]
print("\nTuple using List : ")
print("This is List : ", list1)
list1[2] = 20
print("This is List : ", list1)
print("This is Tuple using List : ", (tuple(list1)))'''

#create a tuple
#with the use of built in function
'''Tuple1 = tuple('geeks') #with built in function 
Tuple2 = ('geeks') #without built in function 
print("\nTuple with the use of function : ")
print("With built in function : ",Tuple1)
print("Without built in function : ", Tuple2)
print("Just in print statment without any variable  : ", tuple('shivareddy'))'''

#creating tuple 
#with mixded data type
'''Tuple1 = (5, 'welcom', 7, 'geeks',8.00)
print("\nTuple with mixed datatype : ")
print(Tuple1) '''

#creating nested tuple 
'''tuple1 = (0,1,2,3,4) #len = 5
tuple2 = ('python', 'geek') #len = 2
tuple3 = (tuple1, tuple2) # len = 2 nested tuple 
print("\nTuple with nested tuple : ")
print(tuple3)'''

#Tuple with creating repitition
'''tuple1 = ('geeks',) * 3
tuple2 = (2) * 4 
tuple3 = (5) + 5
print("\nTuple with repetition : ")
print(tuple1)
print(tuple2) # out put = 8
print(tuple3) #out put = 10'''

#with the use of loop 
'''tuple1 = ('geeks')
n = 5 
print("\nTuple with a loop")
i = 5
for i in range (n) :
    tuple1 = (tuple1,)
    print(tuple1)'''