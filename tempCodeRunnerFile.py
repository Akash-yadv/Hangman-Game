import tkinter as tk
import random

# Define hangman art for different mistake levels
hangman_art = [
    " +---+\n |   |\n     |\n     |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n     |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n |   |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|   |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|\\  |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|\\  |\n/    |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|\\  |\n/ \\  |\n     |\n========="
]

# Define word lists by difficulty
words_easy = ['apple', 'ball', 'cat', 'dog', 'fish']
words_medium = ['python', 'laptop', 'orange', 'garden', 'window']
words_hard = ['hangman', 'elephant', 'universe', 'artificial', 'algorithm']

def choose_word():
    if difficulty.get() == "Easy":
        return list(random.choice(words_easy))
    elif difficulty.get() == "Medium":
        return list(random.choice(words_medium))
    else:
        return list(random.choice(words_hard))

def update_hangman():
    hangman_label.config(text=hangman_art[mistakes])

def guess_letter():
    global mistakes, word_with_blanks
    letter = entry.get().lower()
    entry.delete(0, tk.END)
    
    if letter in guessed_letters:
        return
    guessed_letters.add(letter)
    
    if letter in word:
        for i, char in enumerate(word):
            if char == letter:
                word_with_blanks[i] = letter
        word_label.config(text=" ".join(word_with_blanks))
        
        if "_" not in word_with_blanks:
            status_label.config(text="You Win! 🎉", fg="green")
            end_game()
    else:
        mistakes += 1
        update_hangman()
        if mistakes == len(hangman_art) - 1:
            status_label.config(text=f"You Lost! The word was '{''.join(word)}", fg="red")
            end_game()

def start_game():
    global word, mistakes, word_with_blanks, guessed_letters
    word = choose_word()
    word_with_blanks = ["_" for _ in word]
    mistakes = 0
    guessed_letters = set()
    update_hangman()
    word_label.config(text=" ".join(word_with_blanks))
    status_label.config(text="Guess a letter!", fg="black")
    entry.config(state="normal")
    guess_button.config(state="normal")
    restart_button.config(state="disabled")

def end_game():
    entry.config(state="disabled")
    guess_button.config(state="disabled")
    restart_button.config(state="normal")

# Tkinter UI setup
root = tk.Tk()
root.title("Hangman Game")
root.configure(bg="#f0f0f0")

difficulty = tk.StringVar(value="Medium")
tk.Label(root, text="Select Difficulty:", font=("Arial", 14)).pack()
difficulty_menu = tk.OptionMenu(root, difficulty, "Easy", "Medium", "Hard")
difficulty_menu.pack()

tk.Button(root, text="Start Game", command=start_game).pack()

hangman_label = tk.Label(root, text=hangman_art[0], font=("Courier", 16), bg="#f0f0f0")
hangman_label.pack(pady=10)

word_label = tk.Label(root, text="", font=("Arial", 24), bg="#f0f0f0")
word_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 16))
entry.pack(pady=10)

guess_button = tk.Button(root, text="Guess", font=("Arial", 16), command=guess_letter)
guess_button.pack(pady=5)

status_label = tk.Label(root, text="Guess a letter!", font=("Arial", 16), bg="#f0f0f0")
status_label.pack(pady=10)

restart_button = tk.Button(root, text="Restart", font=("Arial", 16), command=start_game, state="disabled")
restart_button.pack(pady=10)

root.mainloop()
import tkinter as tk
import random

# Define hangman art for different mistake levels
hangman_art = [
    " +---+\n |   |\n     |\n     |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n     |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n |   |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|   |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|\\  |\n     |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|\\  |\n/    |\n     |\n=========",
    " +---+\n |   |\n O   |\n/|\\  |\n/ \\  |\n     |\n========="
]

# Define word lists by difficulty
words_easy = ['apple', 'ball', 'cat', 'dog', 'fish']
words_medium = ['python', 'laptop', 'orange', 'garden', 'window']
words_hard = ['hangman', 'elephant', 'universe', 'artificial', 'algorithm']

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
    global mistakes, word_with_blanks
    letter = entry.get().lower()
    entry.delete(0, tk.END)
    
    if letter in guessed_letters:
        return
    guessed_letters.add(letter)
    
    if letter in word:
        for i, char in enumerate(word):
            if char == letter:
                word_with_blanks[i] = letter
        word_label.config(text=" ".join(word_with_blanks))
        
        if "_" not in word_with_blanks:
            status_label.config(text="You Win! 🎉", fg="green")
            end_game()
    else:
        mistakes += 1
        update_hangman()
        if mistakes == len(hangman_art) - 1:
            status_label.config(text=f"You Lost! The word was '{''.join(word)}", fg="red")
            end_game()

def start_game():
    global word, mistakes, word_with_blanks, guessed_letters
    word = choose_word()
    word_with_blanks = ["_" for _ in word]
    mistakes = 0
    guessed_letters = set()
    update_hangman()
    word_label.config(text=" ".join(word_with_blanks))
    status_label.config(text="Guess a letter!", fg="black")
    entry.config(state="normal")
    guess_button.config(state="normal")
    restart_button.config(state="disabled")

def end_game():
    entry.config(state="disabled")
    guess_button.config(state="disabled")
    restart_button.config(state="normal")

# Tkinter UI setup
root = tk.Tk()
root.title("Hangman Game")
root.configure(bg="#f0f0f0")

difficulty = tk.StringVar(value="Medium")
tk.Label(root, text="Select Difficulty:", font=("Arial", 14)).pack()
difficulty_menu = tk.OptionMenu(root, difficulty, "Easy", "Medium", "Hard")
difficulty_menu.pack()

tk.Button(root, text="Start Game", command=start_game).pack()

hangman_label = tk.Label(root, text=hangman_art[0], font=("Courier", 16), bg="#f0f0f0")
hangman_label.pack(pady=10)

word_label = tk.Label(root, text="", font=("Arial", 24), bg="#f0f0f0")
word_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 16))
entry.pack(pady=10)
entry.bind("<Return>", guess_letter)  # Bind Enter key to guessing function

guess_button = tk.Button(root, text="Guess", font=("Arial", 16), command=guess_letter)
guess_button.pack(pady=5)

status_label = tk.Label(root, text="Guess a letter!", font=("Arial", 16), bg="#f0f0f0")
status_label.pack(pady=10)

restart_button = tk.Button(root, text="Reset", font=("Arial", 16), command=start_game, state="disabled")
restart_button.pack(pady=10)

root.mainloop()

