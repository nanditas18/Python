### WAP to demonstrate the if,elif,else loop.

age = int(input("Enter your age: "))
if age>=18:
    print("You can vote.")
elif age<0:
    print("Invalid input.")
else:
    print("You cannot vote.")