
import tkinter as tk
import random
import pygame
import os

pygame.mixer.init()
# High Score File
HIGH_SCORE_FILE = "high_score.txt"

def load_high_score():
    global high_score
    if os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, "r") as file:
            try:
                high_score = int(file.read().strip())
            except ValueError:
                high_score = 0
    else:
        high_score = 0

def save_high_score():
    with open(HIGH_SCORE_FILE, "w") as file:
        file.write(str(high_score))

import os

base_path = os.path.dirname(os.path.abspath(__file__))

correct_sound = os.path.join(base_path, "correct.wav")
wrong_sound = os.path.join(base_path, "wrong.wav")
win_sound = os.path.join(base_path, "win.wav")
lose_sound = os.path.join(base_path, "lose.wav")


hangman_art = [
    " +---+\n |   |\n     |\n     |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n     |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n |   |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|   |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|\\  |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|\\  |\n/    |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|\\  |\n/ \\  |\n     |\n========="
]

words_easy = ['apple', 'ball', 'cat', 'dog', 'fish']
words_medium = ['python', 'laptop', 'orange', 'garden', 'window']
words_hard = ['hangman', 'elephant', 'universe', 'artificial', 'algorithm','management']

score = 0
high_score = 0
hint_used = False

import os

def play_sound(sound_file):
    if os.path.exists(sound_file):  
        pygame.mixer.Sound(sound_file).play()
    else:
        print(f"Error: Sound file '{sound_file}' not found!")  


def choose_word():
    if difficulty.get() == "Easy":
        return list(random.choice(words_easy))
    elif difficulty.get() == "Medium":
        return list(random.choice(words_medium))
    else:
        return list(random.choice(words_hard)) 

def update_hangman():
    hangman_label.config(text=hangman_art[mistakes])

def guess_letter(event=None):
    global mistakes, word_with_blanks, score, high_score, hint_used
    
    letter = entry.get().lower()
    entry.delete(0, tk.END)

    if not letter.isalpha() or len(letter) != 1:
        status_label.config(text="Invalid input! Enter a single letter.", fg="red")
        return
    
    if letter in guessed_letters:
        status_label.config(text=f"Already guessed: {', '.join(guessed_letters)}", fg="orange")
        return
    
    guessed_letters.add(letter)

    if letter in word:
        play_sound(correct_sound)
        for i, char in enumerate(word):
            if char == letter:
                word_with_blanks[i] = letter
        word_label.config(text=" ".join(word_with_blanks), fg="green")

        score += 2  
        
        
        if "_" not in word_with_blanks:
            play_sound(win_sound)
            status_label.config(text="You Win! 🎉", fg="green")
            score += 10  
            if not hint_used:
                score += 5 
            high_score = max(high_score, score)  
            update_score()
            end_game()
            return  

    else:
        play_sound(wrong_sound)
        mistakes += 1
        score = max(0, score - 1)  
        update_hangman()
        
        if mistakes == len(hangman_art) - 1:
            play_sound(lose_sound)
            status_label.config(text=f"You Lost! The word was '{''.join(word)}", fg="red")
            score = max(0, score - 5)  
            update_score()
            end_game()

    update_score()  
def use_hint():
    global word, score, hint_used

    if not hint_used:
        for i, char in enumerate(word):
            if word_with_blanks[i] == "_":
                word_with_blanks[i] = char
                word_label.config(text=" ".join(word_with_blanks), fg="blue")
                hint_used = True
                hint_button.config(state="disabled")
                
               
                if score > 0:
                    score = max(0, score - 3)  
                
                update_score()
                break



def start_game():
    global word, mistakes, word_with_blanks, guessed_letters, hint_used, score
    word = choose_word()
    word_with_blanks = ["_" for _ in word]
    mistakes = 0
    guessed_letters = set()
    hint_used = False
    score = 0  # Reset score at start
    update_hangman()
    word_label.config(text=" ".join(word_with_blanks), fg="black")
    status_label.config(text="Guess a letter!", fg="black")
    entry.config(state="normal")
    guess_button.config(state="normal")
    restart_button.config(state="disabled")
    hint_button.config(state="normal")
    update_score()

def end_game():
    entry.config(state="disabled")
    guess_button.config(state="disabled")
    restart_button.config(state="normal")
    hint_button.config(state="disabled")

def update_score():
    score_label.config(text=f"Score: {score} | High Score: {high_score}")
    print(f"Debug: Score Updated -> {score}") 



root = tk.Tk()
root.title("Hangman Game")
root.configure(bg="#f0f0f0")

difficulty = tk.StringVar(value="Select Difficulty")

tk.Label(root, text="Select Difficulty:", font=("Arial", 14)).pack()
difficulty_menu = tk.OptionMenu(root, difficulty, "Easy", "Medium", "Hard")
difficulty_menu.pack()

start_button = tk.Button(root, text="Start Game", command=start_game)
start_button.pack()


hangman_label = tk.Label(root, text=hangman_art[0], font=("Courier", 16), bg="#f0f0f0")
hangman_label.pack(pady=10)
# Guess Button (Green)
guess_button = tk.Button(root, text="Guess", font=("Arial", 16), command=guess_letter, 
                         bg="#4CAF50", fg="white", activebackground="#388E3C", activeforeground="white")
guess_button.pack(pady=5)

# Hint Button (Golden Yellow)
hint_button = tk.Button(root, text="Hint", font=("Arial", 16), command=use_hint, 
                        bg="#FFD700", fg="black", activebackground="#FFC107", activeforeground="black")
hint_button.pack(pady=5)

# Restart Button (Orange-Red)
restart_button = tk.Button(root, text="Reset", font=("Arial", 16), command=start_game, state="disabled", 
                           bg="#FF5722", fg="white", activebackground="#E64A19", activeforeground="white")
restart_button.pack(pady=10)


word_label = tk.Label(root, text="", font=("Arial", 24), bg="#f0f0f0")
word_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 16))
entry.pack(pady=10)
entry.bind("<Return>", guess_letter)

status_label = tk.Label(root, text="Select difficulty and press 'Start Game'", font=("Arial", 16), bg="#f0f0f0")
status_label.pack(pady=10)

score_label = tk.Label(root, text="Score: 0 | High Score: 0", font=("Arial", 16), bg="#f0f0f0")
score_label.pack(pady=10)

root.mainloop()

