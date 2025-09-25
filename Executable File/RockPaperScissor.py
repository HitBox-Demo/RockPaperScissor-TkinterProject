import tkinter as tk
import random

class RPSGameGUI:
    def __init__(self, root, rounds=5):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("420x380")
        self.root.configure(bg="#f0f0f0")
        self.rounds = rounds
        self.reset_scores()

        self.setup_widgets()

    def reset_scores(self):
        self.user_score = 0
        self.comp_score = 0
        self.comp_choice = ""
        self.result_text = ""

    def setup_widgets(self):
        # Title
        self.title_label = tk.Label(self.root, text="Rock Paper Scissors", font=("Arial", 20, "bold"), bg="#f0f0f0")
        self.title_label.pack(pady=10)

        # Score
        self.score_label = tk.Label(self.root, text="You: 0  |  Computer: 0", font=("Arial", 14), bg="#f0f0f0")
        self.score_label.pack(pady=5)

        # Computer choice
        self.comp_label = tk.Label(self.root, text="Computer chose: -", font=("Arial", 13), bg="#f0f0f0")
        self.comp_label.pack(pady=5)

        # Result message
        self.result_label = tk.Label(self.root, text="Make your move!", font=("Arial", 15), fg="black", bg="#f0f0f0")
        self.result_label.pack(pady=10)

        # Buttons Frame
        button_frame = tk.Frame(self.root, bg="#f0f0f0")
        button_frame.pack(pady=15)

        self.choice_buttons = []

        for i, choice in enumerate(["rock", "paper", "scissor"]):
            btn = tk.Button(button_frame, text=choice.capitalize(), font=("Arial", 12), width=10,
                            bg="#4caf50", fg="white", activebackground="#45a049",
                            command=lambda c=choice: self.play_round(c))
            btn.grid(row=0, column=i, padx=10)
            self.choice_buttons.append(btn)

        # Reset button
        self.reset_button = tk.Button(self.root, text="Reset Game", font=("Arial", 11),
                                      bg="#555", fg="white", command=self.reset_game)
        self.reset_button.pack(pady=10)

    def play_round(self, user_choice):
        comp_choice = random.choice(["rock", "paper", "scissor"])
        self.comp_label.config(text=f"Computer chose: {comp_choice.capitalize()}")

        result = self.decide_winner(user_choice, comp_choice)

        if result == "tie":
            self.result_label.config(text="It's a tie!", fg="gray")
        elif result == "user":
            self.user_score += 1
            self.result_label.config(text="You win this round!", fg="green")
        else:
            self.comp_score += 1
            self.result_label.config(text="Computer wins this round!", fg="red")

        self.score_label.config(text=f"You: {self.user_score}  |  Computer: {self.comp_score}")
        self.check_game_over()

    def decide_winner(self, user, comp):
        if user == comp:
            return "tie"
        elif (user == "rock" and comp == "scissor") or \
             (user == "scissor" and comp == "paper") or \
             (user == "paper" and comp == "rock"):
            return "user"
        else:
            return "computer"

    def check_game_over(self):
        if self.user_score == self.rounds:
            self.result_label.config(text="🎉 You win the game!", fg="blue")
            self.disable_buttons()
        elif self.comp_score == self.rounds:
            self.result_label.config(text="💻 Computer wins the game!", fg="darkred")
            self.disable_buttons()

    def disable_buttons(self):
        for btn in self.choice_buttons:
            btn.config(state="disabled", bg="#bbb")

    def reset_game(self):
        self.reset_scores()
        self.result_label.config(text="Make your move!", fg="black")
        self.score_label.config(text="You: 0  |  Computer: 0")
        self.comp_label.config(text="Computer chose: -")
        for btn in self.choice_buttons:
            btn.config(state="normal", bg="#4caf50")


# Run app
if __name__ == "__main__":
    root = tk.Tk()
    app = RPSGameGUI(root, rounds=5)
    root.mainloop()
