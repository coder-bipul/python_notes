a=int(input("enter the value for a : "))
b=int(input("enter the value for b : "))
c=(input("enter the operator(+,-,*,/,%,**) : "))
if(c=="+"): # no need to use bracket in this conditional statement 
    print(a+b)
elif(c=="-"):
    print(a-b)
elif(c=="*"):
    print(a*b)
elif(c=="%"):
    print(a%b)
elif(c=="**"):
    print(a**b)
elif(c=="/"):
    print(a/b)
else:
    print("invalid input")

print("----thank you for using this calculator----")