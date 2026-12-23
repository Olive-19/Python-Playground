'''
We all have played snake, water and gun in our childhood.
If you haven't, google the rules of this game and
Write a Python program capable of playing this game with the user.
'''
# 1 for snake
# -1 for water
# 0 for gun
import random
computer = random.choice([-1, 0, 1])
youstr = input("Enter your choice(s/w/g): ")
youDict = { "s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}
you = youDict[youstr]
print(f"Computer chose: {reverseDict[computer]} ")
print(f"You chose: {reverseDict[you]}")

if(computer == you):
   print("It's a draw")
else:
  if(computer == -1 and you == 1):
   print("You win")
  elif(computer == -1 and you == 0):
   print("You lose")
  elif(computer == 1 and you == -1):
   print("You lose")
  elif(computer == 1 and you == 0):
   print("You win")
  elif(computer == 0 and you == 1):
   print("You lose")
  elif(computer == 0 and you == -1):
   print("You win")
  else:
   print("Something went wrong!")

'''
The above given lines of codes can be replaced by:
if((computer - you == -1) or (computer-you) == 2):
 print("You Lose")
else:
 print("You Win")
'''