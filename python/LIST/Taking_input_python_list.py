#example - 1
string = input("Enter input of list : ")
lst = string.split()
print("out put : ", lst)

n = int(input("Enter the size of the list : "))
list_elements = list(map(int, input("Enter the integer\ elements : ").split()))[:n]
print(list_elements)