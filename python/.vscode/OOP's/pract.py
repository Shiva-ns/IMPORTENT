#how to create a class & obj in python 
'''class CarDisign:
  def __init__(self, name_of_car, engine_name): #in python we are having init method to initialize the objecct 
      self.name=name_of_car
      self.engine=engine_name
      #print("Creating a new object")
      print("\n")
      
Tata = CarDisign("Indica","475Dl")
print(Tata.name)
print(Tata.engine)

Maruthi_Suzuki = CarDisign("swift","Z Series")
print(Maruthi_Suzuki.name)
print(Maruthi_Suzuki.engine)

mahendra = CarDisign("THOR","150bhp")
print(mahendra.name)
print(mahendra.engine)

BMW = CarDisign("BMW","S55B30")
print(BMW.name)
print(BMW.engine)

Benz = CarDisign("A-class","four-cylinder")
print(Benz.name)
print(Benz.engine)'''

#Class methods in the Python 
class Instructer:
 # followeres = 0 #class object variable 
  def __init__(self, name, address):
    self.name  = name
    self.address = address
    self.follower = 0
  def display(self, embedded):
    print(f"Hi i am {instructer_1.name} amd I am {embedded}")
  def update_followers(self,follower_name):
    followers += 1
    
instructer_1 = Instructer("Shiva","banglore")
print(instructer_1.name)
print(instructer_1.display("Embedded engineer"))
instructer_1.update_followeres("miku")
print(instructer_1.follower)
instructer_2 = Instructer("reddy","bangalore")

    

