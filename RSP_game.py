import random
print("Welcome to the scissor,paper,rock game with my bot!")
while True:
    a=input("enter scissor or paper or rock or quit: ").lower()
    if a=="quit":
           print("thanks for playing")
           break
    if a not in (["scissor","paper","rock","quit"]):
            print("invalid entry")
            continue
    b=random.choice(["scissor","paper","rock"]).lower() 
    if (a=="scissor"and b=="paper") or (a=="paper" and b=="rock") or (a== "rock" and b=="scissor"):
            print("congratulation you won")
    elif a==b:
            print("Its draw")
    else:
            print("you loose")
    print(f"computer code: {b}")
