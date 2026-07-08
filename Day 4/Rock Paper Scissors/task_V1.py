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

rock_paper_scissors = [rock, paper, scissors]

user_input = input("Enter a choice. Either: rock, paper, or scissors \n")
computer_choice = random.choice(rock_paper_scissors)

if user_input.lower() == "rock":
    user_choice = rock
elif user_input.lower() == "paper":
    user_choice = paper
elif user_input.lower() == "scissors":
    user_choice = scissors

print(user_choice)
print(computer_choice)

if user_choice == "paper" and computer_choice == "rock":
    print("You win!")
elif user_choice == "scissors" and computer_choice == "paper":
    print("You win!")
elif user_choice == "rock" and computer_choice == "scissors":
    print("You win!")
elif user_choice == computer_choice:
    print("It's a draw!")
else:
    print("You lose!")

