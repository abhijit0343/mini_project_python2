import tkinter as tk
import random

# ---------------- SETUP ----------------
win = tk.Tk()
win.title("🎮 Rock Paper Scissors")
win.geometry("600x500")
win.resizable(False, False)
win.config(bg="#121212")

# ---------------- DATA ----------------
choices = ["rock", "paper", "scissors"]
emoji = {
    "rock": "🪨",
    "paper": "📄",
    "scissors": "✂️"
}

score = {"win": 0, "lose": 0, "tie": 0}

# ---------------- STYLING ----------------
main_fg = "#FFFFFF"
accent = "#00FFAA"
button_bg = "#222222"
button_hover = "#00AA88"

# ---------------- FUNCTIONS ----------------
def play(player_choice):
    result_label.config(text="🤜🤛 Shaking...", fg=accent)
    disable_buttons()

    def animate(count=0):
        if count < 8:  # shake 8 times
            player_label.config(text=emoji[random.choice(choices)])
            computer_label.config(text=emoji[random.choice(choices)])
            win.after(120, animate, count + 1)
        else:
            show_result(player_choice)

    animate()

def show_result(player_choice):
    comp_choice = random.choice(choices)
    player_label.config(text=emoji[player_choice])
    computer_label.config(text=emoji[comp_choice])

    if player_choice == comp_choice:
        text = "😐 It's a Tie!"
        color = "#AAAAAA"
        score["tie"] += 1
    elif (player_choice == "rock" and comp_choice == "scissors") or \
         (player_choice == "paper" and comp_choice == "rock") or \
         (player_choice == "scissors" and comp_choice == "paper"):
        text = "🎉 You Win!"
        color = "#00FF00"
        score["win"] += 1
    else:
        text = "💀 You Lose!"
        color = "#FF4444"
        score["lose"] += 1

    result_label.config(text=f"Computer chose {comp_choice.capitalize()} — {text}", fg=color)
    update_score()
    enable_buttons()

def update_score():
    score_label.config(
        text=f"Wins: {score['win']}   |   Losses: {score['lose']}   |   Ties: {score['tie']}",
        fg=accent
    )

def reset_game():
    score["win"] = 0
    score["lose"] = 0
    score["tie"] = 0
    update_score()
    result_label.config(text="Let’s play again!", fg=main_fg)
    player_label.config(text="❔")
    computer_label.config(text="❔")

def disable_buttons():
    for b in buttons:
        b.config(state="disabled")

def enable_buttons():
    for b in buttons:
        b.config(state="normal")

# ---------------- UI ELEMENTS ----------------
title_label = tk.Label(win, text="Rock 🪨 Paper 📄 Scissors ✂️", font=("Segoe UI", 24, "bold"), fg=accent, bg="#121212")
title_label.pack(pady=20)

# Display for player & computer
frame_display = tk.Frame(win, bg="#121212")
frame_display.pack(pady=20)

player_label = tk.Label(frame_display, text="❔", font=("Arial", 70), bg="#121212", fg=main_fg)
player_label.grid(row=0, column=0, padx=60)

vs_label = tk.Label(frame_display, text="VS", font=("Arial", 20, "bold"), fg=accent, bg="#121212")
vs_label.grid(row=0, column=1)

computer_label = tk.Label(frame_display, text="❔", font=("Arial", 70), bg="#121212", fg=main_fg)
computer_label.grid(row=0, column=2, padx=60)

# Result label
result_label = tk.Label(win, text="Choose your move to begin!", font=("Arial", 14, "bold"), fg=main_fg, bg="#121212")
result_label.pack(pady=10)

# Buttons
btn_frame = tk.Frame(win, bg="#121212")
btn_frame.pack(pady=20)

buttons = []
style = {"width": 12, "font": ("Arial", 12, "bold"), "bg": button_bg, "fg": main_fg, "bd": 0, "activebackground": button_hover}

b1 = tk.Button(btn_frame, text="Rock 🪨", command=lambda: play("rock"), **style)
b1.grid(row=0, column=0, padx=15)
b2 = tk.Button(btn_frame, text="Paper 📄", command=lambda: play("paper"), **style)
b2.grid(row=0, column=1, padx=15)
b3 = tk.Button(btn_frame, text="Scissors ✂️", command=lambda: play("scissors"), **style)
b3.grid(row=0, column=2, padx=15)
buttons.extend([b1, b2, b3])

# Scoreboard
score_label = tk.Label(win, text="", font=("Arial", 14, "bold"), bg="#121212", fg=accent)
score_label.pack(pady=10)
update_score()

# Reset button
reset_btn = tk.Button(win, text="🔄 Reset", font=("Arial", 12, "bold"), bg=button_bg, fg=main_fg,
                      activebackground=button_hover, width=10, command=reset_game)
reset_btn.pack(pady=10)

# Footer
footer = tk.Label(win, text="✨ Created by Abhijit ✨", font=("Arial", 10, "italic"), fg="#777", bg="#121212")
footer.pack(side="bottom", pady=10)

# ---------------- START ----------------
win.mainloop()
