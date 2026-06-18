Menu = {
       "latte":{
             "ingredients":{
                "water" : 200,
                "milk" : 100,
                "Coffee": 20,
           },
        "cost":200
       },
       "espresso":{
          "ingredients":{
             "water" : 200,
             "milk" : 50,
             "Coffee": 15,
         },
        "cost":150
       },
       "cappuccino":{
          "ingredients":{
             "water" : 200,
             "milk" : 80,
             "Coffee": 10,
        },
        "cost":100
      }
 }
    
profit=0
resourses={
    "water" : 500,
    "milk" : 400,
    "Coffee": 150,
}
def check_resourses(order_ingredients):
    for item in order_ingredients:
        if order_ingredients [item] > resourses[item]:
           print(f"Sorry there is not enough {item}")
           return False
    return True 
def proccess_coins():
    print("please insert coins:")
    total=0
    coins_five=int(input("How many 5Rs Coins?:"))
    coins_ten = int(input("How many 10Rs Coins?:"))
    coins_twenty=int(input("How many 20Rs Coins?:"))
    total=coins_five * 5 + coins_ten * 10 + coins_twenty * 20
    return total
def payment_is_Successfull(money_received, coffee_cost):
    if money_received >= coffee_cost:
        global profit
        profit += coffee_cost
        change = money_received - coffee_cost
        print(f"Here is your Rs{change} in change.")
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False
         
def make_coffee(coffee_name, coffee_ingredients):
    for item in coffee_ingredients:
        resourses[item] -= coffee_ingredients[item]
    print(f"Here is your {coffee_name} 🍵.. Enjoy !!")
    
        
    
    
    
is_on = True
while is_on:
    choice = input("What would you like to have ? (latte/espresso/cappuccino):")
    if choice == "off":
      # print("1\n")
       is_on = False
    elif choice == "report":
         print(f"Water={resourses['water']}ml")
         print(f"Milk={resourses['milk']}ml")
         print(f"Coffee={resourses['Coffee']}ml")
         print(f"Mony=Rs{profit}")    
    else:
     # print("2\n")
      coffee_type = Menu[choice]
      print(coffee_type)
      if check_resourses(coffee_type['ingredients']):
          payment = proccess_coins()
          if payment_is_Successfull(payment, coffee_type['cost']):
              make_coffee(choice, coffee_type['ingredients'])
          
          
    