"""
1. input from user(rock,paper, scissors)
2. computer choice(rock,paper, scissors)
3. result print

#logic
Rock and Rock: Draw
Rock and Paper:	Paper wins
Rock and Scissors:	Rock wins
Paper and Rock:	Paper wins
Paper and Paper:	Draw
Paper and Scissors:	Scissors wins
Scissors and Rock:	Rock wins
Scissors and Paper:	Scissors wins
Scissors and Scissors:	Draw

"""

import random
item_lists= ["rock", "paper","scissor"]

while(True):
  user_choice= input("Enter your move: ROCK, PAPER OR SCISSOR= " ).lower()

  if user_choice == 'q':
        print("Game ended")
        break

  if user_choice not in item_lists:
    print("INVALID INPUT! TRY AGAIN")
    continue

  comp_choice= random.choice(item_lists)
  print(f"user choice= {user_choice} Computer choice is= {comp_choice}")

  if (user_choice==comp_choice):
     print("TIE TIE TIE TIE.Both choosed same. TIE TIE TIE TIE")

  elif user_choice=="rock":
     if comp_choice=="paper":
        print("paper wins. computer wins")

     elif comp_choice=="scissor":
        print("rock wins. user wins")


  elif user_choice=="paper":
     if comp_choice=="rock":
        print("paper wins. user wins")

     elif comp_choice=="scissor":
        print("scissor wins. computer wins")

  elif user_choice=="scissor":
      if comp_choice=="paper":
         print("scissor wins. user wins")

      elif comp_choice=="rock":
        print("rock wins. computer wins")  