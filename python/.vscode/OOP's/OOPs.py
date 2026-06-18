class Student:
    def __init__(self):
        print("Constructer execution ")
        self.name = "Shiva"
        self.rollnumber = 100
        self.marks = 70
    def talk(self):
        print("Hlo i am ",self.name)
        print("My Roll number is ", self.rollnumber)
        print("My marks is ", self.marks)
s = Student()
print("my name is ", s.name)
print("my Rollnuber is ", s.rollnumber)
print("My Markss is ",s.marks)

s.talk()
