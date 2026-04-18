#Task 1
# height1 = int(input("What is the first rider's height? "))
# height2 = int(input("What is the second rider's height? "))
# if height1 >= 120 and height2 >= 120:
#     print("You both may ride the ride.")
# else:
#     print("You both may not enter the ride.")
#Task 2
# number = int(input("Enter a number. "))

# if number % 3 == 0 and number % 7 == 0:
#     print(f"")
#Task 3 

# first_name = input("Enter your first name: ")
# last_name = input("Enter your last name: ")

# if first_name == "james" and last_name == "leong":
#     print("YOU ARE WANTED!")


#Task 4 
# rider1 = 25
# rider2 = 6

# if rider1 >= 18 or rider2 >= 18:
#     print("You are allowed to ride together")
# else:
#     print("You not are allowed to ride together")
#Task 5
# user_age = int(input("What is your age? "))
# if user_age >= 65 or user_age <= 12:
#     print("Ticket price is $15")
# else:
#     print("The ticket price is $20")
#Task 6 
# gender = input("What gender are you? ")
# if gender == "m" or gender == "male":
#     print("Valid Input")
# else:
#     print("Invalid Input")
#Task 9
# password = input("Enter your password: ")

# if not password == "Python123":
#     print("Access Denied")
#Task 11
username = "john123"
password = "pw123"

username_input = input("Enter your username: ")
password_input = input("Enter your password: ")
if username_input == username and password_input == password:
    print("Access approved")
elif username_input == username or password_input == password:
    print("username/password is incorrect.")
else:
    print("Access denied")



    