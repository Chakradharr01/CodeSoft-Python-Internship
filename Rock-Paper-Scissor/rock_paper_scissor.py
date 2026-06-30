import random

user_score=0
computer_score=0
draws=0

while True:
    print("\n" + "=" * 40)
    print("ROCK PAPER SCISSORS GAME")
    print("=" * 40)

    print(f"Your Score : {user_score}")
    print(f"Computer Score : {computer_score}")
    print(f"Draws : {draws}")

    print("\n1.Rock")
    print("2.Paper")
    print("3.Scissors")
    print("4.Exit")

    choice=input("\nEnter your choice: ")

    if choice=="4":
        print("\nThank you for playing")
        break
    
    if choice=="1":
        user_choice="Rock"
    elif choice=="2":
        user_choice="Paper"
    elif choice=="3":
        user_choice=="Scissors"
    else:
        print("Invalid choice.Please try again.")
        continue
    computer_choice=random.choice(
        ["Rock","Paper","Scissors"]
    )

    print(f"\nYour choose : {user_choice}")
    print(f"Computer choose : {computer_choice}")

    if user_choice==computer_choice:
        print("\nIt's a Draw")
        draws+=1
    elif (
        (user_choice=="Rock" and computer_choice=="Scissors")
        or
        (user_choice=="Paper" and computer_choice=="Rock")
        or
        (user_choice=="Scissors" and computer_choice=="Paper")
    ):
        print("\nCongratulations! You win")
        user_score+=1
    else:
        print("\nComputer Wins")
        computer_score+=1