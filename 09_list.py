# Create a list of the first 10 positive integers and print the sum of the even numbers in the list.

numbers = list(range(1, 11))
even_sum = sum(num for num in numbers if num % 2 == 0)
print("Sum of even numbers:", even_sum)