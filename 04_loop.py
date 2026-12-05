# WAP to demonstrate use of break,pass and continue in a while loop

i=1
while i<10:
    if i==7:
        break
    elif i==3:
        pass
    else:
        print(i)
    i+=1