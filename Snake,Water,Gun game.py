import random
print("Welcome to the Stone, Paper, Scissors game!")
computer = random.choice([0, 1, 2])
you = input("Enter your choice : ")
youdict = {"stone": 0, "paper": 1, "scissors": 2}
dictyou = {0: "Stone", 1: "paper", 2: "scissors"}
you = you.lower()
youstr = youdict[you]
print(f"You choose {dictyou[youstr]} and Computer choose {dictyou[computer]}")

if (youstr == computer):
    print("Its a Draw")
elif ((youstr == 0 and computer == 2) or (youstr == 1 and computer == 0) or (youstr == 2 and computer == 1)):
    print("You Win")
elif (youstr == 0 and computer == 1) or (youstr == 1 and computer == 2) or (youstr == 2 and computer == 0):
    print("You Lose")
else :
    print("Something went wrong, PLease try again")

print("Thank You for using this game, Hope you enjoyed it")