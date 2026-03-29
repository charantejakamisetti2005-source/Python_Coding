import random
user_choice=int(input("Enter your choice:type 0 for rock,1 for paper ,2 for scissors."))
if user_choice>=3 or user_choice<0:
    print("You entered an invalid number,You lose.")
else:
    computer_choice=random.randint(0,2)
    print("Computer chose:",computer_choice)
    if user_choice==computer_choice:
        print("Draw")
    elif computer_choice==0 and user_choice==2:
        print("You lose")
    elif user_choice==0 and computer_choice==2:
        print("You win.")
    elif computer_choice>user_choice:
        print("You lose")
    elif user_choice>computer_choice:
        print("You win.")