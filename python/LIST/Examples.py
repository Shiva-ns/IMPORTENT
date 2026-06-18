# so here example 
 #a = 100  ->  a is var & 100 is number, integer val, and also one literal 
#  ( in python #- > " a = true" -> for boolean )but( in C  " boolean a = true") here true is literal or Boolean.
#   so above here we understand python is a dynamically language by default it  will take the data type 


# -> Data types in the Python<-



	# 1. Text data type 
	# ->String 
	# Str represents strings of characters, enclosed in single, double, or triple quotes .e.g: -> 'hello' 
	              #           "world"
	               #        '''hello world'''
	# 2. Numeric Data types
	#   int -> represents integer values for ex:- (1,-10,100)
	# Float -> represents floating point or decimal values for ex:- (3.14, -2.5)
        #   complex -> complex values (3.14j, 1-2i)
	# 3. Sequence data type -> to collection of data is called sequence data type.'''
	#  '''Tuple -> ordered, immutable, separated by commas, enclosed in parentheses -> ex:- a = (1,2,3) 
	# List ->  ordered, mutable, separated by commas, enclosed in square brackets -> ex:- [1,2,3]'''

	# '''4. Mapping data type 
	#   dict -> Represents unordered collections of key - values pairs, enclosed curly braces (e. g., {'name':'john':'age':30})
	
	# 5. Set data type -> here set means non repeated set of values.
	#  set -> represents unordered collections of unique elements, enclosed  in curly braces (e.g., {1,2,3}) 

#    6.  Boolean data types
            # bool -> bool represents boolean values, which can be either True or   False. Often used for logical operations and control flow. 
        #  here -> (True & False T&F) is mandatory  in the python 
#   7. None data type -> None represents a special object that indicates the absence of a value or a "null" value.

# -> Type conversion<-
#  In programming, type conversion is the process of  converting .'''


#->  Implicit type conversion  -> computer itself convert 
#Ex:-
'''a = 100
b = 1.5
c = a + b
print(type(a)) #-> here output is the -> int 
print(type(b)) #-> here output is the -> float 
print(type(c)) #-> here output is the -> float -> this is the meaning of type conversion (int + float = float)'''

#->Explicit Type Conversion-> to convert manually  user will do 
 #  Ex:- 
'''a = 100 
a = float(a) #-> manually changed float
print(type(a)) #-> float
print(a) #-> 100.0'''

#->Conversion Hierarchy




#For ex:-  
'''a = '1'
a = int (a)
print(a) #-> 1'''

#-> Type conversion order
#Char -> int -> float ------

#-> not able to convert because size issue
#For ex:- long int = 100000000
 #long int = int (long int)
#-> able to convert
    # int #-> long int 

#-> Built - in type conversions 




#-> Hands on Examples 
num = 5 + 2.0
print(num)
print(type(num))
num_int = int(5.7)
print(num_int)
print(type(num_int))
num_float = float("3.14")
print(num_float)
print(type(num_float))
message = str(42)
print(message) #->  Some Examples on there specific topic


#Specifying Separator in Output
"""a = input()
name, x = a.split(",")
print("Name:", name ,",Age:", x, sep = "")"""

#--> End Parameters in Output
#Ex input = 5
#Ex O/p = Countdown: 5 4 3 2 1 Blast Off!
"""a = int(input("Enter the num:"))
print("Countdown:",a,"4 3 2 ", end = "1 Blast Off!")"""

#--> ArithMatic Operator
#i/p = 10,5
#o/p = Addition:15, Subtraction:5,Multiplication:50,Division:2.0
"""a,b = input().split(",")
x = int(a)
y = int(b)"""
"""add = int(x) + int(y)
sub = int(x) - int(y)
Mul = int(x) * int(y)
Div = float(x) // float(y)
print("Addition:",add,",Subtraction:",sub,",Multiplication:",Mul,",Division:",Div,sep = "")"""
# one more step 
#print("Addition:",x+y,",Subtraction:",x-y,",Multiplication:",x*y…


# Problem Solving
#1 . Finding the SUM of Two Numbers
#input = num1 = 5, num2 = 10
#output = SUM:15
"""num1 = int(input("num1"))
num2 = int(input("num2"))
sum = num1 + num2  
#print(f"SUM:{sum}")  #-> formating
print("Sum:",sum,sep="" )"""

#2. Finding the Area of a Circle
#input = radius = 5
#Sample output = Area of the circle:78.53981633974483
"""radius = int(input("radius = "))
#print(f"Area of circle:{float(3.14159 * (radius * radius))}" ) #area of the formula -> pie * radius^2
area = (3.14159 * radius*2) # Operator -> Exponantial = (var*2)
print(f"Area of circle:{area}" )"""

#3. Solving Quadratic Equations
#input: a = 1, b = -3, c = 2
#input: Roots:(2.0, 1.0)
a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
root1 = 0
root2 = 0
d = (b**2) - 4 * a * c
root1 = (-b + (d**(0.5)) ) / 2 * a   
root2 = (-b - (d**(0.5)) ) / 2 * a      
print(f"Roots: {root1}, {root2}")