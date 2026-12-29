print("welcome to the treasure island.\nYour mission is to find the treasure.")
while True:
    a=input("enter left or right:")
    if a.lower()=="right":
        print("it is over")
        break
    elif a.lower()=="left":
        b=input("enter swim or wait: ")
        if b.lower()=="swim":
            print("it is over")
            break
        elif b.lower()=="wait":
            c=input("choose one door between the following colours\n1.red\n2.blue\n3.yellow\n")
            if c.lower()=="red":
                print("you loose")
                break
            elif c.lower()=="blue":
                print("you loose")
                break
            elif c.lower()=="yellow":
                print("congratulation! you win.")
                break
    else:
        print("invalid input! please try again.")
        break
print("end of the game.")


