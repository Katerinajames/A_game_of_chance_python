import random

print("-----------------------------------------------")
status = ("CONTINUE", "WON", "LOST")

# The following constants represent common rolls of the dice
SNAKE_EYES = 2
TREY = 3
SEVEN = 7
YO_LEVEN = 11
BOX_CARS = 12

gamestatus = status[0]
mypoint = 0

def rolldice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    print(f"Player rolled {die1} + {die2} = {total}\n")
    return total

print("-----------------------------------------------")
r = rolldice()

if r == SEVEN or r == YO_LEVEN:
    gamestatus = status[1]
elif r == SNAKE_EYES or r == TREY or r == BOX_CARS:
    gamestatus = status[2]
else:
    gamestatus = status[0]
    mypoint = r
    print(f"Point is {mypoint}")

print("----------------------------------------")

while gamestatus == status[0]:
    r = rolldice()
    if r == mypoint:
        gamestatus = status[1]
    elif r == SEVEN:
        gamestatus = status[2]

if gamestatus == status[1]:
    print("Player wins")
else:
    print("Player loses")
