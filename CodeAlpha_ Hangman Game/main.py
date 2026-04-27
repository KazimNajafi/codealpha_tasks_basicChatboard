import random
word_list = ["python", "coding", "laptop", "hangman", "program"]
hangman_pics = [
    """
  +---+
      |
      |
      |
     ===
    """,
    """
  +---+
  O   |
      |
      |
     ===
    """,
    """
  +---+
  O   |
  |   |
      |
     ===
    """,
    """
  +---+
  O   |
 /|   |
      |
     ===
    """,
    """
  +---+
  O   |
 /|\\  |
      |
     ===
    """,
    """
  +---+
  O   |
 /|\\  |
 /    |
     ===
    """,
    """
  +---+
  O   |
 /|\\  |
 / \\  |
     ===
    """,
]
def show_board(wrong, guessed, display):
    print(hangman_pics[wrong])
    print("Word:", display)
    print("Guessed letters:", " ".join(sorted(guessed)) if guessed else "None")
    print(f"Wrong guesses left: {6 - wrong}\n")
def get_guess(guessed):
    while True:
        letter = input("Enter a letter: ").lower().strip()
        if len(letter) != 1 or not letter.isalpha():
            print("Please enter a single letter only.\n")
        elif letter in guessed:
            print(f"You already tried '{letter}'. Pick another one.\n")
        else:
            return letter
def play():
    word = random.choice(word_list)
    guessed = set()
    wrong = 0
    print("\n=============================")
    print("    Welcome to Hangman!")
    print("=============================")
    print(f"The word is {len(word)} letters long.\n")
    while wrong < 6:
        display = " ".join(ch if ch in guessed else "_" for ch in word)
        show_board(wrong, guessed, display)
        if "_" not in display:
            print(f"Nice job! You guessed the word: {word.upper()}")
            return
        letter = get_guess(guessed)
        guessed.add(letter)
        if letter in word:
            print(f"Good guess! '{letter}' is in the word.\n")
        else:
            wrong += 1
            print(f"Wrong! '{letter}' is not in the word.\n")
    print(hangman_pics[6])
    print(f"Game over! The word was: {word.upper()}")
    print("Better luck next time!\n")
while True:
    play()
    again = input("Play again? (yes/no): ").lower().strip()
    if again != "yes":
        print("\nThanks for playing! Bye!\n")
        break