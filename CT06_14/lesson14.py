# Recap 1 (1a)
# import random

# numbers = []

# for i in range(5):
#     random_roll = random.randint(1, 6)
#     numbers.append(random_roll)

# print(numbers)

# Recap 1 (1b)

# roll_sum = 0
# for i in range(len(numbers)):
#     roll_sum += numbers[i]
# print(f"Roll sum: {roll_sum}")

# Task 1
# fruits = ["apple", "banana", "cherry", "durian"]
# costs = [2.00, 3.20, 5.00, 10.40]
# for i in range(len(fruits)):
#     print(f"{fruits[i]} is ${costs[i]}")

# Task 2
# items = ["Apple", "Milk", "Bread", "Egg", "Chocolate"]
# stock = [15, 0, 8, 25, 3]

# print("------Inventory Check------")

# for i in range(len(items)):
#     if stock[i] >= 10:
#         status = "Well stocked"
#     elif stock[i] < 10 and not stock[i] == 0:
#         status = "Low stock"
#     else:
#         status = "out of stock"
#     print(f"Item: {items[i]} is | Stock: {stock[i]} | status: {status}")

# check_item = input("Check stock for what item? ").capitalize()
# if check_item in items:
#     check_index = items.index(check_item)
#     print(f"We have {stock[check_index]} {check_item}s left. ")
# else:
#     print(f"Error: {check_item} not found in database. ")

# Task 4
import random
possible_moves = ["scissors", "paper", "stone"]
player_score = 0
computer_score = 0
print("1. sciccors" \
" 2. paper" \
" 3. stone")
while player_score < 3 and computer_score < 3:
    computer_move = random.choice(possible_moves)
    player_move = input("What is your move number?")
    print(computer_move)
    if not player_move == 1 or not not player_move == 2 or not player_move == 3:
        print("Please enter again")
    else:
        if player_move == "sizzors" and computer_move == "paper" or player_move == "stone" and computer_move == "sizzors" or player_move == "stone" and computer_move == "sizzors":
            print("You win this round!")
            player_score += 1
            print(f"Player score: {player_score}  Computer score: {computer_score}")
        elif player_move == computer_move:
            print("Its a draw!")
        else:
            print("You lose this round!")
            computer_score += 1
            print(f"Player score: {player_score}  Computer score: {computer_score}")
if player_score == 3:
    print("You win!!!")
else:
    print("You lose 😔")




