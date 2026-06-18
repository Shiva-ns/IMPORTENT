

s = "Python Programming"
#s.find("Pro"):
# This method searches for the substring "Pro" within the string s.
# The substring "Pro" starts at index 7 in the string "Python Programming" (the characters are indexed as follows: P(0), y(1), t(2), h(3), o(4), n(5), (6), P(7), r(8), o(9), g(10), r(11), a(12), m(13), m(14), i(15), n(16), g(17)).
# Therefore, s.find("Pro") will return 7.
print(s.find("Pro"))
# s.find("Java"):
# This method searches for the substring "Java" within the string s.
# Since the substring "Java" does not exist in the string "Python Programming", s.find("Java") will return -1, which indicates that the substring was not found.
print(s.find("Java"))