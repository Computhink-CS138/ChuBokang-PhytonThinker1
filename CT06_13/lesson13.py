#Recap 1
# money = 1000
# while True:
#     print("--- ATM ---")
#     print("Options: ")
#     print("1. Withdraw")
#     print("2. Deposit")
#     print("3. Check balence")
#     print("4. Exit\n")
#     option = int(input("Please enter your choice number: "))
#     if option == 1:
#         amount_take = int(input("Please enter how much you will like to withdraw: "))
#         if amount_take >= money:
#             print("An error has occurred, please try again.")
#             continue
#         else:
#             print(f"${amount_take} has successfully been withdrawn")
#             money -= amount_take
#     elif option == 2:
#         amount_give = int(input("Please enter how much you will like to deposit: "))
#         print(f"${amount_give} has successfully been deposited.")
#         money += amount_give
#     elif option == 3:
#         print(f"You have ${money}")
#     elif option == 4:
#         print("Thank you for using this ATM")
#         break
#     else:
#         print("Option is invalid. Please try again.")
#Task 1
# grocceries = ["Apple",
# "Bread",
# "Carrots", 
# "Dates",
# "Eggs",
# "Flour",
# "Grapes",
# "Honney"
#  ]

# Task 1b
# grocceries[7] = "Herbs"
# print(grocceries)

# grocceries.insert(0, "Blabla") # First way

# grocceries.append("Banana")# Added to the end of list

# del(grocceries[0])
#Task 1d
# removed = grocceries.pop(2)
# print(grocceries)
#Task 2
# for i in range(len(grocceries)):
#     if grocceries[i] == "Apple":
#         print(f"{grocceries} I need 5 of these.")
#     if grocceries[i] == "Carrots":
#         print(f"{grocceries}: I need 3 of these.")
#     if grocceries[i] == "Grapes":
#         print(f"{grocceries}: Get the FreshFarm brand.")
#Task 3
#while True:
    # added_item = input("What items have you added to your basket? ")
    # if added_item == "end":
    #     print(grocceries)
    #     break
    # else:
    #     grocceries.insert(0, added_item)
#Task 4a
# catalogue = []
# while True:
#     user_ans = input("What items do you want to put in your list? ")
#     if user_ans == 'end':
#         break
#     else:
#         catalogue.append(user_ans)
#         print(catalogue)
# ask = input("What are you looking for? ")
# if ask in catalogue:
#     print(f"Yes, we have {ask}.")
# else:
#     print(f"We do not have {ask}.")
#Task 5
# import random
# random_list = []
# for i in range(10):
#     random_number = random.randint(1, 9999)
#     random_list.append(random_number)
# print(random_list)
# for i in range(len(random_list)):
#     print(f"Winner #{i + 1} is {random_list[i]}")
# pizza_toppings = ["Mushrooms", 
#                   "Pepperoni", 
#                   "Pineapple", 
#                   "Onions", 
#                   "Sausage",
#                   "Bacon",
#                   "Extra cheese",
#                   "Black olives",
#                   "Green peppers",
#                   "Fresh garlic"]
# while True:
#     order_toppings = []
#     for i in range(len(pizza_toppings)):
#         print(f"{i + 1}. {pizza_toppings}")
#         topping = int(input("What number of toppings do you what?"))
#         if topping == "end":
#             print(order_toppings)
#             break
#     else:
#Task 6 

















