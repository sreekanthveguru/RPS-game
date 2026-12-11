import tkinter as tk
from tkinter import messagebox
import random


class RockPaperScissors:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock • Paper • Scissors")
        self.root.geometry("620x560")
        self.root.resizable(False, False)
        self.root.configure(bg="#172033")

        self.player_score = 0
        self.computer_score = 0
        self.choices = ["Rock", "Paper", "Scissors"]

        self.build_gui()
        self.update_score()

    def build_gui(self):
        # Main heading
        title = tk.Label(
            self.root,
            text="ROCK  •  PAPER  •  SCISSORS",
            font=("Arial", 22, "bold"),
            bg="#172033",
            fg="#FFFFFF"
        )
        title.pack(pady=(25, 8))

        subtitle = tk.Label(
            self.root,
            text="Choose your move and play against the computer!",
            font=("Arial", 11),
            bg="#172033",
            fg="#B9C4D8"
        )
        subtitle.pack(pady=(0, 20))

        # Score panel
        score_frame = tk.Frame(self.root, bg="#26334D", padx=25, pady=15)
        score_frame.pack(pady=5)

        self.player_score_label = tk.Label(
            score_frame, text="YOU: 0", font=("Arial", 16, "bold"),
            bg="#26334D", fg="#65D6A6", width=12
        )
        self.player_score_label.grid(row=0, column=0, padx=12)

        self.computer_score_label = tk.Label(
            score_frame, text="COMPUTER: 0", font=("Arial", 16, "bold"),
            bg="#26334D", fg="#FFB86B", width=15
        )
        self.computer_score_label.grid(row=0, column=1, padx=12)

        # Choice buttons
        choice_title = tk.Label(
            self.root, text="MAKE YOUR CHOICE",
            font=("Arial", 12, "bold"), bg="#172033", fg="#FFFFFF"
        )
        choice_title.pack(pady=(25, 12))

        button_frame = tk.Frame(self.root, bg="#172033")
        button_frame.pack()

        button_settings = [
            ("✊  ROCK", "Rock", "#3478F6"),
            ("✋  PAPER", "Paper", "#8B5CF6"),
            ("✌  SCISSORS", "Scissors", "#E0528A")
        ]

        for label, choice, color in button_settings:
            button = tk.Button(
                button_frame,
                text=label,
                command=lambda selected=choice: self.play(selected),
                font=("Arial", 11, "bold"),
                bg=color,
                fg="white",
                activebackground=color,
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                width=13,
                height=2
            )
            button.pack(side="left", padx=7)

        # Round information
        self.choice_label = tk.Label(
            self.root, text="You: —       Computer: —",
            font=("Arial", 12), bg="#172033", fg="#DCE5F5"
        )
        self.choice_label.pack(pady=(28, 10))

        self.result_label = tk.Label(
            self.root, text="Let's play!",
            font=("Arial", 21, "bold"), bg="#172033", fg="#FFFFFF"
        )
        self.result_label.pack(pady=8)

        self.message_label = tk.Label(
            self.root, text="First to make a move gets the first round.",
            font=("Arial", 10), bg="#172033", fg="#B9C4D8"
        )
        self.message_label.pack(pady=(0, 22))

        # Reset and Exit buttons
        action_frame = tk.Frame(self.root, bg="#172033")
        action_frame.pack(pady=8)

        tk.Button(
            action_frame, text="RESET GAME", command=self.reset_game,
            font=("Arial", 10, "bold"), bg="#F2B84B", fg="#172033",
            relief="flat", cursor="hand2", width=16, height=2
        ).pack(side="left", padx=10)

        tk.Button(
            action_frame, text="EXIT", command=self.exit_game,
            font=("Arial", 10, "bold"), bg="#E05252", fg="white",
            relief="flat", cursor="hand2", width=16, height=2
        ).pack(side="left", padx=10)

        footer = tk.Label(
            self.root, text="Have fun and good luck!",
            font=("Arial", 9, "italic"), bg="#172033", fg="#8392AD"
        )
        footer.pack(side="bottom", pady=15)

    def play(self, player_choice):
        computer_choice = random.choice(self.choices)

        self.choice_label.config(
            text=f"You chose: {player_choice}       Computer chose: {computer_choice}"
        )

        if player_choice == computer_choice:
            result = "DRAW!"
            color = "#F2B84B"
            self.message_label.config(text="Both selected the same option.")
        elif (
            (player_choice == "Rock" and computer_choice == "Scissors")
            or (player_choice == "Paper" and computer_choice == "Rock")
            or (player_choice == "Scissors" and computer_choice == "Paper")
        ):
            result = "YOU WIN!"
            color = "#65D6A6"
            self.player_score += 1
            self.message_label.config(text="Great job! You won this round.")
        else:
            result = "YOU LOSE!"
            color = "#FF7777"
            self.computer_score += 1
            self.message_label.config(text="The computer won this round. Try again!")

        self.result_label.config(text=result, fg=color)
        self.update_score()

    def update_score(self):
        self.player_score_label.config(text=f"YOU: {self.player_score}")
        self.computer_score_label.config(text=f"COMPUTER: {self.computer_score}")

    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.update_score()
        self.choice_label.config(text="You: —       Computer: —")
        self.result_label.config(text="Let's play!", fg="#FFFFFF")
        self.message_label.config(text="Scores have been reset. Start a new game!")

    def exit_game(self):
        if messagebox.askyesno("Exit Game", "Are you sure you want to exit?"):
            self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    game = RockPaperScissors(window)
    window.mainloop()
    