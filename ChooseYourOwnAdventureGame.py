
# Importing necessary modules 

import sys, string, time, os, random 

# Running the program
def playGame():
    introduction="""Hello! Welcome to the Choose Your Own Adventure game.
    In this game, you will be presented with a series of choices that will determine the outcome of your adventure. Choose wisely, as your decisions will lead to different paths and endings. Good luck! 
    """
    print(introduction)

    #The base for defining random outcomes 1=fail, 2=success, 3=complete success
    randomRoll=[1,2,3]

    #Tags for defining player classes
    
    Mage=False
    Warrior=False
    Rogue=False
    Unarmed=False

    #Tag for defining if player finds their gear or not
    gear=False
   
    #Tag for defining if player alerts the guards or not
    #Only Mage and Warrior can alert the guards
    #Warrior will always alert the guards when attempting the chest
    guardAlert=False
    
    
    stillPlaying = True
    while stillPlaying:
        userInput = input("Do you accept the challenge? (yes/no): ").strip().lower()
        if userInput == 'no':
            stillPlaying = False
            print("Thank you for playing! Goodbye!")
            return 0
        else:
            print("Great! Let's start the adventure!\n\n")
            os.system("cls")
            stillPlaying = True

           

            while True:
                print("You wake up in a dark and empty room. There is a door to your left and a small window to your right.\nYour equipment is missing and you have no idea how you got here.\nWhat do you do?")
                choice1=input("Type 'door' to go through the door or 'window' to look through the window: ").strip().lower()
                if choice1 == 'window':
                     os.system("cls")
                     print("\nIt is dark outside but you make out a way out in the far wall.\nHowever, the window is too small to fit through and the bars too sturdy to break.\nYou turn back and head through the door. "
                            "\nYou open the door and find yourself in a long hallway.\nThere is an open doorway to your right\n\n")
                     break
                if choice1 == 'door':
                     os.system("cls")
                     print("\nYou open the door and find yourself in a long hallway.\nThere is an open doorway to your right\n\n")
                     break
                else:
                     print("\nYou typed something wrong! \n\n")
            
            #This choice is to determine player class.
            
            while True:
                choice2 = input("Type 'right' to go through the open doorway or 'forward' to go down the hallway: \n\n").strip().lower()
                #This section sets the player class based on the player's choice.
                if choice2 == 'right':
                    os.system("cls")
                    while True:
                        print("\nYou enter the room and find a table with a staff, a sword, and a dagger on it. \nWhich one do you pick up? \n\n")
                        playerClass=input("Type 'staff' to pick Mage class, 'sword' to pick Warrior class, or 'dagger' to pick Rogue class: ").strip().lower()
                        if playerClass=='staff':
                            playerClass=Mage=True; playerClass=Warrior=False; playerClass=Rogue=False; playerClass=Unarmed=False
                            os.system("cls")
                            print("\nYou have chosen the Mage class. You are wise and intelligent, able to channel powerful spells.\n\n")
                            break
                        if playerClass=='sword':
                            playerClass=Warrior=True; playerClass=Mage=False; playerClass=Rogue=False; playerClass=Unarmed=False
                            os.system("cls")
                            print("\nYou have chosen the Warrior class. You are strong and brave, excelling in close combat with your sword.\n\n")
                            break
                        if playerClass=='dagger':
                            os.system("cls")
                            playerClass=Rogue=True; playerClass=Mage=False; playerClass=Warrior=False; playerClass=Unarmed=False
                            print("\nYou have chosen the Rogue class. You are stealthy and agile, using your dagger to strike from the shadows.\n\n")
                            break
                        else:
                            print("\nYou typed something wrong! \n\n")
                    print("You exit the room and head down the hallway.\nYou reach a junction.\nOne path goes left and the other goes right\n\n")
                    break
                #This section sets the player class to Unarmed if they choose to go forward.
                if choice2 == 'forward':
                    os.system("cls")
                    print("\nYou move forward and reach a junction.\nOne path goes left and the other goes right\n\n")
                    playerClass=Unarmed=True; playerClass=Mage=False; playerClass=Warrior=False; playerClass=Rogue=False
                    break
                else:
                    print("\nYou typed something wrong! \n\n")

            print("To the left the hallway stretches into darkness.\nTo the right you see light and hear faint sounds of movement and what could be voices.\nWhat do you do?")
            
            while True:
                choice3=input("Type 'left' to go left or 'right' to go right: \n\n").strip().lower()
        
                #This section sets up the player's choices based on random outcomes.
                if choice3=='left':
                    os.system("cls")
                    print("\nYou move down the dark corridor with your hand on the wall.\n Your eyes eventually adjust to the darkness just enough to make out that the corridor leads to a dead end."
                            "\nThe corridor is not empty however. \nYou spot a chest that appears to be locked with a large padlock.")
                    print("What would you like to do?\n\n")
                    if Mage==True:
                        while True:
                            choice3a=input("You can type 'spell' to attempt to cast a spell that unlocks the padlock or type 'back' to turn back. \n\n").strip().lower()
                            if choice3a == 'spell':
                                #Random outcome for class ability success
                                mageSpellUnlock=random.choice(randomRoll)
                                if mageSpellUnlock==1:
                                    guardAlert=True
                                    gear=False
                                    os.system("cls")
                                    print("\nYou are unable to focus and your magic flares brightly in the darkness.\nYou cluch your staff and look back, waiting for the sounds of your jailers."
                                    "\nAfter you steady your breathing and still your wildly beating heart you realise that no one must have noticed, yet.\n You steel yourself and turn back leaving the untouched chest behind you.\n\n")
                                    break
                                if mageSpellUnlock==2:
                                    guardAlert=False
                                    gear=True
                                    os.system("cls")
                                    print("\nYour focus wavers, but you manage to catch yourself and concentrate on the lock.\nWith a click the lock springs open and you step in opening the lid of the chest.\n"
                                            "Inside you find the rest of your belongings and quickly put them on before heading back to the junction.\n\n")
                                    break
                                if mageSpellUnlock==3:
                                    guardAlert=False
                                    gear=True
                                    os.system("cls")
                                    print("\nYour will is iron strong. Without a sound the lock disintegrates within seconds allowing you to open the chest. Maybe that was a bit much, don't you think?\n"
                                            "Inside you find the rest of your belongings and quickly put them on before heading back to the junction.\n\n")
                                    break
                            if choice3a=='back':
                                guardAlert=False
                                gear=False
                                os.system("cls")
                                print("\nYou decide to leave the chest behind and head back to the junction.\n\n")
                                break
                            else:
                                print("\nYou typed something wrong! \n\n")
                    if Warrior==True:
                        while True:
                            choice3b=input("You can type 'break' to attempt to break the padlock with brute strength or type 'back' to turn back. \n\n").strip().lower()
                            if choice3b == 'break':
                                #Random outcome for class ability success
                                warriorBreakUnlock=random.choice(randomRoll)
                                if warriorBreakUnlock==1:
                                    guardAlert=True
                                    gear=False
                                    os.system("cls")
                                    print("\nYou take a deep breath and use the pommel of your sword to hit the padlock with all your might.\nYour aim was off, your hand smashes into the lock instead of the pommel of your sword hilt.\nYou let out a yelp and drop your sword "
                                            "clutching your hand in pain.\nRealising that you might have attracted attention you pick up your sword and decide to leave the chest behind and head back to the junction.\n\n")
                                    break
                                if warriorBreakUnlock==2:
                                    guardAlert=True
                                    gear=True
                                    os.system("cls")
                                    print("\nYou take a deep breath and use the pommel of your sword to hit the padlock with all your might and the lock shatters, sending pieces flying.\n"
                                            "You step in opening the lid of the chest.\nInside you find the rest of your belongings and quickly put them on before heading back to the junction.\n\n")
                                    break
                                if warriorBreakUnlock==3:
                                    guardAlert=True
                                    gear=True
                                    os.system("cls")
                                    print("\nYou take a deep breath and use the pommel of your sword to hit the padlock with all your might.\nThe lock springs open with a click almost softer than the noise of the blow.\n"
                                            "You step in opening the lid of the chest.\nInside you find the rest of your belongings and quickly put them on before heading back to the junction.\n\n")
                                    break
                            if choice3b=='back':
                                guardAlert=False
                                gear=False
                                os.system("cls")
                                print("\nYou decide to leave the chest behind and head back to the junction.\n\n")
                                break
                            else:
                                print("\nYou typed something wrong! \n\n")
                    if Rogue==True:
                        while True:
                            choice3c=input("You can type 'pick' to attempt to pick the padlock with your dagger or type 'back' to turn back. \n\n").strip().lower()
                            if choice3c == 'pick':
                                #Random outcome for class ability success
                                roguePickUnlock=random.choice(randomRoll)
                                if roguePickUnlock==1:
                                    guardAlert=False
                                    gear=False
                                    os.system("cls")
                                    print("\nYou kneel down and try to pick the lock with your dagger.\nYour hands are shaking and you fumble with the lock, breaking the mechanisms of the lock in the process.\n"
                                            "Hearing footsteps you quickly get up and decide to leave the chest behind and head back to the junction.\n\n")
                                    break
                                if roguePickUnlock==2:
                                    guardAlert=False
                                    gear=True
                                    os.system("cls")
                                    print("\nYou kneel down and try to pick the lock with your dagger.\nAfter a few tense moments you hear a click and the lock springs open.\n"
                                            "You step in opening the lid of the chest.\nInside you find the rest of your belongings and quickly put them on before heading back to the junction.\n\n")
                                    break
                                if roguePickUnlock==3:
                                    guardAlert=False
                                    gear=True
                                    os.system("cls")
                                    print("\nYou kneel down and try to pick the lock with your dagger.\nWith practiced ease you quickly pick the lock and it springs open with a soft click.\n"
                                            "You step in opening the lid of the chest.\nInside you find the rest of your belongings and quickly put them on before heading back to the junction.\n\n")
                                    break
                            if choice3c=='back':
                                os.system("cls")
                                print("\nYou decide to leave the chest behind and head back to the junction.\n\n")
                                break
                            else:
                                print("\nYou typed something wrong! \n\n")
                    if Unarmed==True:
                        guardAlert=False
                        gear=False
                        os.system("cls")
                        print("You have no tools or weapons to open the chest with.\nYou decide to leave the chest behind and head back to the junction.\n\n")

                    print("You return to the junction.\nThe sounds from the right are quiet, steeling yourself you move forward and round the corner into the light.\n\n")
                    break
                if choice3=='right':
                    guardAlert=False
                    gear=False
                    os.system("cls")
                    print("The further you move right the voices stop just before you round the corner into the light.\n\n")
                    break
                else:
                    print("\nYou typed something wrong! \n\n")
        
            #This is the combat section.
       
            if guardAlert==True:
                print("As you round the corner you are immediately spotted by the two waiting guards.\nThey move forward and attempt to grab you.\nWhat do you do?\n\n")
                if Mage==True:
                    while True:
                        choice4a=input("Type 'spell' to attempt to cast a spell to defend yourself or type 'surrender' to give up: \n\n").strip().lower()
                        if choice4a=='spell':
                            #Random outcome for class ability success
                            mageSpellDefend=random.choice(randomRoll)
                            if mageSpellDefend==1:
                                os.system("cls")
                                print("\nYou try to cast a spell but your magic flares weakly and fizzles out.\nThe guards grab you and drag you away, back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                break
                            if mageSpellDefend==2:
                                os.system("cls")
                                print("\nYou manage to cast a weak spell that pushes one of the guards back.\nThe other guard attempts to slash at you with their sword and you barely block with your staff.\nAs the blade bites deep into the wood and the second guard "
                                        "gets back up you manage to cast a spell that knocks both of them unconscious.\n You catch your breath before you move past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                break
                            if mageSpellDefend==3:
                                os.system("cls")
                                print("\nYou cast a powerful spell that knocks both guards unconscious.\nYou quickly move past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                break
                        if choice4a=='surrender':
                            os.system("cls")
                            print("\nYou decide to surrender.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                            break
                        else:
                            print("\nYou typed something wrong! \n\n")
                if Warrior==True:
                    while True:
                        choice4b=input("Type 'attack' to attempt to attack the guards or type 'surrender' to give up: \n\n").strip().lower()
                        if choice4b=='attack':
                            #Random outcome for class ability success
                            warriorAttack=random.choice(randomRoll)
                            if gear==False:
                                if warriorAttack==1:
                                    os.system("cls")
                                    print("You lunge at the guard on your right who deftly parries your blade as the guard on the left steps in and hits you square in the nose.\n You are disarmed and dragged away, back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                    break
                                if warriorAttack==2:
                                    os.system("cls")
                                    print("You feint to the right and then move left stabbing the left guard in the stomach. Unfortunately our blade gets stuck in his armour as he twists away and you barely manage to pull it loose as the second guard slashes at you with a snarl of rage.\n"
                                            "You barely dodge and he manages to cut you across your back, you yell out in pain but practice makes you turn and meet his next wild strikes again and again.\n"
                                            "The pain in your back is overwhelming, but you manage to catch him off guard and drive home your sword.\nYou catch your breath and tend to your wounds as best you can before moving past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                                if warriorAttack==3:
                                    os.system("cls")
                                    print("You smile as you step forward and raise your blade. This is a regular Tuesday for you. You easily parry the first lunge at you while managing to "
                                            "turn the guard towards his companion making them collide.\n You bring your blade up quickly and drive it all the way through both of them.\n"
                                            "After cleaning your blade and catching your breath you move past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                                else:
                                    print("\nYou typed something wrong! \n\n")
                            if gear==True:
                                if warriorAttack==1:
                                    os.system("cls")
                                    print("You lunge at the guard on your right who deftly parries your blade as the guard on the left steps in attempting to stab you, you raise your shield and take the lunge square almost knocking you back. "
                                            "\nYou jump back into the corridor attempting to stop them from flanking you.\n The guards move in quickly and you have time to raise your shield before their tandem attacks land."
                                            "\nYou kick and connect with something that causes a guard to yelp, taking advantage you stab over your shield and feel the blade dig into something.\n"
                                            "As you push forward you trip and land on one of the guards who starts hitting you, your sword flies out of your reach and the shield strapped to your arm makes it hard "
                                            "to fight back, but evenentually you manage to get the better of the guard and beat him unconcious with your shield.\n"
                                            "You get up and check yourself for injuries before moving past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                                if warriorAttack==2:
                                    os.system("cls")
                                    print("You feint to the right and bash the right guard with your shield sending him sprawling, you quickly catch the second guard's attack and turn your shield allwing you to skewer him easily."
                                            "\nYou move forward and stab the fallen guard before he can get up, then move further into the room to find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                                if warriorAttack==3:
                                    os.system("cls")
                                    print("You lazily block the feeble attacks with your shield until you get bored and end the lives of the guards with quick swings of your sword. Yawning you move past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                        if choice4b=='surrender':
                            os.system("cls")
                            print("\nYou decide to surrender.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                            break
                        else:
                            print("\nYou typed something wrong! \n\n")
            if guardAlert==False:
                print("As you round the corner you see two guards with their backs to you.\n One is leaning against the wall ahead of you and the other is sitting at a table\nWhat do you do?")
                if gear==False:
                    if Mage==True:
                        while True:
                            choice4c=input("Type 'spell' to attempt to cast a spell to deal with the guards or type 'surrender' to give up: \n\n").strip().lower()
                            if choice4c=='spell':
                                mageSpellAttack=random.choice(randomRoll)
                                if mageSpellAttack==1:
                                    os.system("cls")
                                    print("You take too long casting your spell. The guard closest to you turns and yells at his colleague.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                    break
                                if mageSpellAttack==2:
                                    os.system("cls")
                                    print("You cast a sleeping spell on the guard closest to you, but the sound of him falling over alerts the other guard who jumps up and charges at you.\n"
                                            "You manage to cast another spell to knock him unconcious before he gets close to you.\nYou quickly move past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                                if mageSpellAttack==3:
                                    os.system("cls")
                                    print("With ease you cast a spell to make both guards fall into a deep untroubled sleep.\nYou quickly move past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                            if choice4c=='surrender':
                                os.system("cls")
                                print("\nYou decide to surrender.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                break
                            else:
                                print("\nYou typed something wrong! \n\n")
                    if Warrior==True:
                        while True:
                            choice4d=input("Type 'attack' to attempt to attack the guards or type 'surrender' to give up: \n\n").strip().lower()
                            if choice4d=='attack':
                                warriorAttack=random.choice(randomRoll)
                                if warriorAttack==1:
                                    os.system("cls")
                                    print("You charge loudly at the guard who jumps around and deftly parries your blade as the second guard runs up and hits you square in the nose.\n You are disarmed and dragged away, back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                    break
                                if warriorAttack==2:
                                    os.system("cls")
                                    print("You move up behind the first guard and impale him with your sword. Unfortunately your blade gets stuck in his armour as he twists away and you barely manage to pull it loose as the second guard shows up and slashes at you with a snarl of rage.\n"
                                            "You barely dodge and he manages to cut you across your back, you yell out in pain, but instinct makes you turn and meet his next wild strikes again and again.\n"
                                            "The pain in your back is overwhelming, but you manage to catch him off guard and drive home your sword.\nYou catch your breath and tend to your wounds as best you can before moving past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                                if warriorAttack==3:
                                    os.system("cls")
                                    print("You smile as you step forward and raise your blade. This is a regular Wednesday for you. You easily lop off the head of the first guard as you walk past"
                                            ".\n As the second guard gets up to charge at you you quickly strike out and cut him down.\n"
                                            "After cleaning your blade find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                                if choice4d=='surrender':
                                    os.system("cls")
                                    print("\nYou decide to surrender.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                    break
                            else:
                                print("\nYou typed something wrong! \n\n")
                    if Rogue==True:
                        while True:
                            choice4e=input("Type 'attack' to attept to sneak attack the guards, or type 'surrender' to give up: \n\n").strip().lower()
                            if choice4e=='attack':
                                rogueSneakAttack=random.choice(randomRoll)
                                if rogueSneakAttack==1:
                                    os.system("cls")
                                    print("You sneak forward, but still being disoriented after waking up so soon you trip over your own feet and fall face down.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                    break
                                if rogueSneakAttack==2:
                                    os.system("cls")
                                    print("You sneak forward and slit the throat of the first guard.\n Unfortunately you can't keep a grip on the big guard and he topples over alerting his colleague who jumps up and rushes you\n"
                                            "You manage to dodge around his attack and stab him through the gaps in his armour eventually bringing him down.\n You loot the bodies and the room before finding an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                                if rogueSneakAttack==3:
                                    os.system("cls")
                                    print("You easily slip behind the first guard, slit his throat, and loot his body before quietly setting his body down.\n You move on the second guard and easily do the same before looting the rest of the room and finding an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                            if choice4e=='surrender':
                                os.system("cls")
                                ("You decide to surrender.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                break
                            else:
                                print("\nYou typed something wrong! \n\n")
                    if Unarmed==True:
                        while True:
                            choice4f=input("Type 'attack' to attept to attack the guards, or type 'surrender' to give up: \n\n").strip().lower()
                            if choice4f=='attack':
                                unarmedAttack=random.choice(randomRoll)
                                if unarmedAttack==1:
                                    os.system("cls")
                                    print("You move forward to try and attack the guard, but still being disoriented after waking up so soon you trip over your own feet and fall face down.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                    break
                                if unarmedAttack==2:
                                    os.system("cls")
                                    print("You grab the first guard's head and smash it repeatedly against the wall until he goes limp, you push the body towards the oncoming second guard who goes down with the unexpected weight."
                                            "\nYou quickly jump on top of the pile and smash the second guard's head against the floor until he stops moving."
                                            "\nYou get up and check yourself for injuries before moving past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n\n")
                                    break
                                if unarmedAttack==3:
                                    os.system("cls")
                                    print("You take a breath, centering yourself.\n You quickly move to the first guard, gripping his neck and pinching the nerve points through his armour."
                                            "\nYou move on the second guard before the first has fallen. Gathering your energy into your palm you strike out and send the second one into the far wall."
                                            "You dust your hands off and find the exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                            if choice4f=='surrender':
                                os.system("cls")
                                print("You decide to surrender.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                break
                            else:
                                print("\nYou typed something wrong! \n\n")
                if gear==True:
                    if Mage==True:
                        while True:
                            choice4g=input("Type 'spell' to attempt to cast a spell to deal with the guards or type 'surrender' to give up: \n\n").strip().lower()
                            if choice4g=='spell':
                                os.system("cls")
                                print("Using the focus stone in your amulet you easily cast a spell to make both guards fall into a deep untroubled sleep.\nYou quickly move past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                break
                            if choice4g=='surrender':
                                os.system("cls")
                                ("You decide to surrender.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                break
                            else:
                                print("\nYou typed something wrong! \n\n")
                    if Rogue==True:
                        while True:
                            choice4h=input("Type 'attack' to attempt to cast a spell to deal with the guards or type 'surrender' to give up: \n\n").strip().lower()
                            if choice4h=='attack':
                                rogueSneakAttack=random.choice(randomRoll)
                                if rogueSneakAttack==1:
                                    os.system("cls")
                                    print("You sneak forward, but still being disoriented after waking up so soon you trip over your own feet and fall face down.\nBefore the guards can grab you you smash a smoke bomb on the floor and quickly move past them and find an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n.\n\n")
                                    break
                                if rogueSneakAttack==2:
                                    os.system("cls")
                                    print("You sneak forward and slit the throat of the first guard.\n Unfortunately you can't keep a grip on the big guard and he topples over alerting his colleague who jumps up and rushes you\n"
                                            "You quickly palm a throwing knife and expertly throw it at the guard bringing him down easily.\n You loot the bodies and the room before finding an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                                if rogueSneakAttack==3:
                                    os.system("cls")
                                    print("You easily slip behind the first guard, slit his throat, and loot him after letting him slide quietly to the floor.\n You move on the second guard and easily do the same before looting the rest of the room and finding an exit leading outside.\nYou have escaped! Congratulations on completing your adventure!\n\n")
                                    break
                            if choice4h=='surrender':
                                os.system("cls")
                                ("You decide to surrender.\nThe guards grab you and drag you back to your dark cell.\nIt seems your adventure ends here.\n\n")
                                break
                            else:
                                print("\nYou typed something wrong! \n\n")

        playAgain = input("Do you want to play again? (yes/no) ").strip().lower()
        if playAgain == "no":
            print("Thanks for playing")
            stillPlaying = False
            return 0
playGame()


         