# oregon_trail

import time
import random

def play_game():
    print("THE OREGON TRAIL")
    
    time.sleep(3)
    

    while True:
        print("PRESS Y TO CONTINUE, N TO QUIT")
        choice = input("  ")
        if choice == ("Y") or choice == ("y"):
            time.sleep(1)
        if choice == ("N") or choice == ("n"):
            print("DEATH IS IMMINENT.")
            time.sleep(3)
            break
        
        roll = random.randint(1, 5)
            
        if roll == 3:
            print("Your wheel broke. Press Y to fix.")
            choice = input("    ")
            if choice == "Y" or choice == "y":
                wheel = random.randint(1, 2)
                if wheel == 2:
                    print("Fix successful.")
                else:
                    print("Fix unsuccessful. You are stranded.")
                    break
        

        if roll == 4:
            print("You come across a stream. Press Y to ford.")
            choice = input("    ")
            if choice == "Y" or choice == "y":
                stream = random.randint(1, 2)
                if stream == 1:
                    print("The stream was too deep and you drowned.")
                    time.sleep(1)
                    break
                if stream == 2:
                    print("You forded the stream successfully.")
         
                    
    
        if roll == 5:
            print("You caught Dysentary. Press Y to attempt to cure it.")
            choice = input("   ")
            if choice == "Y" or choice == "y":
                dysentary = random.randint(1, 2)
                if dysentary == (1):
                    print("You died.")
                    break
                if dysentary == (2):
                    print("You successfully cured the disease.")
         
                    

        if roll == 2:
            print("A deer is visible. Press Y to try and shoot it.")
            choice = input("     ")
            gunshot = random.randint(1, 2)
            if choice == "Y" or choice == "y":
                if gunshot == (1):
                    print("The recoil sends the gun aiming at your head, startling you causing you to pull the trigger. You died.")
                    break
                if gunshot == (2):
                    print("You got the deer successfully.")
        
                    


        if roll == 1:
            print("One day has passed.")
            time.sleep(3)
            continue
                
                
        
play_game()