#In Python, the split() method without any arguments splits a string based on whitespace. This includes spaces, tabs (\t), and newlines (\n). The method breaks the string into a list of substrings (tokens), removing any extra whitespace in the process.
string = 'shiva reddy ns venkat reddy nv subbareddy nv manju mouni '
#print(string)
#print(string.split())
print(string.split(' ', 1))
print(string.split(' ', 2))
print(string.split(' ', 3))
print(string.split(' ', 4))
print(string.split(' ', 5))

