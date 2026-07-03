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

# game_images = [rock, paper, scissors]
# user_choice = int(input("Enter your choice? Type 0 for rock, 1 for paper, or 2 for scissors).\n"))
# if user_choice >= 0 and user_choice <= 2:
#     print(game_images[user_choice])
# computer_choice = random.randint(0,2)
# print("Computer chose:")
# print(game_images[computer_choice])
#
#
# if user_choice >= 3 or user_choice < 0:
#     print("You typed and invalid number. You lose!")
# elif user_choice == 0 and computer_choice == 2:
#     print("You win!")
# elif computer_choice == 0 and user_choice == 2:
#     print("You lose!")
# elif computer_choice > user_choice:
#     print("You lose!")
# elif user_choice > computer_choice:
#     print("You win!")
# elif computer_choice == user_choice:
#     print("It's a draw!")




# rock_paper_scissors = [rock, scissors, paper]
# print(random.choice(rock_paper_scissors))
#
# random_index = random.randint(1, 3)
# print(rock_paper_scissors[random_index])
