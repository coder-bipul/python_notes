a=int(input("enter a number: "))

if a<=1:
    print(f"{a} is neither prime nor composite")
else:    
    for i in range(2,a):
        # i+=1 no need to write. for loop automatically increase i value by 1.
        # print(i)
        if a%i==0:
            print(f"{a} is not a prime number i.e composite")
            break
            
    else:
            print(f"{a} is a prime number")
print("end of the program")