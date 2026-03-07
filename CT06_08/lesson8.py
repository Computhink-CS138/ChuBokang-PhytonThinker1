#  print("Hello from lesson 8")
#  for i in range(5, 11, 1):
#      print ("loop one!")
#      for j in range(3):
#            print("loop two!")
# #                                                   # Recap 1
# total = 1
# for i in range(1, 6):
#      What is number #1?
#     answer = int(input("What the number " + str(i) + "? "))
#     total = total * answer # total = 5 * 5
# print("The product is " + str(total))

#                                               Task 1
# import time


# seconds = int(input("How many seconds? "))
# for i in range(seconds, 0, -1):
#     print(i)
#     time.sleep(1)

#                                               task 2
# import random

# random_number = random.randint(1, 6)
# print (random_number)


#                                               Task 2b
# import random
# for i in range(20):
#     random_num = random.randint(0, 9999)
#     print (ran_num)

#                                                task 3

# true_or_false = 1 <= 2
# print (true_or_false)

#                                                Task 3b
# boolean1 = True
# boolean2 = False
# print(boolean1 == boolean2)

#                                                Task 5
# import random
# num1 = random.randint(1, 10)
# guess = int(input("Guess the number! "))
# 7

# print("The random number is: " + str(num1))
# print(guess == num1)

#                                                Task 6
import random

num1 = random.randint(1, 10)
num2 = random.randint(1, 10)
answer = num1 * num2
user_answer = int(input("What is "+ str(num1) + " x " + str(num2) +"? "))
print(user_answer == answer)