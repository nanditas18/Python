# Write a Python program to count the number of even and odd numbers in a series of numbers

even_count = 0
odd_count = 0
series = int(input("Enter the number of elements in the series: "))
for i in range(series):
    num = int(input("Enter a number: "))
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("The number of even numbers is:", even_count)
print("The number of odd numbers is:", odd_count)