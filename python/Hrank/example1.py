'''n = int(input())
val = n % 2
if(val != 0):
    print("Weird")
elif(n <= 5):
    print("Not Weird")
elif(n >= 6 and n <= 20):
     print("Weird")
else:
     print("Not Weird")'''
     
'''a = int(input())
b = int(input())
print(a+b)
print(a-b)
print(a*b)'''

'''a = int(input())
b = int(input())
print(a//b)
print(float(a/b))'''

'''n = int(input())
for i in range(0,n):
    print(i*i)'''
    
'''def is_leap(year):
    # Check the conditions for a leap year
    if (year % 400 == 0) or (year % 100 != 0 and year % 4 == 0):
        return True
    else:
        return False

year = int(input())
print(is_leap(year))'''


def is_leap(year): #here def if used to define the function 
    if (year % 400 == 0) or (year % 100 != 0 and year % 4 == 0):
        leap = True
    else: 
        leap = False
    return leap
year = int(input())
print(is_leap(year))

'''n = int(input())
for i in range(1,n+1):
    print(i,end ="" )'''