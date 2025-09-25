import random

#Base Class
class Player:
    def __init__(self, name="computer"):
        self.name = name        # player name
        self.score = 0          # Score of the player (initial = 0)
        self.choice = None      # Holds the choice of the player (Rock, Paper, Scissor)

    def make_choose(self):
        #override
        raise NotImplementedError("Subclass must implement abstract method")

# Subclass for the human player
class Human(Player):
    def make_choice(self):
        #Error catch for MissInput
        valid_choices = ['rock','paper','scissor']
        while True:
            choice = input(f"{self.name}: Please Enter your choice (rock/paper/scissor): ").lower()
            if choice in valid_choices:
                self.choice = choice
                return
            else:
                print("Come on now, we playing rock, paper, scissor here, not wordie. Try again!")

# Subclass for the computer player
class Computer(Player):
        def make_choice(self):
            #Computer chooses at random at given options
            self.choice = random.choice(['rock','paper','scissor'])

class Game:
        def __init__(self,rounds=5):
            self.rounds = rounds            #Total number of rounds to win
            self.human = Human("Player 1 - You")       #Create a human player
            self.computer = Computer("Player 2")      #Create computer player

        #condition for wins
        def decide_winner(self, p1, p2):
            if p1.choice == p2.choice:
                return "tie"
            elif (
                (p1.choice == 'rock' and p2.choice == 'scissor') or
                (p1.choice == 'scissor' and p2.choice == 'paper') or
                (p1.choice == 'paper' and p2.choice == 'rock')
            ):
                return p1 #Player 1 Wins
            else:
                return p2 #Player 2 Wins

        def play_round(self):
            self.human.make_choice()        #Human Chooses
            self.computer.make_choice()      #Computer Chooses
            print(f"{self.computer.name}: I have chose : {self.computer.choice}")

            winner = self.decide_winner(self.human, self.computer)

            if winner == "tie":
                print("It's a tie!\n")
            else:
                winner.score += 1 #add 1 point to winner score
                print(f"\n{winner.name} wins this round!\n")

        def play_game(self):
            while True:
                # Reset scores
                self.human.score = 0
                self.computer.score = 0

                #Game introduction
                print("\nWelcome to Rock, Paper, Scissors Game!")
                print(f"First to reach {self.rounds} wins, Win!\n")

                #loops until self.round reach either P1 or P2
                while self.human.score < self.rounds and self.computer.score < self.rounds:
                    self.play_round()
                    #show current score after each round
                    print(f"Score - You: {self.human.score}, Computer: {self.computer.score}\n")

                # Final result
                if self.human.score > self.computer.score:
                    print("🎉 You win the game!")
                else:
                    print("💻 Computer wins the game!")

                # Ask to play again
                again = input("Play again? (yes/no): ").lower()
                if again != "yes":
                    print("👋 Thanks for playing!")
                            
# Run this code only if the script is executed directly
if __name__ == "__main__":
    # Start a game with "best of n" rounds like 5 for example
    game = Game(rounds=5)
    game.play_game()             



