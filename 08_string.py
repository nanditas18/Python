'''
1. Create a string variable s with the value "Hello World" and print its length.
2. Convert the string "Python Programming" to lowercase and print it.
3. Concatenate the strings "Data" and "Science" with a space in between and print the result.
4. Remove all leading and trailing whitespace from the string " Data Analysis " and print it.
5. Check if the string "level" is a palindrome (reads the same forwards and backwards) and print the result
6. WAP to print all even length words in a string
7. WAP to print number of cvc (consonant-vowel-consonant) pairs in each string
8. Reverse the string ‘Hello’ only using string slicing and print the result.
9. WAP to find minimum number of rotations to obtain actual string. Example: given string is “lohel” actual string is “hello” thus 2 rotations as l,o has to be rotated to the right to get actual string.
10. WAP to trim leading and trailing whitespaces from the string.
11. WAP to extract and display a substring using slicing based on user-specified start and end indices.
12. WAP to count the number of words in the string.
13. WAP to split the string into a list of words and then join them back into a single string with a user-defined delimiter.
14. WAP to allow the user to input multiple values (e.g., name, age, city) and format them into a sentence using placeholders.
15. WAP to display the frequency of each character in the string.
16. Write a python program to takes a list of words, reverses the order of the words, and then joins them into a single string with a hyphen - as the separator.
'''

q1="Hello World"
print(len(q1))

q2="Python Programming"
print(q2.lower())

q3="Data"+" "+"Science"
print(q3)

q4=" Data Analysis "
print(q4.strip())

q5="level"
if q5==q5[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

q6=input("Enter a string: ")
words=q6.split()
for word in words:
    if len(word)%2==0:
        print(word)

q7=input("Enter a string: ")
count=0
for i in range(len(q7)-2):
    if q7[i] not in 'aeiouAEIOU' and q7[i+1] in 'aeiouAEIOU' and q7[i+2] not in 'aeiouAEIOU':
        count+=1
print("Number of CVC pairs:", count)

q8="Hello"
print(q8[::-1])

q9="lohel"
def min_rotations(s):
    for i in range(len(s)):
        rotated = s[i:] + s[:i]
        if rotated == "hello":
            return i
    return -1
print(min_rotations(q9))

q10="   Hello World   "
print(q10.strip())

q11=input("Enter a string: ")
start=int(input("Enter start index: "))
end=int(input("Enter end index: "))
print(q11[start:end])

q12=input("Enter a string: ")
words=q12.split()
print("Number of words:", len(words))

q13=input("Enter a string: ")
delimiter=input("Enter a delimiter: ")
words=q13.split()
joined_string=delimiter.join(words)
print("Joined string:", joined_string)

name=input("Enter your name: ")
age=input("Enter your age: ")
city=input("Enter your city: ")
formatted_string="My name is {}. I am {} years old and I live in {}.".format(name, age, city)
print(formatted_string) 

q15=input("Enter a string: ")
frequency={}
for char in q15:
    if char in frequency:
        frequency[char]+=1
    else:
        frequency[char]=1
print("Character frequency:", frequency)

q16=input("Enter a list of words separated by spaces: ")
words=q16.split()
words.reverse()
joined_string="-".join(words)
print("Reversed and joined string:", joined_string)