# # Recap 1
# import random
# random1 = random.randint(1, 6)
# random2 = random.randint(1, 6)
# random3 = random.randint(1, 6)
# print(f"1st dice: {random1}")
# print(f"1st dice: {random2}")
# print(f"1st dice: {random3}")
# if random1 % 2 == 0 and random2 % 2 == 0 and random3 % 2 == 0:
#     even = True

# if random1 % 2 == 1 and random2 % 2 == 1 and random3 % 2 == 1:
#     odd = True

# if even == True or odd == True:
#     print(f"All numbers are even/odd. ")
# else:
#     print(f"Not all numbers are even/odd. ")
# Recap 2
# num_days = int(input("How many days have you borrowed your book?"))
# if num_days > 25:
#      print("Remember to return your book!")
num_apples = int(input("How many apples have you bought?"))
if num_apples > 10:
     print("You will have a 10% discount for buying so many apples!")
     num_apples_cost = num_apples * 1 * 0.9
else:
     num_apples_cost = num_apples * 1

print(f"The cost will be ${round(num_apples_cost, 2)}")