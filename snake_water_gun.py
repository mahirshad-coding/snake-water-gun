import random

player_score = 0
computer_score = 0

for i in range(5):
    print("Round", i + 1)
    choices = ["snake", "water", "gun"]
    result = {
        ("snake", "snake"):"Tie",
        ("snake", "gun"):"You Lose",
        ("snake", "water"):"You Win",
    
        ("water", "water"):"Tie",
        ("water", "gun"):"You Win",
        ("water", "snake"):"You Lose",
    
        ("gun", "gun"):"Tie",
        ("gun", "water"):"You Lose",
        ("gun", "snake"):"You Win"
    }
    player = input("Enter snake, water, or gun: ").lower()
    print("You chose:", player)
    if player not in choices:
        print("Invalid Input")
    else:
        computer = random.choice(choices)
        print("Computer chose :", computer)
        outcome = result[(player, computer)]
        print(outcome)
        if outcome == "You Win":
            player_score += 1
            print("Player's Current Score:", player_score)
        elif outcome == "You Lose":
            computer_score += 1
            print("Computer's Current Score:", computer_score)
print("Final scores:")
print("Player:", player_score)
print("Computer:", computer_score)
if player_score > computer_score:
    print("Congratulations!, You Win")
elif player_score < computer_score:
    print("You Lost!")
elif player_score == computer_score:
    print("It's a Tie!")
    
print("Play Again?")
