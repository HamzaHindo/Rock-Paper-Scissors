import math
import random
from personal_modules.Game import Game
import sys
import time

def getChoice(choices):
    choice = -1
    while(True):
        try:
            text = """"""
            i = 1
            for choice in choices:
                text += f"{i}] {choice.capitalize()}\n"
                i +=1
            text += "0] Exit \n ===> "
            choice = int(input(text))
            if choices[choice-1]:
                break
            else:
                raise ValueError("In valid Choice")
        except (ValueError, IndexError):
            print("Please Enter a valid Choice!")
    return choice


choice = -1
exit = False
    
choice = getChoice(["New Game"])
if choice == 1 :
    choice = getChoice(["Normal", "Unbeatable", "Cheat"])
else:
    sys.exit()

if choice == 1:
    game = Game(1)
elif choice == 2:
    game = Game(2)
elif  choice == 3:
    game = Game(3)
else:
    sys.exit()


game.print_battle(first_run=True)


while(True):
        choice = getChoice(["Rock", "Paper", "Scissors"])
        if choice == 0:
            sys.exit()
        game.setLeftChoice(choice) 

        game.print_battle(first_run=False) 







