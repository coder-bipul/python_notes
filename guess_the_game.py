import random
def lucky_number():
    generated_number= (random.randint(0,51))
    while True:
       
       a=int(input("enter your number: "))
      
           
       difference= abs(a-generated_number) #makes negative values positive
       
       if  a==generated_number:
              print("congrats you got your lucky number")
              break
       elif difference<=5:
              print("you are colse to the value i.e around 5 number up or down")
       elif difference>5 and difference < 10:
              print("you are little far from the vlaue i.e around 10 number up or down")
       
       else :
              print("you are far from the value")
       b=input("enter 'pass ' to show the lucky number or any key to continue: ")
       if b.lower() == "pass":
              # print(f"the lucky number is {generated_number}") :-f allows to insert variable in string using {}
              print("the lucky number is",generated_number)
              break  
lucky_number()

