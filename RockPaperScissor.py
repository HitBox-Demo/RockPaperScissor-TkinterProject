import random

print("Let\'s play RockPaperScissor, Shall we?")

def play():
    #Error catch for MissInput
    choices = ['rock','paper','scissor']
    while True:
        user = input("\n Your Choice is : ").lower()
        if user in choices:
            break
        else:
            print("Come on now, we playing rock, paper, scissor here, not wordie. Try again!")

    computer = random.choice(choices)
    #potential outcomes
    if user == computer:
        print(f"\nYou chose {user}, I chose : {computer}.\n")
        return 'It\'s a tie'
    #'r' for rock,'p' for paper,'s' for scissors
    #r > s, s > p, p > r
    if is_Win(user, computer):
        print(f"\nYou chose {user}, I chose : {computer}.\n")
        return 'Congrats, You won!'
    #if is_Win(computer, user):
    print(f"\nYou chose {user}, I chose : {computer}.\n")
    return 'Sorry, You lost!'

#condition to Win
def is_Win(player, opponent):
    #is player win
    #r > s, s > p, p > r
    if (player == 'rock' and opponent == 'scissor') or (player == 'scissor' and opponent == 'paper') or (player == 'paper' and opponent == 'rock'):
        return True

#loops, game repeater
while True:
    print(play())
    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for Playing")
        break
    
