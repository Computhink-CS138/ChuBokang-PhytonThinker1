#Recap 1
# num = int(input("Give a number"))
# if num % 3 == 0 and num % 5 == 0:
#     print("This number is both a multiple of 3 and 5")
#Task 1a
# visitors = 4

#while visitors < 25:
#      visitors += 1
#      print(visitors)
#Task 2
# visitor = 0
# while True:
#     visitor += 1
#     print(visitor)
#     #Condition to stop forever loop
#     if visitor >= 50:
#         break
#Task 3
# varible = input("What do you want to order?\n")
# while True:
#     varible = input("What do you want to order?\n")
#     if order == "end":
#         break
#     order +=  ", " + varible  #Adding a new order
# print(f"Your order: {order}")
#Task 4
# counter = 10
# while not counter <= 0:
#     print(counter)
#     counter -= 1
# else:
#     # When loop is false
#     print("Happy New Year!")
#Task 5
import random
score = 0
while True:
    num1 = random.randint(1,10)
    num2 = random.randint(1,10)
    operator = random.randint(1, 3)
    if operator == 1:
        ans = num1 + num2
    elif operator == 2:
        ans = num1 - num2
    else:
        ans = num1 * num2
    user_ans = int(input(f"What is {num1} {operator} {num2}?\n"))
    if user_ans == ans:
        print("Your are correct!")
        score -= 1
        break
    else:
        print("Wrong! Try again.")


