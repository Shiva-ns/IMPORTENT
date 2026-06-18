#list.append()
'''list = [3,2,6,4]
print("Before append : ",list)
list.append(5) #here doing changing means muttation 
print("After append : ", list)'''

#list.sort() -> ascending
# When you call list.sort(), it does not create a new list. Instead, it reorders the elements of the original list itself.
'''list = [3,2,6,4]
print("before ending : ", list)
list.sort()
print(list.sort()) #return none
print("After ascending : ", list)'''

#to make ascending for strings 
'''list = ["mango", "Apple","orange","graps","pappaya"]
print(list.sort(), list)'''

#list.sort(reverse=True) -> descrendung 
'''list = [4,1,3,2,7]
list.sort(reverse=True) #The sort() function sorts the list in place. In this case, you're passing the reverse=True argument to the sort() function, which tells Python to arrange the elements in descending order (from largest to smallest).
print(list)'''

#reverse the list
'''list = [4,1,5,6,7]
print(print("Before reverse : ", list))
print( list.reverse(), "\nAfter reverse : ", list)'''

#list.insert(idx,el)
'''list = [4,6,1,5,9]
print("Before insert : ", list)
list.insert(2,10) #list.insert(index,element) only adding the element not overriding 
print("After inserting the element : ", list)'''

#list.remove() -> check the first occurance 
'''list = [4,1,2,3,2,1,6,7]
print("Before removing : ", list)
list.remove(2) # it will check the first occurance of the list
print("After removing the element : ", list)'''

#list.pop -> remove the data through index val
list = [4,1,7,8,3]
print("Before pop : ", list)
list.pop(3) #list.pop(indexval)
print("After pop of that index : ", list)

