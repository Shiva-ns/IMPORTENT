# print("Here i am going to do mathematics operations:")
# a = 20
# b = 40
#print("the addition of 2 variable are:",a + b)

#name = input("Enter the name: ")
#print("Hello", name)

#age = int(input("Enter the age:"))
#print("age", age + 1)

# marks = int(input("Enter the marks:"))
# if marks >= 40:
#     print("Pass")
# else:
#     print("Fail")


# name = input("Enter your name: ")
# print("Hello,", name, "! welcome!")

# val = input("Enter your value: ")
# print(val)

# num = input("Enter the number:")
# name1 = input("Enter the name: ")
# print("Before type casting: ")
# print(num)
# print(name1)
# print("After Typre casting")
# print("Type of number", type(num))
# print("Type of name", type(name1))

#converting inputs into numbers
# num = int(input("Enter the number: "))
# print(num, "is of type", type(num))

# floatnum = float(input("Enter the decimal number: "))
# print(floatnum, "if of type", type(floatnum))

#taking multiple inputs

# x,y = input("Enter the numbers sepatated by spce: ").split()
# print("First number:", x)
# print("Second number:", y)

# s = "Brad"
# print(s)
# s = "Anjelina"
# age = 25 
# print(age)
# age = 65
# city = "New York"
# print(city)
# city = "bangalore"
# print(s,age,city)

# x = 5 
# name = "Samantha"
# print(x)
# print(name)

# x = 10
# print(x)
# x = "Now a string"
# print(x)
# a = b = c = 100
# print(a, b, c)

# x,y,z = 5, 5.5, "shiva" 
# print(x,y,z)

# s = "10"
# n = int(s)
# cnt = 5
# f = float(cnt)
# age = 25
# s2 = str(age)

# print(n)
# print(f)
# print(s2)

# n = 42
# f = 3.14
# s = "Hello, World!"
# li = [1,2,3]
# d = {'key' : 'Value'}
# bool = True

# print(type(n))
# print(type(f))
# print(type(s))
# print(type(li))
# print(type(d))
# print(type(bool))

#delete a variable using del keyword
# x = 10
# print(x)
# del x
# print(x)

# x = "shiva"
# print(x)
# del x
# print(x)

#swap 2 varials 
# a, b = 5, 10
# print("Before swap\n")
# print("a",a,"b",b)
# a,b = b,a
# print("After swap\n")
# print("a",a,"b",b)

#counting characters in a string 

# word = "python"
# lenght = len(word)
# print("Lenght of the word: ", lenght)

# a=13
# b=33
# print(a > b)
# print(a < b)
# print(a == b)
# print(a != b)
# print(a >= b)
# print(a <= b)

#logical operators
# a = True
# b = False
# print(a and b)
# print(a or b)
# print(not a)

#bitwise operators
# a = 10
# b = 4
# print(a & b)
# print(a | b)
# print(~a)
# print(a^b)
# print(a >> 2)
# print(a << 2)

#Assignment operators
# a = 10
# b = a
# print(b)
# b += a
# print(b)
# b -= a
# print(b)
# b *= a
# print(b)
# b <<= a
# print(b)
a, b = 10, 20
min = b if a < b else a
print(min)