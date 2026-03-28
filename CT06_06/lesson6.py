# Num_of_ques = int(input("How many questions would you like? "))
# import random
# for i in range(Num_of_ques):
#     random_num1 = random.randint(1, 10)
#     random_num2 = random.randint(1, 10)
#     answer = random_num1 * random_num2
#     userans = int(input("What is " + str(random_num1)+ " x " + str(random_num2) + "? "))
#     print(userans == answer)
#     if userans == answer:
#         print("Correct")
#     else:
#         print("Incorrect")


# num = int(input("What number do you want to find is even or odd? "))
# if num % 2 == 0:
#     print("This number is even.")
# else:
#     print("This number is odd.")
# num1 = int(input("What is the first number? "))
# num2 = int(input("What is the second number? "))
# if num1 % num2 == 0:
#     print("num2 is a multiple of num1" )
# else:
#     print("num2 is not a multiple of num1")


# score = 0
# answer1 = input("What is the capital of france? ").lower()
# if answer1 == "paris":
#     print("Correct!")
#     score += 1
# else:
#     print("Wrong! It is Paris.")
# answer2 = input("Who wrote 'To Kill a Mockingbird'? ").lower()
# if answer2 == "harper lee":
#     print("Correct!")
#     score += 1
# else:
#     print("Wrong! It was Harper Lee.")
# answer3 = input("I have cities, but no houses. I have mountains, but no trees. I have water, but no fish. What am I?").lower()
# if answer3 == "a map":
#     print("Correct! How did you know?")
#     score += 1
# else:
#     print("Wrong! HAHAHAHAHAHAHAHAHA IT IS A MAP")
# print(f"Your final score is {score}")


import random
random_num =  random.randint(1, 100)
print("Guess the number between 1 and 100. You have 5 attempts.")
for i in range(5):
    answer = int(input("Enter your number. "))
    print("Attempt 1/5")
    if answer == random_num:
        print("Correct!")
    else:
        if answer > random_num:
            print("Hint: Your guess is too high")
        else:
            print("Hint: Your guess is too low")