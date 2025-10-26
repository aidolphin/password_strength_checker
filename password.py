def check_password():
    print("\n Interactive Password Strength Checker")
    #check.  empty string variable to store input
    password = "" 


#while for repetation until non-empty

    while not password:
        password = input("Enter a password to check: ").strip()

        #if to check condition
        if not password:
            print("Error: Password cant'be empty try again")

    #integer variable for strength
    score = 0
    if len(password) >= 8:
        score += 1
    
    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(not c.isalnum() for c in password):
        score += 1


    #decission for rating
    strength = ""
    suggestion = []

    if score <= 1:
        strength = "Very weak"
        suggestion.append("Add more character, mix case, number, symbols.")

    elif score == 2:
        strength = "Weak"
        suggestion.append("Improve by adding numbers or symbols.")

    elif score == 3:
        strength = "Medium"
        suggestion.append("Good but add uppercase or symbol for better.")

    elif score == 4:
        strength = "Strong"
        suggestion.append("Solid-consider longer for max security.")

    else:
        strength = "Very Strong"
        suggestion.append("Excellent! keep unique.")


    print("\n -Password Analysis-")
    print(f"Strength: {strength} (score: {score}/5)")
    print("Suggestion: ")
    for sugest in suggestion:
        print(f"-{sugest}")
    #repeat string
    print("-" * 30)



if __name__ == "__main__":
    check_password()
