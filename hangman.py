import random

WORDS = ["python", "coding", "internship", "computer", "keyboard"]
MAX_WRONG = 6


def pick_word():
    return random.choice(WORDS)


def show_progress(word, guessed):
    # Show letters guessed so far, underscores for the rest
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play():
    word = pick_word()
    guessed = set()
    wrong = 0

    print("Welcome to Hangman!")
    print("You can make", MAX_WRONG, "wrong guesses.\n")

    while wrong < MAX_WRONG:
        print("Word:", show_progress(word, guessed))
        print("Wrong guesses left:", MAX_WRONG - wrong)
        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue

        if guess in guessed:
            print("You already guessed that letter.\n")
            continue

        guessed.add(guess)

        if guess in word:
            print("Good guess!\n")
        else:
            wrong += 1
            print("Wrong guess!\n")

        # Check for win
        if all(letter in guessed for letter in word):
            print("You won! The word was:", word)
            return

    print("Game over! The word was:", word)


def main():
    while True:
        play()
        again = input("\nPlay again? (y/n): ").lower().strip()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()