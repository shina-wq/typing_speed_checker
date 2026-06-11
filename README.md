# Typing Speed Checker

A terminal-based typing speed test built in Python. Type a random paragraph, and the program measures your **WPM** and **accuracy** in real time.

Built as my final project for [Code in Place](https://codeinplace.stanford.edu/), Stanford's free introductory Python course.

---

## Features

- Random paragraph prompt on every test
- Accurate WPM calculation based on actual typing time
- Word-level accuracy scoring
- Retry support. Practice as many rounds as you want

---

## How It Works

1. A random paragraph is displayed
2. Press **Enter** when ready, the timer starts the moment you begin typing
3. Type the paragraph and press **Enter** to submit
4. Your time, WPM, and accuracy are shown
5. Choose to retry or quit

---

## Getting Started

**Requirements:** Python 3.x

```bash
# Clone the repository
git clone https://github.com/shina-wq/typing_speed_checker.git
cd typing-speed-checker

# Run the program
python main.py
```

> No external dependencies required.

---

## Example Output

```
--- Typing Speed Checker ---

Type the following paragraph:

The quick brown fox jumps over the lazy dog.

Press Enter when you're ready...

Start typing:

The quick brown fox jumps over the lazy dog.

========================================
           YOUR RESULTS
========================================
  Time      : 12.45s
  WPM       : 43
  Accuracy  : 100.0%
========================================
```

---

## Project Structure

```
typing-speed-checker/
├── main.py     # Main program
└── paragraphs.py      # Random paragraph generator
```

---

## Author

**Shina** - Code in Place 2026, Stanford University