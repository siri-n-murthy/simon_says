import tkinter as tk
from tkinter import messagebox
import random
import time
import threading
import speech_recognition as sr

# Game setup
recognizer = sr.Recognizer()
actions = ["jump", "run", "stop", "dance", "clap"]
rounds = 10
score = 0
current_round = 0
waiting_for_response = False
game_active = False  # Flag to track if the game is active or not

# GUI setup
root = tk.Tk()
root.title("Simon Says (Voice Edition)")
root.geometry("800x400")
root.configure(bg="black")

# GUI Elements
command_label = tk.Label(
    root,
    text="Press 'Start' to Play",
    font=("Helvetica", 32),
    bg="black",
    fg="white"
)
command_label.pack(pady=40)

score_label = tk.Label(
    root,
    text="",
    font=("Helvetica", 24),
    bg="black",
    fg="white"
)
score_label.pack(pady=10)

# Game logic
def listen_for_command(expected_action, simon_said):
    global score, current_round, waiting_for_response, game_active

    if not game_active:
        return

    with sr.Microphone() as source:
        command_label.config(text="🎤 Listening...", fg="white")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source, timeout=3)
            response = recognizer.recognize_google(audio).lower()
            print("You said:", response)
        except sr.WaitTimeoutError:
            response = ""
            print("Timeout")
        except sr.UnknownValueError:
            response = ""
            print("Could not understand")
        except sr.RequestError:
            response = ""
            print("API Error")

    if simon_said:
        if expected_action in response:
            result = "✅ Correct!"
            score += 1
        else:
            result = "❌ Missed a valid command!"
    else:
        if expected_action in response:
            result = "❌ You obeyed when you shouldn’t!"
        else:
            result = "✅ Good job ignoring the trick!"
            score += 1

    score_label.config(text=f"Score: {score}/{rounds}")
    command_label.config(text=result)
    waiting_for_response = False

    if current_round < rounds:
        root.after(2000, next_round)
    else:
        root.after(2000, show_result)

def next_round():
    global current_round, waiting_for_response, game_active
    if not game_active or waiting_for_response:
        return

    current_round += 1
    action = random.choice(actions)
    simon_said = random.choice([True, False])
    display_cmd = f"Simon says {action}" if simon_said else action
    command_label.config(text=f"📢 {display_cmd}", fg="white")
    waiting_for_response = True

    # Delay to show command before listening
    def delayed_listen():
        time.sleep(1.5)
        listen_for_command(action, simon_said)

    threading.Thread(target=delayed_listen).start()

def start_game():
    global score, current_round, game_active
    score = 0
    current_round = 0
    score_label.config(text="")
    game_active = True
    next_round()

def stop_game():
    global game_active
    game_active = False
    command_label.config(text="Game Stopped. Press 'Start' to Play Again", fg="white")
    score_label.config(text=f"Your final score: {score}/{rounds}")

def show_result():
    messagebox.showinfo("Game Over", f"🏁 Your final score: {score}/{rounds}")
    command_label.config(text="Press 'Start' to Play Again", fg="white")

# Start Button
start_button = tk.Button(
    root,
    text="▶️ Start",
    font=("Helvetica", 24),
    command=start_game,
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=10
)
start_button.pack(pady=20)

# Stop Button
stop_button = tk.Button(
    root,
    text="⏹️ Stop",
    font=("Helvetica", 24),
    command=stop_game,
    bg="#F44336",
    fg="white",
    padx=20,
    pady=10
)
stop_button.pack(pady=20)

root.mainloop()
