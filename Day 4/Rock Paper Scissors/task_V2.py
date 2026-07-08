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

user_choice = input("What do you choose? Rock, Paper, or Scissors: \n").lower().strip()
user_IntValue = ["rock", "paper", "scissors"].index(user_choice)

computer_IntValue = random.randint(0,2)

computer_choice = ["rock", "paper", "scissors"][computer_IntValue]
print(computer_choice)

print(rock_paper_scissors[user_IntValue])
print(rock_paper_scissors[computer_IntValue])

if (user_IntValue - computer_IntValue) % 3 == 1:
    print ("You win!")
elif (user_IntValue - computer_IntValue) % 3 == 2:
    print ("You lose!")
elif (user_IntValue - computer_IntValue) % 3 == 0:
    print ("It's a tie!")