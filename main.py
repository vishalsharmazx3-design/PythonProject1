import random
'''
Rock = 1
Paper = 2
Scissor = 3
'''

computer = random.choice([1,2,3])

youstr = input("Enter 1 for Rock, 2 For Paper, 3 For Scissor: ")
youDict = {"Rock":1, "Paper":2, "Scissor":3}
reverseDict = {1: "Rock", 2: "Paper", 3: "Scissor"}

you = int(youstr)

print(f"You chose: {reverseDict[you]}")
print(f"Computer chose: {reverseDict[computer]}")
      
if(computer == you):
    print("Result: Draw")

elif(you == 1 and computer == 3) or \
    (you == 2 and computer == 1) or \
    (you == 3 and computer == 2):
   print("Result: You win!")

else:
    print("Result: You lose!")

    
    

