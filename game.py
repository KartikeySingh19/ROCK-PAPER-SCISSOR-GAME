import random
print("Welcome to rock-paper-scissors!\n")
print("winning rule:")
print("rock vs paper -> paper wins")
print("rock vs scissors -> rock wins")
print("paper vs scissors -> scissors wins\n")

Choices = ["rock", "paper", "scissors"]

while True:
    print("choose an option:")
    print("1 - rock")
    print("2 - paper")
    print("3 - scissors")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number.\n")
        continue

    while choice < 1 or choice > 3:
        choice = int(input("Please enter a valid choice (1-3): "))

        user_choice = Choices[choice - 1]
        print("\nuser choice is:", user_choice)
        print("now its computer's turn...")

        comp_choice = random.randint(1,3)
        computer_choice = Choices[comp_choice - 1]
        
        print("computer choice is:", computer_choice)
        print(user_choice, "vs", computer_choice)

        if choice == comp_choice:
            print("<== it's a tie! ==>")
        elif(
            (choice == 1 and comp_choice == 3) or
            (choice == 2 and comp_choice == 1) or
            (choice == 3 and comp_choice == 2)
        ):
            print("<== user wins! ==>")
        else:
            print("<== computer wins! ==>")
        while True:
            ans = input("\ndo you want to play again? (y/n:)").lower()
            if ans in ['y','n']:
                break
            print("please enter y or n.")

        if ans == 'n':
            break
        print()

        print("\nthanks for playing")
