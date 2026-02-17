import random
import time
from unittest import case

while True:
    print("1.start Game")
    print("2.Exit")
    choice = input("Enter your choice: ")
    match choice:
        case "1":
            print("Game starting")
            time.sleep(2)
            print("Game is Run")
            pc_guss=random.randint(1,100)
            count=0
            while True:
                human_guss=int(input("Enter your human_guss: "))
                count+=1
                if human_guss > pc_guss:
                    print("Go Down")
                elif human_guss < pc_guss:
                    print("Go Up")
                else:
                    print("You Win 🎁✨")
                    break
        case "2":
            print("Exit  from game".title().center(80, "-"))
            break