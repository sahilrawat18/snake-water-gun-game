import random
'''
snake = 1 
water = -1
gun = 0

'''  
computer = random.choice([1 , -1 , 0])
playerstr = input("Enter your choice: ")
playerdict = {
    "s": 1,
    "w": -1,
    "g": 0
}
reversedict = {
    1: "snake",
    -1: "water",
    0: "gun"
}
player = playerdict[playerstr]

print(f"player chose {reversedict[player]}\ncomputer chose {reversedict[computer]}")

if(computer == player):
    print("its draw")

else:
    if(computer == 1 and player == -1):
        print("player lose")

    elif(computer == 0 and player == -1):
        print("player win")

    elif(computer ==  -1 and player == 1):
        print(" player win")

    elif(computer == 1 and player == 0):
        print("player win")

    elif(computer == 0 and player == 1):
        print("player lose")

    elif(computer == -1 and player == 0):
        print("player lose")

    else:
        print("something went wrong")

    