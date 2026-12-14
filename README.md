# WordSniper

**Think fast. Aim carefully. Guess the word.**

WordSniper is a daily five-letter word-guessing game built using Python and CustomTkinter. Players must identify a hidden word using letter-range clues while managing a limited supply of ammunition. But there's a twist: a hidden danger letter can make a guess cost extra bullets!

## How to Play

1. A new five-letter target word is selected for the day.
2. Enter a five-letter English word as your guess.
3. Use the letter ranges displayed for each position to narrow down the possibilities.
4. If a letter is correct and in the right position, that position gets unlocked.
5. You have only **7 bullets** to find the correct word.
6. Watch out for the hidden danger letter! Guessing a word containing it can cost you extra bullets.
7. Run out of ammunition, and the game is over.

## Hints

Need some help?

Type `HINT` into the input box to reveal a clue about the target word. The hint reveals its vowel count and middle letter.

## Features

- **Daily Challenge:** A date-based target word.
- **Letter Deduction:** Narrow down each letter using alphabetical ranges.
- **Limited Ammunition:** Make every guess count.
- **Hidden Danger Letter:** Some guesses cost extra bullets.
- **Hint System:** Get clues without directly revealing the answer.
- **Streak Tracking:** Keep track of consecutive wins.
- **Interactive Interface:** Custom-designed graphics, animations and sound effects.

## Built With

- Python
- CustomTkinter
- Pillow
- Pygame
- English Words

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/he-codes-25/WordSniper-.git
```

### 2. Open the project directory

```bash
cd WordSniper-
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the game

```bash
python WordSniper.py
```

**Requirements:** Python 3.12 or newer.

## Project Structure

```text
WordSniper-/
├── WordSniper.py
├── README.md
├── requirements.txt
├── .gitignore
├── streak.txt
├── Images (.png, .jpg)
└── Audio (.mp3)
```

Keep the images and audio files in the same directory as `WordSniper.py`, as the game loads them using relative filenames.

## Developer

Created as an original Python game project.

---

**WordSniper — Every bullet counts. Every letter matters.**
