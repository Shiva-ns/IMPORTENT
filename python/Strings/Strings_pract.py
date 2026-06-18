# data types examples
'''x = "HELLO world"
print("double quits in between = ",type(x))
a = 20
print("asigne number = ",type(a))
b = 20.5
print("store with real number = ",type(b))
c = 1j
print("store with complex numbers = ",type(c))
d = ["apple", "banana","cherry"]
print("collection of elemets and enclose with [] = ",type(d))
e = ("apple", "banana","cherry")
print("collection of elements and enclose with ()  = ",type(e))
f = range (6)
print("use built in function with range of =  ",type(f))
g = {"name":"john","age" : 36}
print("collection of elemetns(student details) and enclose with {} = ",type(g))
h = {"apple", "bana", "cherry"}
print("collection of data and enclose  with curly braces {} = ",type(h))
i = frozenset({"apple","bqana","cherry"})
print("using frozenset ({collection of data}) = ",type(i))
j = True
print("store boolians val like True and False  = ",type(j))
k = b"hello"
print("asigne with b and 'data' = ",type(k))
l = bytearray(5)
print("bytearray(value) = ",type(l))
m = memoryview(bytes(5))
print("memoryview()bytes(number) = ",type(m))'''


'''
x = str("Hello World")	
print(x)
x = int(20)	
print(x)
x = float(20.5)	
print(x)
x = complex(1j)
print(x)

x = frozenset(("hpple", "banana", "aherry"))	
print(x)
x = bool(5)		
print(x)
x = bytes(5)	
print(x)
x = bytearray(5)	
print(x)
x = memoryview(bytes(5))
print(x)'''


#String data type 
'''string1 = 'hello world'
print('single quits', string1)

string2 = "helloworld"
print("double quits", string2)

string3 = "hello world"
print("triple quits", string3)'''


#to access and print the string charecters
# --> positive indexes
'''name = "shivareddy"
print("to print the char a in given string: ",name[4])
print("to print the char e in given string: ",name[6])
print("to print the char i in given string: ",name[2])
print("to print the initial char in given string: ",name[0])
print("to print the char h & y in given string: ",name[1],"&" ,name[9])'''

# --> negative indexes
'''name = "venkatreddy "
print(len(name))
print('print the y = ',name[-2])
print('print the e = ',name[-5])
print('print the k = ',name[-9])
print('print the t = ',name[-7])
print('print the v = ',name[-12])
print('print the d & d = ',name[-3], '&', name[-4])'''

# String slicing
'''name = "geek for geeks"
print("print the charecters from g to g(positive indexes) = ",name[0:10])
print("prin the charectres from first e to last e = ", name[-13:-2])'''
'''String1 = "GeeksForGeeks"
print("\nSlicing characters between " 
      "3rd and 2nd last character: ")
print(String1[3:-2])'''

#Python string reversed
'''name = 'geeks for geeks'
print('reverse all charectres (positive indexes) = ', name[15 - 1::-1])
print('reverse all charectres (negative indexes) = ', name[::-1])
print('reverse specific mentioned s to f charectres(negative indexes) = ', name[:-10:-1])
print('reverse specific mentioned s to f charectres(positive indexes) = ', name[:5:15])'''
#built in function 
'''name = 'geek forgeeks'
name = "".join(reversed(name))  #join() function is used to combine the characters from the reversed iterator into a new string.
#The empty string "" is used as a separator, which means that the characters will be joined together without any additional characters between them.
print(name)'''

#https://www.geeksforgeeks.org/python-string/#accessing-characters-in-python-string continue from here 

# Deleting/Updating from a String
#by using the list
'''String = "hello shivareddy"
print("before updatin the Charecter\n")
print(String)
lenght = len(String)
print("lenght of the string :  ", lenght)'''
# print("length of the string : ",len(String))
#String is immutable so to updating the string we are using the list
'''list1 = list(String)
list1[4] = 'oo'
String2 = ''.join(list1)
print("After The String is updating\n")
print(String2)
lenght1 = len(String2)
print("lenght of the string :  ", lenght1)'''

#by using the slicing 
'''String3 = String[0:2] + 'l' + String[7:4:-1]
print(String3)'''
'''String3 = String[0:2] + 'p' + String[3:]
print(String3)'''

#upadte entair string 
'''String = "Welcome to smart soc ODC"
print("After upadting entair the string : ", String)'''

#deleting the character by using the del we can't able to delete but by usig the slice we can  
'''string = "hello i am geek"
print("Before deleting the string", string)

print("deleting the  indexes 4 means o  :")
del string[4]
print(string) '''
#error
# out put will give TypeError: 'str' object doesn't support item deletion

# by using slice 
'''string1  = "abcdefghijklmno"
print("before deleting the string :  ",string1)
#deleting a charecter 
string2 = string1[0:4] + string1[5:]
print("After the deleting index 4 = e the string :", string2)

string2 = string1[0:9] + string1[10:]
print("After the deleting index 9 = j the string :", string2)

string2 = string1[1:6] + string1[7:]
print("After the deleting index 0 = a & 6 = g  the string :", string2)

string2 = string1[0:2] + string1[3:8] + string1[9:]
print("After the deleting index c and i the string :", string2)

string2 = string1[0:2] + string1[3:8] + string1[9:12] + string1[13:]
print("After the deleting index c and i and m the string :", string2)
'''

#but deleting the entsire string also  we will get errorby using del
'''string = "helloworld"
print("Before the string deliting : ", string)
del string
print("After the string is deleting :", string) 
#error
#NameError: name 'string' is not defined. Did you forget to import 'string'?'''

'''
#Escaping sequence in the python 
string = "shivareddy 'bangalore'"
print(string)

# Escaping Single Quote
String1 = 'I\'m a "Geek"'
print("\nEscaping Single Quote: ")
print(String1)

#escaping double quites
string2 = "I'm a \"shiva\""
print("Escaping the double quites : ", string2)

#printing the pathes with the use of escap sequence 
string3 = "C:\\python\\shiva\\"
print("Escape back slashes : ",string3)

#printing the paths with the use of tab
string4 = "Hi\tGeeks"
print("tab : ", string4)

# Printing Paths with the
# use of New Line
String5 = "Python\nGeeks"
print("\nNew Line: ")
print(String5)

string6 = "Hi!, i\'am 'Shiva' from kar\\bangalore"
print(string6)'''

'''#examples
# Printing hello in octal
String1 = "\110\145\154\154\157" 
#\110 → 72 in decimal → 'H'
# \145 → 101 in decimal → 'e'
# \154 → 108 in decimal → 'l'
# \154 → 108 in decimal → 'l'
# \157 → 111 in decimal → 'o'
print("\nPrinting in Octal with the use of Escape Sequences: ")
print(String1)

# Using raw String to
# ignore Escape Sequences
String1 = r"This is \110\145\154\154\157"
print("\nPrinting Raw String in Octal Format: ")
print(String1)

# Printing Geeks in HEX
String1 = "This is \x47\x65\x65\x6b\x73 in \x48\x45\x58"
print("\nPrinting in HEX with the use of Escape Sequences: ")
print(String1)

# Using raw String to
# ignore Escape Sequences
String1 = r"This is \x47\x65\x65\x6b\x73 in \x48\x45\x58"
print("\nPrinting Raw String in HEX Format: ")
print(String1)'''



#python string formating 

#example 1:
#default order 
'''string = "{}{}{}".format('geeks', 'for', 'life')
print("Print string in default order : ", string)

#positional formating 
string1 = "{1}{0}{2}".format("gekks", "for", "shiva")
print("Print the strin1 in position in order : ", string1)

#keyword formating 
string2 = "{r}{f}{g}".format(g="geeks",f="for",r="reddy")
print("print string in order of the keyword : ", string2)'''


#without the string formating 
'''name = "shiva"
age = 23
city = "bangalore" 
#we should use the '+' to concatination 
data = "My name is " + name + " " + str(age) + "years old, an i live in " + city +""
print("without formating the string Bio data : ", data)

#with the string formating 
name1 = "reddy"
age1 = 24
city1 = "bang"
data1 = "My name is {name1}. i am {age1} years old, and i live in {city1}.".format(name1=name1, age1 = age1, city1 = city1)
print("With formating the String : ", data1)'''

# Example 2 :
#formating of integers
#decimal to binary
#example 1
'''string1 = "{0:b}".format(16) # {0}  This is a placeholder in Python's string formatting, :b  This is a format specifier It tells Python to convert the number to binary.
print("Binary representation of 16 is :  ",string1)


#example 2
string2 = "{0:b}".format(15) # it will return the "1111"
print("binary to decimal : ",string2)

#example 3
#formating of float
string3 = "{0:e}".format(165.6458)
print("Exponent representation of 165.6458 is : ")
print(string3)

# Rounding off Integers
String1 = "{0:.2f}".format(1/6) #here .2f means 0.1666666 to take only the 0.16 -> make it as the 0.17 round off. 
print("\none-sixth is : ")
print(String1)'''



#String alignement by using the operators (< , >, ^)
#Example 1
#For example, (<10) means that the string should be aligned to the left within a field of width of 10 characters.
'''String1="|{:<10}|{:^3}|{:>10}|".format("Geeks", "for", "geeks")
print("Left, center and right alignment with formating : ")
print(String1)
#example 2
string = "{0:^16}was founded in {1:<7}!".format("geeksforgeeks",2009)
#above logic {0:^16} {1:<4} here 0 is first argument (geeksforgeeks) and 1 is the second arguments (2009)
print(string)'''


#old style formating of integers
Integer1 = 12.3456789
print("Formatting in 3.2f format: ")
print('The value of Integer1 is %3.2f' % Integer1)
print("\nFormatting in 3.4f format: ")
print('The value of Integer1 is %3.4f' % Integer1)

