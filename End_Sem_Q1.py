"""
============================================================
Q1a. Multiples of 10
============================================================
You are writing a program to print numbers from 10 to 200.
The program must use a while loop and increase in multiples of 10.

Program Requirements:
- Start from 10
- End at 200
- Increase by 10 each time
- Use a while loop

============================================================
"""

# ============================================================
# Step 1: Create while loop
# ============================================================

num = 10
while not num == 210:
    print(num)
    num += 10


"""
============================================================
Q1b. Password Checker
============================================================
You are writing a program to check a password.

The program must:
- Store the password "superpass123"
- Ask the user to enter a password
- If correct, print:
    Access Granted
- If wrong, print:
    Access Denied

============================================================
"""

# ============================================================
# Step 1: Store password
# ============================================================
password = str("superpass123")


# ============================================================
# Step 2: Ask for input
# ============================================================
while True:
    answer = str(input("Please enter password: "))


# ============================================================
# Step 3: Check password and print result
# ============================================================

    if not answer == password:
        print("Access denied, please try again")
    else:
        print("Access Granted")
        break