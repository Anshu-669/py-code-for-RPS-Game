import random
print("Welcome to the 'Rock' 'Papper' 'Scissor' Game")
print(f'"R" for Rock, "P" for Paper, "S" for Scissors, "E" for exit')
p=input("Press S to Start and E to exit: ").lower()
user_score = 0
cpu_score = 0
if p=="s":
  while (True):
    Comp = random.choice(["r", "p", "s"])
    user=input('''enter your choice : ' ''').lower()
    if user=="r" and Comp=="p":
        cpu_score+=1
    elif user == "p" and Comp == "s":
        cpu_score += 1
    elif user == "s" and Comp == "r":
        cpu_score += 1
    elif user == "p" and Comp == "r":
         user_score+=1
    elif user == "s" and Comp == "p":
        user_score += 1
    elif user == "r" and Comp == "s":
        user_score += 1
    elif user=="e":
        print("Your Score/wins: ",user_score)
        print("Computer Score/wins: ",cpu_score)
        if cpu_score>user_score:
            print("You Lose!")
        elif cpu_score<user_score:
            print("You Win!")
        else:
            print("it was close you made the game tie!")
        break
    else:
        print("else try again")
elif p=="e":
    print("Jab khelna hi nhi tha to download kyu kari....")


