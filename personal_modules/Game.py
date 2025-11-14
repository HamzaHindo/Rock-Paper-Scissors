import random
import sys
import os

# ANSI Escape Codes for text coloring
RESET = "\033[0m"   # Resets all colors and styles (CRUCIAL!)
RED = "\033[91m"     # Bright Red Foreground
GREEN = "\033[92m"   # Bright Green Foreground
YELLOW = "\033[93m"  # Bright Yellow Foreground

class Game:
    def __init__(self, gameMode) :
        self.gameMode = gameMode
        self.leftChoice = 0
        self.rightChoice = 0
        self.choices = ["...       " ,"rock      ", "paper     ", "scissors  "]
        self.RULES_WIN = {
            1: 3,
            2: 1,
            3: 2
        }
        self.RULES_LOSE = {
            3: 1,
            1: 2,
            2: 3
        }
    

    def setLeftChoice(self, leftChoice) -> None:
        self.leftChoice = leftChoice
    def setRightChoice(self, rightChoice) -> None:
        self.rightChoice = rightChoice
    def clear_lines(self, num_lines):

        """Moves the cursor up and clears the lines."""
        if os.name == 'nt': # Windows uses a different command
            # This is less reliable on all Windows setups, but a common simple trick
            print('\033[F\033[K' * num_lines, end='')
        else: # Unix/Linux/Mac (ANSI escape codes)
            # Move cursor up N lines ( \033[<N>A ) and clear line ( \r\033[K )
            sys.stdout.write(f"\033[{num_lines}A\r\033[J")
            sys.stdout.flush()
    def print_battle(self, first_run=True):

        if(not first_run):
            if self.gameMode == 1:
                self.setRightChoice(random.randint(1, 3))
            elif self.gameMode == 2:
                self.setRightChoice(self.RULES_LOSE[self.leftChoice])
            elif self.gameMode == 3:
                self.setRightChoice(self.RULES_WIN[self.leftChoice])

        left_choice = self.choices[self.leftChoice]
        right_choice = self.choices[self.rightChoice]

        print(f"""
     You    ||  Computer 
------------||--------------
 {left_choice} || {right_choice}  |
------------||--------------
        """)

        if not first_run:
            for you, computer in self.RULES_LOSE.items():
                if self.leftChoice == you and self.rightChoice == computer:
                    print(RED, "You Lost!", RESET)
                elif self.leftChoice == computer and self.rightChoice==you:
                    print(GREEN, "You Won!", RESET)
                elif self.leftChoice == self.rightChoice:
                    print(YELLOW, "Draw", RESET)
                    break

        print(RESET)

                