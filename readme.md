Project 02 – Number Guessing Game & Word Counter

📌 Project Overview

This project is developed as part of the InternCircle Python Programming Internship – Project 02.

It is a menu-driven Python application that combines two tools:

1. Number Guessing Game: A terminal-based game where the computer generates a random number between 1 and 100, and the player tries to guess it within a limited number of attempts.
2. Word Counter: A file-based tool that reads a text file, analyzes its content, and displays the most frequently used words.

✨ Features

1. Number Guessing Game

- Generates a random number between 1 and 100.
- Allows 10 attempts to guess the secret number.
- Displays "Too High" or "Too Low" hints.
- Tracks the number of attempts.
- Uses a scoring system.
- Deducts 10 points for every wrong guess.
- Maintains the best score during the program session.
- Provides an option to play again.
- Handles invalid inputs.

2. Word Counter

- Reads text from "sample.txt".
- Converts text into lowercase.
- Removes punctuation.
- Counts total and unique words.
- Displays the top 10 most common words.
- Handles missing and empty files.
- Uses Python's "Counter" for word frequency analysis.

🛠️ Technologies Used

- Python 3
- Random Module
- String Module
- Collections Module ("Counter")
- File Handling
- Exception Handling

🎮 Scoring Rules

- Starting score: 100 points
- Maximum attempts: 10
- Points deducted per wrong guess: 10
- Correct guess: Remaining score is awarded.
- If all attempts are used: Score becomes 0.

📂 Project Structure

TASK 2/
│
├── main.py
├── sample.txt
└── README.md

▶️ How to Run

1. Install Python 3.10 or newer.
2. Keep "main.py" and "sample.txt" in the same folder.
3. Run the following command:

python main.py

4. Select an option from the main menu:
   - 1 – Play Number Guessing Game
   - 2 – Count Words in a Text File
   - 3 – Quit

🧪 Testing Performed

- Tested random number generation.
- Tested high and low guesses.
- Tested invalid input handling.
- Tested attempt counting and scoring.
- Tested replay functionality.
- Tested word frequency counting.
- Tested empty text file handling.
- Tested missing file handling.
- Tested boundary guesses (1 and 100).

📚 Concepts Learned

- Random number generation
- Functions
- While loops
- Conditional statements
- Dictionaries and Counter
- String manipulation
- File handling
- Exception handling
- Sorting and frequency analysis

👩‍💻 Developed By

Aamena Khan

Python Programming Intern – InternCircle

---

This project was developed for learning and practicing Python programming concepts as part of the InternCircle Python Programming Internship.