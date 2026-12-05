'''
Ask for a password string
If it’s at least 8 characters long and contains both digits and letters → "Strong"
If it’s shorter but still has both → "Weak"
If it has only digits or only letters → "Very Weak"
'''
password = input("Enter a password: ")
if len(password)>=8:
    if any(char.isdigit() for char in password) and any(char.isalpha() for char in password):
        print("Strong")
    else:
        print("Very Weak")
        
else:
    if any(char.isdigit() for char in password) and any(char.isalpha() for char in password):
        print("Weak")
    else:
        print("Very Weak")