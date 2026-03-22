import re

def check_password(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search("[a-z]", password):
        score += 1
    if re.search("[A-Z]", password):
        score += 1
    if re.search("[0-9]", password):
        score += 1
    if re.search("[@#$%^&*!]", password):
        score += 1

    print("Score:", score, "/5")

    if score <= 2:
        print("Strength: Weak")
        print("Suggestion: Use uppercase, numbers & symbols.")
    elif score <= 4:
        print("Strength: Medium")
    else:
        print("Strength: Strong")

password = input("Enter password: ")
check_password(password)