'''Goal is to make a uber eat system that you can use that is coral themed. Also Use multiple data types, collections, user input,
and logic to create a small program.'''
def menu_OG():
    print("        Coral Uber Eat System")
    print(" See Locations")
    print(" Check Cart")
    print(" Finalize Order")
    print(" Quit")
Cart = []
Restaurant_location = ["Crdonalds","Coral King","Bird Bell", "Falcon Express","Raising Beak","Sonic"]
CDonald_menu = ["Bird mac", "Crnuggets", "Anguish Meal","American Fries","CrFlurry"]
CKing_menu = ["Beaker", "Spicy Nuggets", "Bannana Pie","Salad","Flaming Fries"]
BBell_menu = ["Nacho Beaks","Discovery Coral Box","Baja Blast","Slop'N'Pop","Shell Taco"]
FExpress_menu = ["Blue chicken","Nevada Beef","Mystery Slop Beef","Chowmein","Evil Sauce"]
RBeak_menu = ["The Kids Combo","The 10 Finger Combo","The Maniac Combo","The Crate Combo","The Sand Witch Combo"]
SONIC_menu = ["Gray Goop Soup","Chilli Cheese Bird","Sour ShamRock Slush","River Water","Sonic The HedgeHog"]
while True:
 menu_OG()
 location_res = input("")
#This is all of the menu options
 if location_res == '1':
     print("Input the name of the location to see the menu")
     print(Restaurant_location)
     print("Menu?")
     print("Go Back?")
     menu_res = input("")
     if menu_res == 'Go Back':
         print("Going Back!")
     if menu_res == 'Crdonalds':
         print("Input the name of the item to add it to your cart")
         print(CDonald_menu)
         print("Go Back?")
         cart_res = input("")
         if cart_res == 'Bird mac' or 'Crnuggets' or 'Anguish meal' or 'American Fries' or 'Crflurry':
             print("Item successfully added!")
             Cart.append(cart_res)
     if menu_res == 'Coral King':
         print("Input the name of the item to add it to your cart")
         print(CKing_menu)
         print("Go Back?")
         cart_res = input("")
         if cart_res == 'Beaker' or 'Spicy Nuggets' or 'Bannana Pie' or 'Salad' or 'Flaming Fries':
             print("Item successfully added!")
             Cart.append(cart_res)
     if menu_res == 'Bird Bell':
         print("Input the name of the item to add it to your cart")
         print(BBell_menu)
         print("Go Back?")
         cart_res = input("")
         if cart_res == 'Nacho Beaks' or 'Discovery Coral Box' or 'Baja Blast' or 'Slop & Pop' or 'Shell Taco':
             print("Item successfully added!")
             Cart.append(cart_res)
     if menu_res == 'Falcon Express':
         print("Input the name of the item to add it to your cart")
         print(FExpress_menu)
         print("Go Back?")
         cart_res = input("")
         if cart_res == 'Blue Chicken' or 'Nevada Beef' or 'Mystery Slop Beef' or 'Chowmein' or 'Evil Sauce':
             print("Item successfully added!")
             Cart.append(cart_res)
     if menu_res == 'Raising Beaks':
         print("Input the name of the item to add it to your cart")
         print(RBeak_menu)
         print("Go Back?")
         cart_res = input("")
         if cart_res == 'The Kids Combo' or 'The 10 Finger Combo' or 'The Maniac Combo' or 'The Crate Combo' or 'The Sand Witch Combo':
             print("Item successfully added!")
             Cart.append(cart_res)
     if menu_res == 'Sonic':
         print("Input the name of the item to add it to your cart")
         print(SONIC_menu)
         print("Go Back?")
         cart_res = input("")
         if cart_res == 'Gray Goop Soup' or 'Chilli Cheese Bird' or 'Sour ShamRock Slush' or 'River Water' or 'Sonic The HedgeHog':
             print("Item successfully added!")
             Cart.append(cart_res)
 if location_res == '2':
     print("The items in your Cart are")
     print(Cart)
 if location_res == '3':
     print(Cart)
     yn_choice = input("Are you sure you want to order this (Y/N)")
     if yn_choice == 'Y':
         print("Your total costs _")
         input("Would you like to give a tip?(0% - 100%)")
         print("Your order will be sent to you in about 3600 Days")
     if yn_choice == 'N':
         print("Going back!")
 if location_res == '4':
     print("Please use our app again!")
     break
#This is all of the resturants and what you can order from them
