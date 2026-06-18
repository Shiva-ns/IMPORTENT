"""s="shivareddy"
print(s.capitalize())"""

"""s="shivareddy"
print(s.replace("s", "si"))"""

"""s="shiva"
print(s.find("h"))"""

"""s="kjsdbckjsc"
print(s.count("k"))"""

"""s="shivareddy"
print(s[::-1])"""

"""s="shivareddyaei"
c = 0
for i in s:
    if i in "aeiou":
        c += 1
print(c)"""

"""s1 = "shiva"
s2 = "shiva"
if s1 == s2:
    print("yes")
else:
    print("No")"""
    
"""s1 = "shivareddy"
for i in s1:
    print(i)"""
    
"""inp = "programming"
res = ""
for i in inp:
    if i not in res:
     res += i
print(res)"""

#extract first 5 charecters in string 
"""s = "shivareddy"
#print(s[:5])
#print(s[3:])"""

"""sent = "Split a sentence into words"
print(sent.split())"""

"""s1 = "shiva"
s2 = "reddy"
print(s1 +  s2)"""

"""s1 = "shi234"
#s1 = "shiva"
if s1.isdigit():
    print("Yes")
else:
    print("No")"""
    
"""s1 = "abc2d"
if s1.isalpha():
    print("Yes")
else:
    print("No")"""
    
""""x = "swiiss"""

"""for i in x:
    if x.count(i)==2:
        print(i)
        break"""

"""s="listen"
l="silent"

if sorted(s) == sorted(l):
    print("Anagram")
else:
    print("not anagram")"""


"""inpu = [4,1,5,2] #list creation 
inpu.reverse() #rearranges elements in opposit order
print(inpu)"""


"""x = [1,2,3]
x.append(4)
print(x)"""

"""x = [1,2,3]
x.append([4,5])
print(x)"""

"""x = [1,2,3]
x.append([4,5])
print(x)"""

"""x = [1,2,3]
x.insert(1,10)
print(x)"""


"""s="abcdefgabcdefgghijabc"
sub = "".join(sorted(set(s)))
print(sub)"""

"""dis1 = {1:"1","name":"shiva","company":"SmartSoc"}
dis2 = {"two":2,"name":"reddy","company":"Smartvirtusa"}
dis1.update(dis2)
print(dis1)"""

"""class car:
    def start(self):
        print("Car started")
c=car()
c.start()"""

"""t = (1,2,3,4)
n=list(t)
print(n)
n.append(5)
print(n)
t = tuple(n)
print(t)"""

"""s="pradeep"
print("even chars",s[0:7:2])
print("odd chars",s[1:7:2])"""

"""s="pradeep"
len = len
j=0
print("even")
for i in s[0:7:2]:
    print(j,i)
    j= j+2
x=1
print("odd")
for i in s[1:7:2]:
    print(x,i)
    x= x+2"""


"""lam = lambda x: print("Even") if x%2==0 else print("odd")
lam(4)"""


#sentence = ["shiva","is","a","good","boy"]
"""s="shiva is a good boy"
sentence = s.split()
print(sentence)
#print(sentence)
l = []
for j,i in enumerate(sentence):
    if j%2 == 0:
        l.append(i[::-1])
    else:
        l.append(i)

print(l)"""

"""l= [10,20,30]
l2=[2,3,4]"""

# Method 1: List Comprehension (No libraries needed)
"""result = [x * y for x, y in zip(l, l2)]
print("List Comprehension:", result)"""

# Method 2: NumPy (Requires 'pip install numpy')
"""import numpy as np
a1 = np.array(l)
a2 = np.array(l2)
print("NumPy Multiplication:", a1 * a2)"""


"""s = "Bengaluru is great"
print(s[:5])"""

"""s = "Python"
print(s[::-1])"""

"""s = "Banana is a tasty fruit"
print(s.count("a"))"""

"""s = "hello world"
s1 = s.upper()
print(s1.startswith("HELLO"))"""

"""s = "I am learning Python today"
l = list(s.split())
print(l)
print(l[3])"""

"""s = "madam"
r = s[::-1]
print(r)
if s == r:
   print("YES\n")
else:
    print("NO\n")"""
    
"""s = "Hello World"
count = 0
for i in s:
    if i in "aeiou":
      count += 1
print(count)"""


"""s = "welcome to python programming"
print(s.title())"""

"""s = "abcdefghij"
print(s[2:7])"""

"""s = "Python"
print(s[::2])"""

"""s = "Bengaluru"
print(s[-4::])"""

"""lst = [10, 20, 30, 40, 50]
print(lst[len(lst)//2])"""

"""lst = [1, 2, 3, 4, 5]
lst[1:4] = lst[1:4][::-1]
print(lst)"""

"""nums = [10, 20, 30, 40, 50]
nums.append(60)
print(nums)
nums.remove(30)
print(nums)"""


"""lst = [1, 2, 3, 4, 5]
print(lst)
lst[1:4] = lst[1:4][::-1]
print(lst)"""

#Sort the list in descending order and print it.
"""nums = [5, 2, 8, 1, 9, 3]
nums.sort()
#nums.sort(reverse=True)
print(nums[::-1])"""


#Find the sum, minimum, and maximum of the list.
"""nums = [4, 7, 2, 9, 1, 5]
print(sum(nums))
print(min(nums))
print(max(nums))"""


#Create a new list that contains only even numbers from the original list.
"""nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
l = []
j=0
for i in nums:
    if i % 2 == 0:
        l.append(i)
print(l)"""

#Merge two lists and remove duplicate values.
"""a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
merge  = a + b
print(set(merge))"""

#Find the index of value 7 in the list.
"""nums = [3, 6, 7, 1, 8, 7, 2]
j=0
for i in nums:
    if i == 7:
     print(i,"is the index of ", j)
    j +=1"""
#print(nums.index(7))

"""nested = [[1,2,3],[4,5],[6,7,8,9]]
flat = [x for sub in nested for x in sub]
print(flat)"""

"""nested = [[1,2,3],[4,5],[6,7,8,9]]
flat = []
for sub in nested:
    print("Current sublist:", sub)
    for x in sub:
        print("Current element:", x)
        flat.append(x)
print("Final flat list:", flat)"""

#Create a list of squares of odd numbers between 1 and 20.
# Use list comprehension

"""l = [3,2,7,6,9,8]
o=[x for x in l if x %2 != 0]
print(o)
s = []
for i in o:
    i=i**2
    s.append(i)
print(s)"""

#Unpack the tuple into three separate variables and print them.
"""t = (10, 20, 30)
a,b,c = t
print(a,b,c)"""


#Find the length of the tuple and check if 3 is present in it.
"""t = (1,2,3,4,5)
l = len(t)
print(l)
print(3 in t)"""

#Convert the tuple to a list, add 99, then convert back to a tuple.
"""t = (1, 2, 3, 4, 5)  
con = list(t)
print(con)
con.append(99)
print(con)
t = tuple(con)
print(t)"""

#Count how many times 2 appears in the tuple.
"""t = (1, 2, 3, 2, 4, 2, 5)
#print(t.count(2))
count  = 0
for i in t:
    if 2==i:
       count += 1 
print(count)"""


#Swap the first and last elements of the tuple without converting to a list.
"""t = (10, 20, 30, 40, 50)
t = (t[-1],) + t[1:-1] + (t[0],) #concatination
print(t)"""

#Print the name and city of the student.
"""student = {"name":"Ravi","age":21,"city":"Bengaluru"}
print(student["name"], student["city"])"""

#Add a new key 'marks' with value 95. Then update 'age' to 22.
"""student = {"name":"Ravi","age":21}
student["marks"] = 95
student["age"] = 22
print(student)"""

#Print all keys, all values, and all key-value pairs separately.
"""d = {"a":1, "b":2, "c":3}
print(d.keys())
print(d.values())
print(d.items())"""

#Find the student with the highest marks.
"""marks = {"Alice":92, "Bob":78, "Charlie":95, "Diana":88}
topper = max(marks, key=lambda k: marks[k])
print(topper)"""

#using for loop 
"""marks = {
    "Alice":92,
    "Bob":78,
    "Charlie":95,
    "Diana":88
}

highest_marks = 0
top_student = ""

for name in marks:

    if marks[name] > highest_marks:

        highest_marks = marks[name]
        top_student = name

print("Top Student:", top_student)
print("Highest Marks:", highest_marks)"""

#Count the frequency of each character in the string using a dictionary.
"""s = "banana"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch,0) + 1
print(freq)"""
        
#Print the multiplication table of 7 (from 1 to 10).
# Use a for loop with range()
"""for i in range(1,10):
    print(7*i)"""
    
#Print all elements of the list along with their index.
"""fruits = ["apple","banana","cherry","mango"]
for i in range(4):
    print(fruits[i])"""
    
#Calculate the sum of all numbers from 1 to 100 using a for loop.
# Write using for loop and range()
"""sum = 0
for i in range(1,101):
    sum += i
print(sum)"""

#Find all prime numbers between 1 and 50.
# Use nested for loop
"""for i in range(2,51):
    flag = 0
    for j in range(2,51):
        if i % j == 0:
            flag += 1   
    if flag == 1:
        print(i)"""
        

#Write a lambda to cube a number. Call it with 4.
# Define cube using lambda

cube = lambda x: x *x* x
print(cube(4))  
            

