import random
random.randint(2,6)
boy_name=input("enter the boy name: ")
girl_name=input("enter the girl name: ")
love_score=random.randint(1,100)
if love_score>1 and love_score<35:
    print("bad luck")
elif love_score>35 and love_score<75:
    print("you can try")
else:
    print("true love")
print("thankyou for playing")