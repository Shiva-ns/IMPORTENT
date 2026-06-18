'''Python considers empty strings as having a boolean value of the ‘false’ and non-empty strings as having a boolean value of ‘true’.
For the ‘and’ operator if the left value is true, then the right value is checked and returned. If the left value is false, then it is returned
For the ‘or’ operator if the left value is true, then it is returned, otherwise, if the left value is false, then the right value is returned.'''

#repr is a built in fuction is used to get the string representaion of the result
#and operatore 
#ex1:
'''string1 = '' #MT string means falsy in python 
string2 = 'geeks' #non-MT truthy
print(repr(string1 and string2)) #falsy and truthy = falsy -> print or returns the = ''/first string
print(repr(string2 and string1)) #in reverse order same output '''

#ex2:
'''string1 = "shiva" #non MT -> truthy
string2 = "reddy" #non MT -> truthy
print(repr(string1 and string2)) # both are truthy and optr returns the second string'''
#ex3
'''string1 = "  "
string2 = "        "
print(repr(string1 and string2))'''


#or operater  both truthy return the first operand string var
#Ex1:
'''str1 = 'shiva' #truthy
str2 = 'reddy' #truthy
print(repr(str1 or str2)) #truthy or truthy = truthy -> it will return the first string'''
#ex2:
'''str1 = " " #here space is assigned
str2 = "                     "
print(repr(str1 or str2))'''

#not operator
#ex1:
str1 = 'shiva' #truthy
print(repr(not str1)) #!1/not truthy = 0 -> False it will return
str2 = ''
print(repr(not str2)) #!0/not Falsy = 1 -> True it will return





