# Number Guessing Game & Word Counter

A Python terminal project combining a randomized number guessing game with a file-based word frequency analyzer.

## Projects

### 1. Number Guessing Game
A terminal game where the player guesses a randomly generated number with a scoring system based on attempts.

**Features:**
- Random number generation between 1–100
- 7 attempts per round with "Too high / Too low" hints
- Score calculated based on attempts used — fewer attempts = higher score
- Cumulative score tracking across multiple rounds

**Scoring:**
| Attempt | Score |
|---------|-------|
| 1st | 70 |
| 2nd | 60 |
| 3rd | 50 |
| ... | ... |
| 7th | 10 |

---

### 2. Word Counter
A tool that reads any `.txt` file and performs word frequency analysis.

**Features:**
- Strips punctuation and normalizes case
- Counts total and unique words
- Displays top 10 most frequent words with percentages

---

## How to Run

### Prerequisites
- Python 3.x installed → [python.org/downloads](https://python.org/downloads)

### Number Guessing Game
```bash
python number_guessing_game.py
```

### Word Counter
```bash
python word_counter.py
```
Press **Enter** when prompted to use the included `sample.txt`, or type the name of any `.txt` file in the same folder.

---

## Project Structure

```
├── number_guessing_game.py   # Guessing game with scoring
├── word_counter.py           # Word frequency analyzer
├── sample.txt                # Sample text file for word counter
└── README.md                 # Project documentation
```

---

## Concepts Covered

| Concept | Used In |
|---|---|
| `random` module | Number guessing game |
| Loops (`for`, `while`) | Game attempts & replay |
| String manipulation | Word counter |
| File I/O | Word counter |
| `collections.Counter` | Word frequency analysis |
| Input validation | Both programs |
