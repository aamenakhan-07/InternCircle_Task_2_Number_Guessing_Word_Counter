
import random
import string
import os
from collections import Counter


# Game settings
MAX_ATTEMPTS = 10
STARTING_SCORE = 100
POINTS_DEDUCTED = 10

best_score = 0


# Function to read a valid integer
def read_integer(prompt):
    while True:
        user_input = input(prompt).strip()

        try:
            return int(user_input)
        except ValueError:
            print("Invalid input! Please enter a whole number.")


# Number Guessing Game
def play_game(best_score):
    while True:
        secret_number = random.randint(1, 100)
        attempts = 0
        score = STARTING_SCORE
        won = False

        print("\n================================")
        print("       NUMBER GUESSING GAME")
        print("================================")
        print("I have selected a number between 1 and 100.")
        print("You have 10 attempts to guess it!")
        print("Every wrong guess deducts 10 points.")

        while attempts < MAX_ATTEMPTS:
            guess = read_integer("\nEnter your guess (1-100): ")

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                print("\nCongratulations! Correct guess!")
                won = True
                break

            elif guess > secret_number:
                print("Too High! Try a smaller number.")

            else:
                print("Too Low! Try a bigger number.")

            score = max(0, STARTING_SCORE - attempts * POINTS_DEDUCTED)
            print("Attempts used:", attempts)
            print("Current score:", score)

        print("\n========== GAME RESULT ==========")
        print("Secret number:", secret_number)
        print("Attempts used:", attempts)

        if won:
            print("Result: You Won!")
            print("Your score:", score)

            if score > best_score:
                best_score = score
                print("New Best Score!")
        else:
            score = 0
            print("Result: You ran out of attempts!")
            print("Your score: 0")

        print("Best score:", best_score)

        while True:
            replay = input("\nDo you want to play again? (yes/no): ")
            replay = replay.strip().lower()

            if replay in ("yes", "y"):
                break
            elif replay in ("no", "n"):
                return best_score
            else:
                print("Please enter yes or no.")


# Word Counter
def count_words():
    print("\n================================")
    print("          WORD COUNTER")
    print("================================")

    # Locate sample.txt in the same folder as main.py
    folder_path = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(folder_path, "sample.txt")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found: sample.txt")
        print("Please keep sample.txt in the project folder.")
        return

    except UnicodeDecodeError:
        print("Unable to read the file. Please use UTF-8 encoding.")
        return

    # Remove punctuation
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    # Split text into individual words
    words = text.split()

    # Count word frequency
    word_counts = Counter(words)

    print("\n========== WORD COUNT ==========")
    print("Total words:", len(words))
    print("Unique words:", len(word_counts))

    if not words:
        print("\nThe file is empty. No words to count.")
        return

    print("\nTop 10 Most Common Words")
    print("--------------------------------")
    print(f"{'Word':<20}{'Count':>10}")
    print("--------------------------------")

    for word, count in word_counts.most_common(10):
        print(f"{word:<20}{count:>10}")

    print("--------------------------------")


# Main Menu
def main():
    global best_score

    while True:
        print("\n================================")
        print(" NUMBER GUESSING GAME & WORD COUNTER")
        print("================================")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a Text File")
        print("3. Quit")
        print("================================")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            best_score = play_game(best_score)

        elif choice == "2":
            count_words()

        elif choice == "3":
            print("\nThank you for using this program!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


# Run the program
if __name__ == "__main__":
    main()
