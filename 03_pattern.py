# WAP to print the following pattern

for i in range(5):
    j=5-i
    print(j*"*")

print("\n")

for i in range(5):
    for j in range(i+1):
        print(j+1,end=" ")
    print()