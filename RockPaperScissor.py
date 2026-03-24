import random

def game():
    choices = ["rock", "paper", "scissor"]
    
    user = input("Enter rock/paper/scissor: ").lower()
    comp = random.choice(choices)

    print("Computer:", comp)

    if user == comp:
        print("Draw")
    elif (user == "rock" and comp == "scissor") or \
         (user == "paper" and comp == "rock") or \
         (user == "scissor" and comp == "paper"):
        print("You win!")
    else:
        print("Computer wins!")

    # recursion (repeat game)
    again = input("Play again? (yes/no): ")
    if again == "yes":
        game()

game()