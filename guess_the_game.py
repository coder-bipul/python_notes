# import random
# def lucky_number():
#     generated_number= (random.randint(0,50))
    
#     while True:
#        try:
#               a=int(input("enter your number from 0 to 50 : "))
#               if  a<0 or a>50:
#                      print("enter in the range of 0 to 50")
#                      continue
       
#        except ValueError:
#               print("invalid input enter integer value") 
#               continue  
#        difference= abs(a-generated_number) #makes negative values positive
       
#        if  a==generated_number:
#               print("congrats you got your lucky number")
#               break
#        elif difference<=5:
#               print("you are colse to the value i.e around 5 number up or down")
#        elif difference>5 and difference < 10:
#               print("you are little far from the vlaue i.e around 10 number up or down")
       
#        else :
#               print("you are far from the value")
       
#        b=input("enter <pass> to quit: ")
                            
              
#        if b.lower() == "pass":
#               print(f"the lucky number is {generated_number}") #:-f allows to insert variable in string using {}
#               break
       
      
             
                     
# lucky_number()
    
       
       
      
              

import random

computer_number=random.randint(0,50)

count=0
a=6
while count<a:
       user_number=int(input("enter your number: "))

       if user_number<computer_number:
              print("guess high")
       elif user_number>computer_number:
              print("guess low")
       else:
              print("you guess correctly")
              break
       count+=1
       print(f"{a-count} attempts left")
print(f"The generated code is:{computer_number}")
