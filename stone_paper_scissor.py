import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

image = [rock,paper,scissors]
cnt = 0
player, computer,draw = 0,0,0
while cnt < 5:
    user_choice = int(input("If you want to select rock then 0 ,paper 1, scissor 2 :"))
    print(image[user_choice])

    computer_choice = random.randint(0,2)
    print(image[computer_choice])

    if user_choice == 3 or computer_choice == 3:
        print("You enter invalid option")
    elif user_choice == 0 and computer_choice == 2:
        player += 1
        print("You win!")
    elif computer_choice == 0 and user_choice == 2:
        computer += 1
        print("You Lose!")
    elif user_choice > computer_choice:
        player += 1
        print("You Win!")
    elif computer_choice > user_choice:
        computer += 1
        print("You Lose!")
    elif user_choice == computer_choice:
        draw += 1
        print("Draw!")
    cnt += 1

if player == computer:
    print("Draw Match!!")

if player > computer:
    print(f"""
    Player: {player}
    Computer: {computer}
    Draw: {draw}
    Player Wins!!
    """)
else:
    print(f"""
    Player: {player}
    Computer: {computer}
    Draw: {draw}
    Computer Wins!!
    """)