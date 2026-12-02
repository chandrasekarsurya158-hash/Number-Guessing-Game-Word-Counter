import random
import string
from collections import Counter
from pathlib import Path


ATTEMPT_LIMIT = 10
STARTING_SCORE = 100
POINTS_PER_WRONG_GUESS = 10


def play_game(best_score: int) -> int:
    """Play one or more number-guessing rounds and return the best score."""
    while True:
        secret_number = random.randint(1, 100)
        attempts = 0
        wrong_guesses = 0
        score = 0

        print("\nI'm thinking of a number between 1 and 100.")
        print(f"You have {ATTEMPT_LIMIT} attempts.")

        while attempts < ATTEMPT_LIMIT:
            guess_text = input("Enter your guess: ").strip()
            try:
                guess = int(guess_text)
            except ValueError:
                print("Please enter a whole number.")
                continue

            if not 1 <= guess <= 100:
                print("Your guess must be between 1 and 100.")
                continue

            attempts += 1
            if guess == secret_number:
                score = max(
                    0, STARTING_SCORE - wrong_guesses * POINTS_PER_WRONG_GUESS
                )
                print("Correct!")
                break

            wrong_guesses += 1
            if guess > secret_number:
                print("Too high.")
            else:
                print("Too low.")
        else:
            print(f"Out of attempts! The number was {secret_number}.")

        best_score = max(best_score, score)
        print(f"Valid guesses: {attempts}")
        print(f"Score: {score}")
        print(f"Best score: {best_score}")

        play_again = input("Play again? (y/n): ").strip().lower()
        if play_again not in ("y", "yes"):
            return best_score


def count_words_in_file() -> None:
    """Read a text file and print its word totals and most common words."""
    file_name = input("Text file name [sample.txt]: ").strip() or "sample.txt"
    file_path = Path(file_name)
    if not file_path.is_absolute():
        file_path = Path(__file__).parent / file_path

    try:
        with file_path.open(encoding="utf-8") as text_file:
            text = text_file.read()
    except FileNotFoundError:
        print(f"File not found: {file_name}")
        return

    translation_table = str.maketrans("", "", string.punctuation)
    words = text.lower().translate(translation_table).split()
    word_counts = Counter(words)

    print(f"\nTotal words:  {len(words)}")
    print(f"Unique words: {len(word_counts)}")
    print("\nTop 10 words:")
    print(f"{'Word':<20}Count")
    print("-" * 26)
    if not word_counts:
        print("(no words found)")
    else:
        for word, count in word_counts.most_common(10):
            print(f"{word:<20}{count}")


def main() -> None:
    """Display the main menu until the user chooses to quit."""
    best_score = 0

    while True:
        print("\n=== Number Guessing Game & Word Counter ===")
        print("1) Play the game")
        print("2) Count words in a file")
        print("3) Quit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            best_score = play_game(best_score)
        elif choice == "2":
            count_words_in_file()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
