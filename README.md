# Python Projects

An open-source GitHub repository containing Python project ideas, steps, tips, and code solutions.

This repository is designed to help Python learners at all levels, starting with beginner-friendly projects and gradually progressing to more advanced ones. Each project includes clear instructions and a working code implementation.

**Total Projects:** 72
---
**Total Beginner Projects:** 40

**Total Intermediate Projects:** 22

**Total Advanced Projects:** 5

**Total Tkinter Projects:** 5

## Table of Contents

1. [Latest Changes](#latest-changes)
2. [Setup](#setup)
3. [Projects](#projects)
4. [Contributing](#contributing)
5. [License](#license)

## Latest Changes

<details open>
<summary>Latest changes (December 2026)</summary>

- Added five new **Beginner** projects:
  - **Password Strength Checker** -- entropy estimate plus penalties for common passwords, keyboard runs, and sequences, with concrete improvement tips.
  - **Number to Words** -- spell out integers, decimals, and ordinals, including British "and".
  - **Word Frequency Counter** -- count words from a file, argument, or pipe and draw a bar chart.
  - **Coin Change Counter** -- greedy versus dynamic programming, and the coin sets where greedy loses.
  - **Nim Game** -- play against a computer that uses the XOR nim-sum strategy and never loses, with a misère mode.
- Added five new **Advanced** projects, in a new `/Advanced` folder:
  - **A* Pathfinder** -- A*, Dijkstra, and greedy best-first races on a weighted grid, with PNG export.
  - **Text Diff Tool** -- an LCS diff engine with unified, context, side-by-side, and HTML output.
  - **JSON Query Engine** -- a JSONPath-style query language with wildcards, recursive descent, slices, and filters.
  - **Graph Algorithms Toolkit** -- BFS, Dijkstra, Bellman-Ford, topological sort, SCCs, and minimum spanning trees.
  - **Expression Parser & Calculator** -- lexer, recursive-descent parser, and evaluator, with no `eval()` in sight.
- All new projects use only the Python standard library, stay compatible with Python 3.6+, and ship with a `--test` mode.

</details>

<details>
<summary>Latest changes (November 2026)</summary>

- Added five new **Intermediate** projects focused on algorithms and fractals:
  - **Advanced Sorting Algorithms** — merge, quick, heap, and counting sort with a comparison-counting benchmark and self-tests.
  - **Sorting Visualizer** — watch bubble, insertion, selection, quick, and merge sort as an animated terminal bar chart.
  - **Maze Generator & Solver** — carve a random perfect maze, then race BFS, DFS, and A* to the exit.
  - **Fibonacci Word Fractal** — draw the fractal grown from the Fibonacci sequence, with ASCII preview and SVG export.
  - **Mandelbulb Raymarcher** — render the 3D Mandelbulb fractal in pure Python, with ASCII preview and PNG export.
- All new projects use only the Python standard library and remain compatible with Python 3.6+.
- The new projects can export their results as images (PNG/SVG) so outputs can be viewed clearly outside the terminal, not just as ASCII art.

</details>

<details>
<summary>Latest changes (October 2026)</summary>

- Temperature Converter validates the input against absolute zero for **each unit** (−273.15°C or −459.67°F) and reports invalid values.
- Roman Numeral Converter rejects noncanonical numerals (such as `IIII` and `IC`) and values outside 1–3999.
- JSON Reader now uses a Python 3.6-compatible type annotation instead of Python 3.10's `|` union syntax.
- Address Book no longer silently overwrites contacts that share a name. It now asks whether to overwrite, keep both (saving the new contact as `Name (2)`, `Name (3)`, …), or cancel.

</details>

## Setup

- Ensure you have at least Python `3.6` or later (we recommend `3.12` or later) installed on your computer. You can do a quick search and download it from a trusted provider for your platform.

- Ensure you have an IDE or a place where you can code and run the Python interpreter.

- See the [Python & VS Code Installation Guide](INSTALLING.md) to install python by step by step. Visual Studio Code installation steps are also included in this.

> [!TIP]
> We use Visual Studio Code. It's fast, efficient, and has many extensions and customizability options.

## Projects

Browse all projects in `Python Projects`, from beginner to advanced projects.

## Project Difficulty Ratings

| Project | Category | Difficulty |
| :--- | :--- | :--- |
| [Calculator](#1-calculator) | Beginner | 1.5/10 |
| [Number Guessing Game](#2-number-guessing-game) | Beginner | 2.0/10 |
| [Password Generator](#3-password-generator) | Beginner | 2.5/10 |
| [Tip Calculator](#4-tip-calculator) | Beginner | 1.5/10 |
| [Temperature Converter](#5-temperature-converter) | Beginner | 1.5/10 |
| [Palindrome Checker](#6-palindrome-checker) | Beginner | 1.5/10 |
| [Word Counter](#7-word-counter) | Beginner | 2.0/10 |
| [Text Encryption](#8-text-encryption) | Beginner | 2.5/10 |
| [Countdown Timer](#9-countdown-timer) | Beginner | 2.5/10 |
| [Rock Paper Scissors](#10-rock-paper-scissors) | Beginner | 2.5/10 |
| [Mad Libs Generator](#11-mad-libs-generator) | Beginner | 2.0/10 |
| [Dice Rolling Simulator](#12-dice-rolling-simulator) | Beginner | 1.5/10 |
| [Hangman Game](#13-hangman-game) | Beginner | 3.5/10 |
| [Address Book](#14-address-book) | Beginner | 4.0/10 |
| [Pomodoro Timer](#15-pomodoro-timer) | Beginner | 3.0/10 |
| [Budget Tracker](#16-budget-tracker) | Beginner | 4.5/10 |
| [File Sorter](#17-file-sorter) | Beginner | 3.5/10 |
| [Text Reverser](#18-text-reverser) | Beginner | 1.0/10 |
| [Simple Quiz Game](#19-simple-quiz-game) | Beginner | 2.5/10 |
| [Prime Number Generator](#20-prime-number-generator) | Beginner | 2.5/10 |
| [Fibonacci Sequence](#21-fibonacci-sequence) | Beginner | 2.0/10 |
| [Email Slicer](#22-email-slicer) | Beginner | 1.5/10 |
| [BMI Calculator](#23-bmi-calculator) | Beginner | 1.5/10 |
| [Currency Converter](#24-currency-converter) | Beginner | 2.5/10 |
| [Task Tracker](#25-task-tracker) | Beginner | 3.0/10 |
| [Unit Converter](#26-unit-converter) | Beginner | 2.5/10 |
| [Leap Year Checker](#27-leap-year-checker) | Beginner | 1.5/10 |
| [Odd or Even Checker](#28-odd-or-even-checker) | Beginner | 0.5/10 |
| [Multiplication Table Generator](#29-multiplication-table-generator) | Beginner | 0.5/10 |
| [Simple Interest Calculator](#30-simple-interest-calculator) | Beginner | 0.5/10 |
| [Anagram Checker](#31-anagram-checker) | Beginner | 1.0/10 |
| [Acronym Generator](#32-acronym-generator) | Beginner | 1.0/10 |
| [Vowel & Consonant Counter](#33-vowel--consonant-counter) | Beginner | 1.0/10 |
| [Roman Numeral Converter](#34-roman-numeral-converter) | Beginner | 2.0/10 |
| [Grade Calculator](#35-grade-calculator) | Beginner | 2.0/10 |
| [Password Strength Checker](#36-password-strength-checker) | Beginner | 2.5/10 |
| [Number to Words](#37-number-to-words) | Beginner | 3.0/10 |
| [Word Frequency Counter](#38-word-frequency-counter) | Beginner | 3.0/10 |
| [Coin Change Counter](#39-coin-change-counter) | Beginner | 4.0/10 |
| [Nim Game](#40-nim-game-unbeatable-computer) | Beginner | 4.5/10 |
| --- | --- | --- |
| [Tic Tac Toe](#1-tic-tac-toe) | Intermediate | 6.0/10 |
| [Text-based Adventure Game](#2-text-based-adventure-game) | Intermediate | 5.5/10 |
| [Sudoku Solver](#3-sudoku-solver) | Intermediate | 8.5/10 |
| [Basic Sorting Algorithms](#4-basic-sorting-algorithms) | Intermediate | 6.5/10 |
| [Prime Number Sieve](#5-prime-number-sieve) | Intermediate | 5.0/10 |
| [Basic Caesar Cipher](#6-basic-caesar-cipher) | Intermediate | 4.5/10 |
| [Bank Account Simulator (OOP)](#7-bank-account-simulator-oop) | Intermediate | 5.5/10 |
| [File Metadata Extractor](#8-file-metadata-extractor) | Intermediate | 5.0/10 |
| [CSV to JSON Converter](#9-csv-to-json-converter) | Intermediate | 4.5/10 |
| [Fractal Creator](#10-fractal-creator) | Intermediate | 6.5/10 |
| [File Explorer](#11-file-explorer) | Intermediate | 6.5/10 |
| [File Viewer](#12-file-viewer) | Intermediate | 4.5/10 |
| [JSON Reader](#13-json-reader) | Intermediate | 5/10 |
| [Alarm](#14-alarm) | Intermediate | 5/10 |
| [Markdown to HTML Converter](#15-markdown-to-html-converter) | Intermediate | 5.0/10 |
| [Log File Parser & Analyzer](#16-log-file-parser--analyzer) | Intermediate | 5.5/10 |
| [Duplicate File Finder](#17-duplicate-file-finder) | Intermediate | 6.0/10 |
| [Advanced Sorting Algorithms](#18-advanced-sorting-algorithms) | Intermediate | 7.0/10 |
| [Sorting Visualizer](#19-sorting-visualizer) | Intermediate | 6.5/10 |
| [Maze Generator & Solver](#20-maze-generator--solver) | Intermediate | 7.5/10 |
| [Fibonacci Word Fractal](#21-fibonacci-word-fractal) | Intermediate | 6.5/10 |
| [Mandelbulb Raymarcher](#22-mandelbulb-raymarcher) | Intermediate | 8.5/10 |
| --- | --- | --- |
| [A* Pathfinder](#1-a-pathfinder) | Advanced | 9.0/10 |
| [Text Diff Tool](#2-text-diff-tool) | Advanced | 8.5/10 |
| [JSON Query Engine](#3-json-query-engine) | Advanced | 8.5/10 |
| [Graph Algorithms Toolkit](#4-graph-algorithms-toolkit) | Advanced | 9.0/10 |
| [Expression Parser & Calculator](#5-expression-parser--calculator) | Advanced | 9.0/10 |
| --- | --- | --- |
| [Hello Tkinter](#1-hello-tkinter) | Tkinter | 1.0/10 |
| [Interactive Text Toggle](#2-interactive-text-toggle) | Tkinter | 2.5/10 |
| [Click Counter GUI](#3-click-counter-gui) | Tkinter | 1.5/10 |
| [Simple Notepad GUI](#4-simple-notepad-gui) | Tkinter | 3.0/10 |
| [RGB Color Mixer](#5-rgb-color-mixer) | Tkinter | 3.0/10 |


## Beginner Projects

These projects are ideal for those new to Python. Each project includes a description, steps to follow, and tips for completing it.

### 1. Calculator

- **Difficulty**: 1.5/10

- **Description**: Build a simple calculator that performs basic arithmetic operations (`+`, `-`, `*`, `/`).

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/1_calculator.py

- **Steps**:
  1. Prompt the user for two numbers and an operator.
  2. Perform the chosen operation.
  3. Display the result.

- **Tips:**
    <details><summary>Tip 1:</summary>

  Use `input()` to get the user's input. Learn more from here: https://docs.python.org/3/library/functions.html#input

    </details>
    <details><summary>Tip 2:</summary>

  Use `variables` to store the user's input.

    </details>
    <details><summary>Tip 3:</summary>

  Use `conditional` statements to check for valid values, and perform certain operations. Learn more from here: https://www.w3schools.com/python/python_conditions.asp

    </details>
    <details><summary>Tip 4:</summary>

  Print out the result using `print()`. Learn more from here: https://docs.python.org/3/library/functions.html#print

    </details>

### 2. Number Guessing Game

- **Difficulty**: 2.0/10

- **Description**: Build a simple random number generator, where users have to submit their guesses as to what the number is. Accept a range within 10 of the random number. `[0 - 100]`

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/2_random_guesser.py

- **Steps**:
  1. Generate a random number within the range `0 - 100`.
  2. Prompt the user for a number input.
  3. Compare the input to a valid range within 10 of the random number.
  4. Display the result.

- **Tips:**
    <details><summary>Tip 1:</summary>

  Use the `random` module to generate a random number within the range.

    </details>
    <details><summary>Tip 2:</summary>

  Use `input()` to prompt the user for input.

    </details>
    <details><summary>Tip 3:</summary>

  Use `conditional` statements to check for valid values within the range of `10`. Learn more from here: https://www.w3schools.com/python/python_conditions.asp

    </details>
    <details><summary>Tip 4:</summary>

  Print out the result using `print()`. Learn more from here: https://docs.python.org/3/library/functions.html#print

    </details>

### 3. Password Generator

- **Difficulty**: 2.5/10

- **Description**: Build a simple password generator than can generate custom length passwords, from 8 up to 128 characters. Use uppercase, lowercase, symbols, and numbers.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/3_password_generator.py

- **Steps**:
  1. Define your password generator's maps or strings.
  2. Prompt the user for a number `[8 - 128]` input.
  3. Generate the password.
  4. Display the result.

- **Tips:**
    <details><summary>Tip 1:</summary>

  Use the `string` module for character sets like punctuation, letters or special characters.

    </details>
    <details><summary>Tip 2:</summary>

  Use `input()` to prompt the user for input.

    </details>
    <details><summary>Tip 3:</summary>

  Use a `loop` to generate the password up until the given length.

    </details>
    <details><summary>Tip 4:</summary>

  Print out the result using `print()`.

    </details>

### 4. Tip Calculator

- **Difficulty**: 1.5/10

- **Description**: Build a simple tip calculator, that calculates the tip based on the total and the desired percentage with splits.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/4_tip_calculator.py

- **Steps**:
  1. Get the total from the user.
  2. Get the tip percentage from the user.
  3. Get the amount of people who should split the bill.
  4. Calculate the tip.
  5. Display the result.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Get all inputs using `input()`.

    </details>
    <details><summary>Tip 2:</summary>

  Calculate the `tip_amount`, `new_total` and `splits_per_person` using basic arithmetic and math.

    </details>
    <details><summary>Tip 3:</summary>

  Print out the result using `print()`.

    </details>

### 5. Temperature Converter

- **Difficulty**: 1.5/10

- **Description**: Build a simple temperature converter that converts between Celsius and Fahrenheit.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/5_temperature_converter.py

- **Steps**:
  1. Prompt for the input unit (`C` or `F`) and a numeric temperature.
  2. Reject values below absolute zero for that unit (−273.15°C or −459.67°F).
  3. Convert to the other unit with the appropriate formula.
  4. Display the result, or a helpful message for invalid input.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use predefined formulas for accurate conversion between units.

    </details>
    <details><summary>Tip 2:</summary>

  Use `input()` to prompt the user for input.

    </details>
    <details><summary>Tip 3:</summary>

  Print out the result using `print()`.

    </details>

### 6. Palindrome Checker

- **Difficulty**: 1.5/10

- **Description**: Build a simple palindrome checker.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/6_palindrome_checker.py

- **Steps**:
  1. Prompt the user for a word.
  2. Reverse the string.
  3. Check if it is equal to the original.
  4. Display the result.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use `input()` for input.

    </details>
    <details><summary>Tip 2:</summary>

  You can easily reverse the string using array manipulation techniques. `[::-1]`

    </details>
    <details><summary>Tip 3:</summary>

  Print out the result using `print()`.

    </details>

### 7. Word Counter

- **Difficulty**: 2.0/10

- **Description**: Build a simple word counter.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/7_word_counter.py

- **Steps**:
  1. Prompt the user for a file path (TXT).
  2. Read the file path.
  3. Count the words in the read data.
  4. Display the result.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use `input()` for input.

    </details>
    <details><summary>Tip 2:</summary>

  Read the file using `read operations` (https://www.geeksforgeeks.org/how-to-read-from-a-file-in-python/) in Python.

    </details>
    <details><summary>Tip 3:</summary>

  Count the number of words using `split()` and `len()`.

    </details>
    <details><summary>Tip 4:</summary>

  Print out the result using `print()`.

    </details>

### 8. Text Encryption

- **Difficulty**: 2.5/10

- **Description**: Create a text encryption function with decryption as well.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/8_text_encryption.py

- **Steps**:
  1. Prompt the user for text and a password (to be used for encryption).
  2. Encrypt the text.
  3. Decrypt the text.
  4. Display the results.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use `input()` for input.

    </details>
    <details><summary>Tip 2:</summary>

  Use simple encryption methods like Caesar cipher.

    </details>
    <details><summary>Tip 3:</summary>

  Store the password in a variable to use it later during decryption.

    </details>
    <details><summary>Tip 4:</summary>

  Print out the results using `print()`.

    </details>

### 9. Countdown Timer

- **Difficulty**: 2.5/10

- **Description**: Create a countdown timer for seconds and minutes.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/9_countdown_timer.py

- **Steps**:
  1. Prompt the user for a time, in a specific format.
  2. Extract information from the provided time.
  3. Countdown.
  4. Display the results.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use `input()` for input.

    </details>
    <details><summary>Tip 2:</summary>

  Use simple string manipulation techniques to get the minutes and seconds from the provided time.

    </details>
    <details><summary>Tip 3:</summary>

  Use `time.sleep(1)` to count down in seconds.

    </details>
    <details><summary>Tip 4:</summary>

  Print out the results using `print()`.

    </details>

### 10. Rock Paper Scissors

- **Difficulty**: 2.5/10

- **Description**: Create a rock paper scissors game.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/10_rock_paper_scissors.py

- **Steps**:
  1. Prompt the user for a choice.
  2. Generate a random choice for the computer.
  3. Compare the choices.
  4. Display the results.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use `input()` for input.

    </details>
    <details><summary>Tip 2:</summary>

  Use `random.choice()` to generate a random choice for the computer.

    </details>
    <details><summary>Tip 3:</summary>

  Use `conditional` statements to compare the choices and determine the winner.

    </details>
    <details><summary>Tip 4:</summary>

  Print out the results using `print()`.

    </details>

### 11. Mad Libs Generator

- **Difficulty**: 2.0/10

- **Description**: Create a Mad Libs generator.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/11_mad_libs_generator.py

- **Steps**:
  1. Define a template for the Mad Libs story.
  2. Prompt the user for different types of words (noun, verb, adjective, etc.).
  3. Replace the placeholders in the template with the user's words.
  4. Display the completed Mad Libs story.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use `input()` for input.

    </details>
    <details><summary>Tip 2:</summary>

  Use string formatting to replace the placeholders in the template.

    </details>
    <details><summary>Tip 3:</summary>

  Create multiple templates for different stories.

    </details>
    <details><summary>Tip 4:</summary>

  Print out the results using `print()`.

    </details>

### 12. Dice Rolling Simulator

- **Difficulty**: 1.5/10

- **Description**: Create a dice rolling simulator.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/12_dice_rolling_simulator.py

- **Steps**:
  1. Prompt the user for the number of dice to roll.
  2. Roll the dice.
  3. Display the results.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use `input()` for input.

    </details>
    <details><summary>Tip 2:</summary>

  Use `random.randint()` to generate a random number between 1 and 6.

    </details>
    <details><summary>Tip 3:</summary>

  Use a `loop` to roll multiple dice.

    </details>
    <details><summary>Tip 4:</summary>

  Print out the results using `print()`.

    </details>

### 13. Hangman Game

- **Difficulty**: 3.5/10

- **Description**: Implement the classic Hangman game where the player guesses letters to reveal a hidden word.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/13_hangman_game.py
- **Steps**:
  1. Create a list of words for the game.
  2. Randomly select a word.
  3. Display the word with blanks for hidden letters.
  4. Allow the user to guess letters.
  5. Keep track of guessed letters and remaining attempts.
  6. Reveal letters in the word as they are guessed correctly.
  7. End the game when the word is guessed or attempts run out.
- **Tips:**

    <details><summary>Tip 1:</summary>

  Use `random.choice()` to select a random word from a list.

    </details>
    <details><summary>Tip 2:</summary>

  Use a `while` loop for the main game interactions.

    </details>
    <details><summary>Tip 3:</summary>

  Store guessed letters in a list to avoid repeat guesses and display them to the user.

    </details>
    <details><summary>Tip 4:</summary>

  Represent the hidden word as a list of characters or underscores, updating it as letters are guessed.

    </details>
    <details><summary>Tip 5:</summary>

  Keep a counter for incorrect guesses (attempts remaining).

    </details>

### 14. Address Book

- **Difficulty**: 4.0/10

- **Description**: A simple command-line contact manager.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/14_address_book.py
- **Steps**:
  1. Create functions to add, view, and delete contacts.
  2. Store contacts in a file (e.g., JSON).
  3. Create a main loop to interact with the user.
  4. Check for an existing contact with the same name before saving.
- **Tips:**

    <details><summary>Tip 1:</summary>

  Use a dictionary to store contact information.

    </details>
    <details><summary>Tip 2:</summary>

  Use the `json` module to save and load contacts from a file.

    </details>
    <details><summary>Tip 3:</summary>

  Never overwrite a contact silently. Check whether the name already exists and ask the user what to do: overwrite it, cancel, or keep both by saving the new contact under an incremented name like `Rani (2)`, `Rani (3)`, and so on.

  Thanks to [@SVarnavi06](https://github.com/SVarnavi06) for pointing out the silent overwrite bug in [issue #18](https://github.com/Infinitode/Python-Projects/issues/18)!

    </details>

### 15. Pomodoro Timer

- **Difficulty**: 3.0/10

- **Description**: A time management tool to help you stay focused.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/15_pomodoro_timer.py
- **Steps**:
  1. Create a function to run a countdown timer.
  2. Prompt the user for work and break durations.
  3. Alternate between work and break sessions.
- **Tips:**

    <details><summary>Tip 1:</summary>

  Use the `time` module to pause execution.

    </details>
    <details><summary>Tip 2:</summary>

  Use a loop to alternate between work and break sessions.

    </details>

### 16. Budget Tracker

- **Difficulty**: 4.5/10

- **Description**: A tool to track your income and expenses.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/16_budget_tracker.py
- **Steps**:
  1. Create functions to add income and expenses.
  2. Store transactions in a file (e.g., JSON).
  3. Calculate and display the current balance.
- **Tips:**

    <details><summary>Tip 1:</summary>

  Use lists of dictionaries to store income and expense transactions.

    </details>
    <details><summary>Tip 2:</summary>

  Use the `json` module to save and load transaction data.

    </details>

### 17. File Sorter

- **Difficulty**: 3.5/10

- **Description**: Create a script that organizes files in a directory into subfolders based on their file type (e.g., .txt files go into a "Text" folder, .jpg files go into an "Images" folder).

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/17_file_sorter.py

- **Steps**:
  1. Prompt the user for the directory path to organize.
  2. Scan the directory for all files.
  3. For each file, get its extension (e.g., `.txt`, `.jpg`).
  4. Create a subfolder corresponding to the file type if it doesn't already exist.
  5. Move the file into the appropriate subfolder.
  6. Display a summary of the actions taken.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use the `os` module to interact with the file system, such as listing files (`os.listdir()`), creating directories (`os.mkdir()`), and moving files (`os.rename()`).

    </details>
    <details><summary>Tip 2:</summary>

  The `pathlib` module is a modern and more object-oriented alternative to `os.path` for handling filesystem paths.

    </details>
    <details><summary>Tip 3:</summary>

  Use a dictionary to map file extensions to folder names (e.g., `{".txt": "Text", ".jpg": "Images"}`).

    </details>
    <details><summary>Tip 4:</summary>

  Remember to handle cases where a file has no extension or you want to ignore certain files/directories.

    </details>

### 18. Text Reverser

- **Difficulty**: 1.0/10

- **Description**: Create a function that takes a string and returns it in reverse order.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/18_text_reverser.py

- **Steps**:
  1. Prompt the user to enter a string.
  2. Create a function that takes the string as an argument.
  3. Inside the function, reverse the string.
  4. Return and display the reversed string.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Python's string slicing is a very concise way to reverse a string: `my_string[::-1]`.

    </details>
    <details><summary>Tip 2:</summary>

  You could also use a loop to iterate through the string from end to start and build the new string.

    </details>
    <details><summary>Tip 3:</summary>

  Wrap your logic in a function to make it reusable.

    </details>

### 19. Simple Quiz Game

- **Difficulty**: 2.5/10

- **Description**: Create a small program that asks multiple-choice questions from a predefined list and keeps score.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/19_simple_quiz_game.py

- **Steps**:
  1. Create a list of questions, with options and the correct answer for each.
  2. Initialize a score variable to zero.
  3. Loop through the questions, displaying each one to the user.
  4. Prompt the user for their answer and check if it's correct.
  5. Update the score if the answer is correct.
  6. At the end of the quiz, display the final score.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use a list of dictionaries to store your questions, where each dictionary contains the question, options, and the correct answer.

    </details>
    <details><summary>Tip 2:</summary>

  Use a `for` loop to iterate through your list of questions.

    </details>
    <details><summary>Tip 3:</summary>

  Keep track of the player's score in a variable that you increment for each correct answer.

    </details>

### 20. Prime Number Generator

- **Difficulty**: 2.5/10

- **Description**: Create a small program that finds and prints all prime numbers up to a user-specified limit.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/20_prime_number_generator.py

- **Steps**:
  1. Prompt the user for an upper limit (a number).
  2. Create a function to check if a number is prime.
  3. Loop from 2 up to the user-specified limit.
  4. For each number, use your function to check if it's prime.
  5. Print all the numbers that are identified as prime.

- **Tips:**

    <details><summary>Tip 1:</summary>

  A prime number is a number greater than 1 that has no positive divisors other than 1 and itself.

    </details>
    <details><summary>Tip 2:</summary>

  To check if a number `n` is prime, you only need to check for divisors up to the square root of `n`.

    </details>
    <details><summary>Tip 3:</summary>

  Consider edge cases like 0, 1, and 2.

    </details>

### 21. Fibonacci Sequence

- **Difficulty**: 2.0/10

- **Description**: Create a function that generates the Fibonacci sequence up to a certain number of terms.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/21_fibonacci_sequence.py

- **Steps**:
  1. Prompt the user for the number of terms to generate.
  2. Create a function that takes the number of terms as an argument.
  3. Generate the Fibonacci sequence up to that number.
  4. Return and display the sequence.

- **Tips:**

    <details><summary>Tip 1:</summary>

  The Fibonacci sequence starts with 0 and 1. Each subsequent number is the sum of the two preceding ones (e.g., 0, 1, 1, 2, 3, 5, 8...).

    </details>
    <details><summary>Tip 2:</summary>

  Use a loop and two variables to keep track of the last two numbers in the sequence to calculate the next one.

    </details>
    <details><summary>Tip 3:</summary>

  Handle edge cases, such as a user requesting 0 or 1 term.

    </details>

### 22. Email Slicer

- **Difficulty**: 1.5/10

- **Description**: A simple tool that takes an email address and extracts the username and domain name.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/22_email_slicer.py
- **Steps**:
  1. Prompt the user for an email address.
  2. Use string slicing to find the "@" symbol.
  3. Separate the string into a username and a domain.
  4. Display the results.
- **Tips:**

    <details><summary>Tip 1:</summary>

  Use `input()` to get user input. The `.strip()` method is useful for removing leading/trailing whitespace.

    </details>
    <details><summary>Tip 2:</summary>

  String indexing (e.g., `email.index("@")`) can find the position of a specific character.

    </details>
    <details><summary>Tip 3:</summary>

  Slicing (e.g., `my_string[:5]`) is a great way to extract parts of a string.

    </details>

### 23. BMI Calculator

- **Difficulty**: 1.5/10

- **Description**: A program that calculates a person's Body Mass Index (BMI) based on their height and weight.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/23_bmi_calculator.py
- **Steps**:
  1. Prompt the user for their weight (in kg) and height (in meters).
  2. Calculate the BMI using the formula: `weight / (height ** 2)`.
  3. Display the calculated BMI.
  4. Provide a basic interpretation of the result (e.g., underweight, normal, overweight).
- **Tips:**

    <details><summary>Tip 1:</summary>

  Use `float(input())` to convert user input into a number that can have decimal points.

    </details>
    <details><summary>Tip 2:</summary>

  The power operator in Python is `**`.

    </details>
    <details><summary>Tip 3:</summary>

  Use `if/elif/else` statements to check the BMI range and provide the correct interpretation.

    </details>

### 24. Currency Converter

- **Difficulty**: 2.5/10

- **Description**: A simple tool to convert between a few currencies using fixed exchange rates.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/24_currency_converter.py
- **Steps**:
  1. Define a dictionary with fixed exchange rates (e.g., relative to a base currency like USD).
  2. Prompt the user for the amount, the source currency, and the target currency.
  3. Perform the conversion calculation.
  4. Display the final converted amount.
- **Tips:**

    <details><summary>Tip 1:</summary>

  A dictionary is a great way to store the currency exchange rates.

    </details>
    <details><summary>Tip 2:</summary>

  To make the logic simpler, first convert the input amount to a common base currency (like USD), and then convert that base amount to the final target currency.

    </details>
    <details><summary>Tip 3:</summary>

  Use the `.upper()` method on the currency input from the user to make the dictionary lookup case-insensitive.

    </details>

### 25. Task Tracker

- **Difficulty**: 3.0/10

- **Description**: A simple command-line interface to add, view, and remove tasks from a list.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/25_task_tracker.py
- **Steps**:
  1. Create functions to add, view, and delete tasks.
  2. Use a loop to keep the program running until the user exits.
  3. Display a menu of options to the user.
- **Tips:**
    <details><summary>Tip 1:</summary>

  Use a list to store the tasks.

    </details>
    <details><summary>Tip 2:</summary>

  Use `enumerate()` to display the indices of the tasks for easier deletion.

    </details>

### 26. Unit Converter

- **Difficulty**: 2.5/10

- **Description**: A tool to convert between different units of length (meters to feet) and weight (kilograms to pounds).
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/26_unit_converter.py
- **Steps**:
  1. Define conversion factors for different units.
  2. Prompt the user for the value and units to convert.
  3. Perform the conversion and display the result.
- **Tips:**
    <details><summary>Tip 1:</summary>

  Use a dictionary to store conversion factors relative to a base unit.

    </details>
    <details><summary>Tip 2:</summary>

  Use `float(input())` to handle decimal values.

    </details>

### 27. Leap Year Checker

- **Difficulty**: 1.5/10

- **Description**: A program that determines if a given year is a leap year based on calendar rules.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/27_leap_year_checker.py
- **Steps**:
  1. Prompt the user for a year.
  2. Apply the leap year logic (divisible by 4, but not by 100 unless divisible by 400).
  3. Display the result.
- **Tips:**
    <details><summary>Tip 1:</summary>

  Use nested `if` statements or logical operators to check the conditions.

    </details>
    <details><summary>Tip 2:</summary>

  Remember that years like 1900 were not leap years, but 2000 was.

    </details>

### 28. Odd or Even Checker

- **Difficulty**: 0.5/10

- **Description**: Build a simple program that checks if a user-provided number is odd or even.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/28_odd_or_even.py

- **Steps**:
  1. Prompt the user for a number.
  2. Use the modulo operator (%) to check the remainder when divided by 2.
  3. Display whether the number is odd or even.

- **Tips:**
    <details><summary>Tip 1:</summary>

  Use `input()` to get user input and `int()` to convert it to an integer.

    </details>
    <details><summary>Tip 2:</summary>

  A number is even if `number % 2 == 0`, otherwise it is odd.

    </details>

### 29. Multiplication Table Generator

- **Difficulty**: 0.5/10

- **Description**: Build a program that generates a multiplication table for a given number.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/29_multiplication_table.py

- **Steps**:
  1. Prompt the user for a number.
  2. Prompt the user for the range of the table (default to 10).
  3. Use a loop to calculate and display the multiplication results.

- **Tips:**
    <details><summary>Tip 1:</summary>

  Use a `for` loop with `range()` to iterate through the table.

    </details>
    <details><summary>Tip 2:</summary>

  You can use f-strings to format the output nicely: `print(f"{number} x {i} = {number * i}")`.

    </details>

### 30. Simple Interest Calculator

- **Difficulty**: 0.5/10

- **Description**: Build a simple interest calculator that takes principal, rate, and time as input.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/30_simple_interest_calculator.py

- **Steps**:
  1. Prompt the user for the principal amount, interest rate, and time in years.
  2. Use the formula `(P * R * T) / 100` to calculate simple interest.
  3. Display the calculated interest and the total amount.

- **Tips:**
    <details><summary>Tip 1:</summary>

  Use `float(input())` to handle decimal values for currency and rates.

    </details>
    <details><summary>Tip 2:</summary>

  Remember that the rate is usually expressed as a percentage, so divide by 100 in your formula.

    </details>

### 31. Anagram Checker

- **Difficulty**: 1.0/10

- **Description**: Build a simple anagram checker that checks if two words or phrases are anagrams of each other.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/31_anagram_checker.py

- **Steps**:
  1. Prompt the user for two words or phrases.
  2. Process and sanitize both inputs (remove spaces, convert to lowercase).
  3. Check if the sorted characters of both strings are equal.
  4. Display the result.

- **Tips:**
    <details><summary>Tip 1:</summary>

  Use string cleaning techniques such as `.split()` and `.join()` to strip out all whitespaces.

    </details>
    <details><summary>Tip 2:</summary>

  Use the built-in `sorted()` function in Python to sort the characters of each string.

    </details>

### 32. Acronym Generator

- **Difficulty**: 1.0/10

- **Description**: Build a simple acronym generator that takes a phrase and extracts the first letter of each word to form an acronym.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/32_acronym_generator.py

- **Steps**:
  1. Prompt the user for a phrase.
  2. Split the phrase into individual words.
  3. Extract the first letter of each alphabetic word and convert it to uppercase.
  4. Display the generated acronym.

- **Tips:**
    <details><summary>Tip 1:</summary>

  Use the `.split()` method on a string to break it up into a list of words.

    </details>
    <details><summary>Tip 2:</summary>

  Use `.isalpha()` to ensure you only extract acronym letters from words starting with alphabet characters.

    </details>

### 33. Vowel & Consonant Counter

- **Difficulty**: 1.0/10

- **Description**: Build a simple program that analyzes a text string and counts the total number of vowels, consonants, digits, and special characters.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/33_vowel_counter.py

- **Steps**:
  1. Prompt the user for a text string input.
  2. Loop through each character and check if it is a vowel, consonant, digit, or special character.
  3. Maintain count totals for each character category.
  4. Display the character breakdown summary.

- **Tips:**
    <details><summary>Tip 1:</summary>

  Use a string containing all vowels (`"aeiouAEIOU"`) for clean membership testing using `in`.

    </details>
    <details><summary>Tip 2:</summary>

  Use `.isalpha()` and `.isdigit()` methods to check character types easily.

    </details>

### 34. Roman Numeral Converter

- **Difficulty**: 2.0/10

- **Description**: Build a program that converts standard integers to Roman numerals and Roman numerals back to integers.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Beginner/34_roman_numeral_converter.py

- **Steps**:
  1. Prompt the user to choose between Integer-to-Roman or Roman-to-Integer conversion.
  2. For Integer-to-Roman: Map integer values to Roman symbols in descending order and iterate to subtract values.
  3. For Roman-to-Integer: Sum or subtract symbol values, then convert the result back to Roman to reject invalid forms such as `IIII` or `IC`.
  4. Accept only canonical numerals representing integers from 1 to 3999, then display the result.

- **Tips:**
    <details><summary>Tip 1:</summary>

  Store mappings in ordered tuples or dictionaries (e.g., `[(1000, 'M'), (900, 'CM'), ...]`) to handle subtractive pairs like IV, IX, XL, XC, CD, CM easily.

    </details>
    <details><summary>Tip 2:</summary>

  Process Roman numeral strings from right to left using `reversed()` to compare current vs. previous character values.

    </details>

### 35. Grade Calculator

- **Difficulty**: 2.0/10
- **Description**: Enter test scores and calculate their average and letter grade (A: 90+, B: 80+, C: 70+, D: 60+, F: below 60).
- **Solution**: [Beginner/35_grade_calculator.py](Beginner/35_grade_calculator.py)
- **Run**: `python Beginner/35_grade_calculator.py`
- **Steps**:
  1. Prompt for scores from 0 to 100, one at a time; finish with a blank line.
  2. Reject nonnumeric and out-of-range entries without stopping the program.
  3. Compute the average and assign a letter grade using conditional statements.
  4. Print the result, or explain that no scores were entered.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Store valid scores in a list, then divide `sum(scores)` by `len(scores)` only when the list is nonempty.

  </details>

### 36. Password Strength Checker

- **Difficulty**: 2.5/10
- **Description**: Score a password from 0 to 100, estimate its entropy in bits, and explain exactly what makes it weak -- common passwords, repeated characters, keyboard runs, sequences, dates, and missing character types.
- **Solution**: [Beginner/36_password_strength_checker.py](Beginner/36_password_strength_checker.py)
- **Run**: `python Beginner/36_password_strength_checker.py` (add `--password "Tr0ub4dor&3"` to skip the prompt, or `--test` for the self-checks).
- **Steps**:
  1. Work out the character pool size (lower case, upper case, digits, symbols) the password draws from.
  2. Estimate entropy as `length * log2(pool)`.
  3. Subtract points for patterns a cracker tries first: dictionary words, `aaa` runs, `qwerty`, `abc`/`321` sequences, four-digit PINs, and years.
  4. Map the remaining score to a label from Very Weak to Very Strong and list concrete improvement tips.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Length beats complexity: a long passphrase from a big pool has more entropy than a short string with one symbol swapped in.

  </details>

  <details><summary>Tip 2:</summary>

  Return a dict from the analysis function and print it separately -- the scoring is then easy to unit test and to reuse in a web form or password manager.

  </details>

### 37. Number to Words

- **Difficulty**: 3.0/10
- **Description**: Spell out numbers in English, the way you would read them aloud: `42` becomes "forty-two", `1234` becomes "one thousand two hundred thirty-four", and `3.14` becomes "three point one four". Also handles negative numbers, British "and", and ordinals (1st -> "first").
- **Solution**: [Beginner/37_number_to_words.py](Beginner/37_number_to_words.py)
- **Run**: `python Beginner/37_number_to_words.py --number 1234` (add `--british` for "one thousand two hundred and thirty-four", `--ordinal` for "one thousand two hundred thirty-fourth", or `--test`).
- **Steps**:
  1. Spell the numbers 0-19 from a lookup table and 20-99 from a tens table plus `-`.
  2. Split a big number into groups of three digits and spell each group, adding "thousand", "million", and so on.
  3. Split decimals at the point and read the digits after it one by one.
  4. Build ordinals by changing only the last word, with special cases for first, second, third, fifth, eighth, ninth, and twelfth.
- **Tips**:
  <details><summary>Tip 1:</summary>

  `divmod(number, 1000)` peels off groups of three digits one at a time, which keeps the code short no matter how long the number is.

  </details>

  <details><summary>Tip 2:</summary>

  The teens are the exception to every rule -- handle 10-19 before you touch the tens table, or you will get "one ten".

  </details>

### 38. Word Frequency Counter

- **Difficulty**: 3.0/10
- **Description**: Read a piece of text from the command line, a file, or a pipe, then count how often each word appears and draw the top results as a horizontal bar chart, along with simple reading statistics.
- **Solution**: [Beginner/38_word_frequency_counter.py](Beginner/38_word_frequency_counter.py)
- **Run**: `python Beginner/38_word_frequency_counter.py --file poem.txt --top 10` (or `--text "the cat and the hat"`, or pipe text in with `--stdin`; add `--test`).
- **Steps**:
  1. Split the text on whitespace and lower-case every word.
  2. Strip punctuation from the edges of each word but keep apostrophes inside it, so `don't` stays intact.
  3. Count the words with `collections.Counter` and take the `most_common()` slice.
  4. Scale each bar length to the highest count and pad the word column so the chart lines up.
- **Tips**:
  <details><summary>Tip 1:</summary>

  `Counter.most_common(n)` already sorts by count, so you rarely need to sort anything yourself.

  </details>

  <details><summary>Tip 2:</summary>

  Use `string.punctuation` and remove `'` from it once, instead of writing your own list of symbols by hand.

  </details>

### 39. Coin Change Counter

- **Difficulty**: 4.0/10
- **Description**: Work out the fewest coins needed to make an amount of change, then compare the greedy answer with the guaranteed-optimal answer from dynamic programming -- and see exactly how greedy fails for some coin sets.
- **Solution**: [Beginner/39_coin_change_counter.py](Beginner/39_coin_change_counter.py)
- **Run**: `python Beginner/39_coin_change_counter.py --amount 263` (amounts are in the smallest unit, such as pence; try `--amount 40 --coins 1 20 25`, or `--test`).
- **Steps**:
  1. Write the greedy solution: take as many of the biggest coin as fit, then move down.
  2. Build a `best` table where `best[i]` is the fewest coins that make `i`, filling it one value at a time.
  3. Record which coin was used last for each value, then walk backwards to rebuild the actual coins.
  4. Print both answers and point out when greedy used extra coins.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Greedy is only correct when each coin is a multiple of the one below it (1, 2, 5, 10, ...). With coins 1, 20, and 25, making 40 greedily takes sixteen coins but 20 + 20 takes just two.

  </details>

  <details><summary>Tip 2:</summary>

  The `last_coin` array is the trick that turns a "minimum cost" table into an actual list of coins -- without it you know the count but not the answer.

  </details>

### 40. Nim Game (Unbeatable Computer)

- **Difficulty**: 4.5/10
- **Description**: Play Nim against a computer that is mathematically unbeatable. The winning strategy comes from binary arithmetic: XOR all the pile sizes together and always leave your opponent a position where that XOR is zero. Includes a misère mode where taking the last object loses.
- **Solution**: [Beginner/40_nim_game.py](Beginner/40_nim_game.py)
- **Run**: `python Beginner/40_nim_game.py --piles 3 4 5` (add `--computer-first`, `--misere`, `--seed 7`, or `--test`).
- **Steps**:
  1. Store the piles as a list of sizes and print each one as a row of `o` characters.
  2. Compute the nim-sum with `^` (XOR) across all piles.
  3. If the nim-sum is not zero, find the pile where `pile ^ nim_sum` is smaller and shrink it to that value -- this always hands over a zero nim-sum.
  4. Alternate turns, applying and validating removes, and stop when the last object is taken.
- **Tips**:
  <details><summary>Tip 1:</summary>

  A zero nim-sum means "the player to move loses with perfect play". Every winning move is a move that makes it zero again -- there is always one when it is non-zero.

  </details>

  <details><summary>Tip 2:</summary>

  Misère play flips the endgame: once every pile is size 0 or 1, you want to leave an odd number of objects, not zero.

  </details>

> [!NOTE]
> Working code solutions are in the `/Beginner` folder.

## Intermediate Projects

These projects are ideal for those with experience in Python. Each project includes a description, steps to follow, and tips for completing it.

### 1. Tic Tac Toe

- **Difficulty**: 6.0/10

- **Description**: Build a tic tac toe board, with it's own algorithm for winning and countering player moves.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/1_tic_tac_toe.py

- **Steps**:
  1. Create the board (3x3 grid) and other logic (handling invalid moves, etc.)
  2. Handle player and computer moves, including ties, wins and losses.
  3. Display the board and start the game.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Use functions for repetitive tasks.

    </details>
    <details><summary>Tip 2:</summary>

  Create an algorithm that not only chooses certain priority positions on the board, but also counters player moves.

    </details>
    <details><summary>Tip 3:</summary>

  Add error handling and retries if a player chooses a place on the board that is already occupied.

    </details>

### 2. Text-based Adventure Game

- **Difficulty**: 5.5/10

- **Description**: An interactive fiction game where you can explore and make choices.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/2_adventure_game.py
- **Steps**:
  1. Create a story with different rooms and choices.
  2. Use functions to represent different parts of the story.
  3. Get user input to navigate through the story.
- **Tips:**

    <details><summary>Tip 1:</summary>

  Use a dictionary to define the game world, with rooms, descriptions, and choices.

    </details>
    <details><summary>Tip 2:</summary>

  Use a loop to keep the game running until the player reaches an end state.

    </details>

### 3. Sudoku Solver

- **Difficulty**: 8.5/10

- **Description**: A program that can solve a partially completed Sudoku puzzle using a backtracking algorithm.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/3_sudoku_solver.py

- **Steps**:
  1. Represent the Sudoku board (e.g., a 9x9 2D list, with 0 for empty cells).
  2. Create a function to find the next empty cell on the board.
  3. Create a function to check if placing a number in a cell is valid (obeys row, column, and 3x3 box rules).
  4. Implement the backtracking algorithm to recursively try numbers and solve the puzzle.
  5. Display the initial and solved boards.

- **Tips:**

    <details><summary>Tip 1:</summary>

  Backtracking involves trying a possibility, seeing if it leads to a solution, and if not, undoing it (backtracking) to try another.

    </details>
    <details><summary>Tip 2:</summary>

  A helper function like `is_valid(board, number, position)` is essential for checking the rules of Sudoku.

    </details>
    <details><summary>Tip 3:</summary>

  Recursion is a natural fit for this problem. The base case for the recursion is when the board has no empty cells left.

    </details>

### 4. Basic Sorting Algorithms

- **Difficulty**: 6.5/10

- **Description**: Write your own functions to implement sorting algorithms like Bubble Sort, Selection Sort, or Insertion Sort.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/4_sorting_algorithms.py

- **Steps**:
  1. Create a list of unsorted numbers.
  2. Implement a function for Bubble Sort.
  3. Implement a function for Selection Sort.
  4. Implement a function for Insertion Sort.
  5. For each algorithm, pass a copy of the unsorted list to the function and display the sorted result.

- **Tips:**

    <details><summary>Tip 1:</summary>

  **Bubble Sort**: Repeatedly step through the list, compare adjacent elements, and swap them if they are in the wrong order.

    </details>
    <details><summary>Tip 2:</summary>

  **Selection Sort**: Repeatedly find the minimum element from the unsorted part and put it at the beginning.

    </details>
    <details><summary>Tip 3:</summary>

  **Insertion Sort**: Build the final sorted array one item at a time, inserting each new item into its proper place.

    </details>

### 5. Prime Number Sieve

- **Difficulty**: 5.0/10

- **Description**: A program that uses the Sieve of Eratosthenes algorithm to efficiently find all prime numbers up to a given limit.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/5_prime_sieve.py

- **Steps**:
  1. Prompt the user for an upper limit.
  2. Create a boolean list (a "sieve") of size `limit + 1`, initially setting all entries to `True`.
  3. Mark 0 and 1 as not prime (`False`).
  4. Iterate from 2 up to the square root of the limit. If a number is prime (still `True`), mark all of its multiples as not prime (`False`).
  5. Extract all numbers that are still marked as `True` and display them.

- **Tips:**

    <details><summary>Tip 1:</summary>

  The Sieve of Eratosthenes is much more efficient for finding all primes up to a limit than checking each number individually.

    </details>
    <details><summary>Tip 2:</summary>

  You only need to iterate your main loop up to `sqrt(limit)` because any composite number `n` will have a prime factor less than or equal to `sqrt(n)`.

    </details>

### 6. Basic Caesar Cipher

- **Difficulty**: 4.5/10

- **Description**: A program that can encrypt and decrypt a message using a simple shifting algorithm.

- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/6_caesar_cipher.py

- **Steps**:
  1. Prompt the user for a message, a shift key (an integer), and whether to encrypt or decrypt.
  2. Create a function that takes the message, key, and mode as input.
  3. Inside the function, iterate through each character of the message.
  4. If the character is a letter, shift it by the key amount, wrapping around the alphabet if necessary (e.g., 'Z' shifted by 2 becomes 'B').
  5. Preserve the case (uppercase/lowercase) and leave non-alphabetic characters unchanged.
  6. Return and display the resulting message.

- **Tips:**

    <details><summary>Tip 1:</summary>

  The modulo operator (`%`) is perfect for handling the "wrap-around" logic for the alphabet. `(char_position + shift) % 26`.

    </details>
    <details><summary>Tip 2:</summary>

  The `string` module (`string.ascii_lowercase`, `string.ascii_uppercase`) can provide you with the alphabet, so you don't have to type it out yourself.

    </details>
    <details><summary>Tip 3:</summary>

  To decrypt, you can simply use the same function but with a negative shift key.

    </details>

### 7. Bank Account Simulator (OOP)

- **Difficulty**: 5.5/10

- **Description**: An object-oriented project using classes to simulate basic banking operations like deposits, withdrawals, and balance checks.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/7_bank_account.py
- **Steps**:
  1. Define an `Account` class with attributes for owner and balance.
  2. Implement methods for `deposit`, `withdraw`, and displaying account information.
  3. Create a main loop to interact with the account.
- **Tips:**
    <details><summary>Tip 1:</summary>

  Use the `__init__` method to initialize account attributes.

    </details>
    <details><summary>Tip 2:</summary>

  The `__str__` method is useful for defining how the object should be printed.

    </details>

### 8. File Metadata Extractor

- **Difficulty**: 5.0/10

- **Description**: A script that recursively walks through a directory and lists file names, sizes, and modification dates.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/8_file_metadata.py
- **Steps**:
  1. Use the `os.walk()` function to traverse the directory tree.
  2. Use `os.stat()` to retrieve metadata for each file.
  3. Use the `time` module to format the modification date.
- **Tips:**
    <details><summary>Tip 1:</summary>

  `os.path.join()` is the safest way to construct file paths across different operating systems.

    </details>
    <details><summary>Tip 2:</summary>

  `time.ctime()` is a quick way to convert a timestamp into a human-readable string.

    </details>

### 9. CSV to JSON Converter

- **Difficulty**: 4.5/10

- **Description**: A utility that reads data from a CSV file and converts it into a formatted JSON file.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/9_csv_to_json.py
- **Steps**:
  1. Use the `csv` module to read data from a CSV file.
  2. Store the data in a list of dictionaries.
  3. Use the `json` module to write the list to a JSON file with indentation.
- **Tips:**
    <details><summary>Tip 1:</summary>

  `csv.DictReader` is perfect for automatically using the CSV header as keys for your dictionaries.

    </details>
    <details><summary>Tip 2:</summary>

  Setting `indent=4` in `json.dump()` makes the resulting JSON file much easier to read.

    </details>

### 10. Fractal Creator

- **Difficulty**: 6.5/10

- **Description**: A program that generates fractal patterns (such as the Mandelbrot Set or Sierpinski Triangle) using terminal text output (ASCII art) with interactive options.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/10_fractal_creator.py
- **Steps**:
  1. Present the user with fractal options (Mandelbrot or Sierpinski).
  2. Get custom parameters from the user (such as dimensions or max iterations).
  3. Generate the fractal points using complex numbers or bitwise logic.
  4. Display the completed fractal structure in the terminal using characters.
- **Tips:**
    <details><summary>Tip 1:</summary>

  The Mandelbrot set operates over a grid of complex coordinates. Keep track of how real and imaginary parts map to row and column offsets.

    </details>
    <details><summary>Tip 2:</summary>

  Bitwise calculations like `x & (y - x)` are an elegant way to determine Sierpinski coordinates.

    </details>

### 11. File explorer

- **Difficulty**: 6.5/10
- **Description**: CLI file explorer with navigation.
- **Solution**: https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/11_file_explorer.py. Original contribution: https://github.com/Ericwasepic127/Python-Projects/blob/main/Intermediate/43_file_explorer.py
- **Steps**:
  1. Use the os module to list items in the current directory and get the current directory.
  2. Use a while loop to prompt for where to go.
  3. Print back what's inside, with sorting by files and folders.
  4. Create an input asking where to go next from the filtered folders.
- **Tips:**
    <details><summary>Tip 1:</summary>

  `os.listdir` returns a list that has all files & folders in the current or given (`os.listdir("/path/")`) directory.

    </details>
    <details><summary>Tip 2:</summary>

  `os.path.isfile` determines whether it file or not; if it is a file, it returns `True`; if not, return `False`.

    </details>

### 12. File viewer
- **Difficulty**: 4.5/10
- **Description**: Prompt the user for a filename and print the contents of the specified file. Ensure the program handles errors gracefully to avoid crashes. The program should run in an infinite loop until the user decides to exit.
- **Solution**: [GitHub Repository](https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/12_file_viewer.py) - [Original Source](https://github.com/Ericwasepic127/Python-Projects/blob/main/Beginner/44_file_viewer.py)
- **Steps**:
  1. Prompt the user for a filename.
  2. Check if the file exists: If it does not exist, inform the user with a "File Not Found" message. Ensure to check for directories as well.
  3. Attempt to read the file. If a permission error occurs, notify the user with an "Operation Not Permitted" message.
  4. Repeat the process by returning to step 1, unless the user presses Ctrl-C (KeyboardInterrupt, SIGINT) or types "exit" when prompted for the filename.
- **Tips**:
  <details><summary>Tip 1:</summary>
  
  Create a reusable function to streamline the code and enhance readability.
  
  </details>
  
  <details><summary>Tip 2:</summary>
  
  Utilize `os.path.isfile` to verify that the file exists and is not a directory.
  
  </details>
  
  <details><summary>Tip 3:</summary>
  
  Use the `open` function for file operations. Note that it raises a `PermissionError` when access is denied. Implement try/except blocks to catch this exception and inform the user accordingly.
  
  </details>

### 13. JSON Reader
- **Difficulty**: 5/10
- **Description**: Prompt the user for a JSON filename and print the contents of the specified file in a readable key-value format. Ensure the program handles errors gracefully to avoid crashes. The program should run in an infinite loop until the user decides to exit.
- **Solution**: [GitHub Repository](https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/13_json_reader.py) - Original version by [Ericwasepic127](https://github.com/Ericwasepic127/Python-Projects/).
- **Steps**:
  1. Prompt the user for a filename.
  2. Check if the file exists and is a file: If it does not exist, inform the user with a "File Not Found" message. Ensure to check for directories as well.
  3. Attempt to read and parse the file as JSON. If the JSON is invalid, notify the user with an "Invalid JSON Format" message. If a permission error occurs, notify the user with an "Operation Not Permitted" message.
  4. If parsing is successful, iterate through the data: If it's a dictionary, print each Name and Value pair. If it's a list, print each item with its index.
  5. Repeat the process by returning to step 1, unless the user presses Ctrl-C (KeyboardInterrupt, SIGINT) or types "exit" when prompted for the filename.
- **Tips**:
  <details><summary>Tip 1:</summary>
  
  Create a reusable function `read_json()` to handle file validation and JSON parsing separately to streamline the code and enhance readability.
  
  </details>
  
  <details><summary>Tip 2:</summary>
  
  Utilize `os.path.isfile` to verify that the file exists and is not a directory, and use `json.load()` inside a try/except block to catch `json.JSONDecodeError`.
  
  </details>
  
  <details><summary>Tip 3:</summary>
  
  Use `repr()` or `!r` formatting when printing keys and values to preserve data types, and check if the loaded JSON is a dict before calling `.items()` to support lists as well.
  
  </details>


### 14. Alarm
- **Difficulty**: 5/10
- **Description**: Prompt the user to input a target hour and minute, then continuously calculate and display a live countdown until the alarm triggers. Ensure the program handles invalid time inputs gracefully and cleans up neatly when interrupted.
- **Solution**: [GitHub Repository](https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/14_alarm.py) - Original version by [Ericwasepic127](https://github.com/Ericwasepic127/Python-Projects/).
- **Steps**:
  1. Prompt the user for an hour (0–23) and minute (0–59), validating that the inputs are valid integers within the appropriate ranges.
  2. Ask the user to confirm the target alarm time before starting the clock loop.
  3. Get the current local time and calculate the total second difference between the current time and the target alarm time. If the target time has already passed today, adjust the calculation to target the same time tomorrow.
  4. Display a live, updated countdown in the terminal (`HH:MM:SS`) using carriage return formatting (`\r`) so the counter updates in place every second.
  5. Trigger an auditory or visual alert when the remaining time reaches zero, or exit gracefully if the user terminates the program using `Ctrl-C` (`KeyboardInterrupt`).
- **Tips**:
  <details><summary>Tip 1:</summary>
  
  Create reusable helper functions (`get_hour()`, `get_min()`) with `while True` loops to re-prompt the user until valid inputs are provided, avoiding deep recursion risks.
  
  </details>
  
  <details><summary>Tip 2:</summary>
  
  Convert both the current time and target alarm time into total elapsed seconds from midnight. Subtracting these values makes calculating hours, minutes, and seconds remaining straightforward using integer division (`//`) and modulo (`%`).
  
  </details>
  
  <details><summary>Tip 3:</summary>
  
  Use `time.sleep(1)` inside your main loop to pause execution for one second per iteration, preventing the loop from consuming unnecessary CPU resources while polling.
  
  </details>


### 15. Markdown to HTML Converter
- **Difficulty**: 5.0/10
- **Description**: A tool that converts basic Markdown syntax (headers, bold, italic, code blocks, inline code, and unordered lists) into formatted HTML code.
- **Solution**: [GitHub Repository](https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/15_markdown_to_html_converter.py)
- **Steps**:
  1. Read Markdown text or input.
  2. Parse line-by-line using regular expressions to detect headers, list items, and code blocks.
  3. Apply inline regex replacements for bold, italic, and inline code formatting.
  4. Wrap elements in appropriate HTML tags (`<h1>`-`<h6>`, `<ul>`/`<li>`, `<pre><code>`, `<p>`).
  5. Output the generated HTML string.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Use `re.match()` with capturing groups to parse markdown block structures like headers (`# Header`) and bullet lists (`* item`).

  </details>

  <details><summary>Tip 2:</summary>

  Use state boolean flags (`in_code_block`, `in_list`) to track multi-line code blocks and lists across iterations.

  </details>


### 16. Log File Parser & Analyzer
- **Difficulty**: 5.5/10
- **Description**: A utility that parses standard log files, aggregates frequency statistics by log severity level, and generates filtered summary reports.
- **Solution**: [GitHub Repository](https://github.com/Infinitode/Python-Projects/blob/main/Intermediate/16_log_file_parser.py)
- **Steps**:
  1. Read log lines and extract timestamp, severity level (INFO, WARNING, ERROR, CRITICAL), and message content using regular expressions.
  2. Aggregate frequency counts per severity level using `collections.Counter`.
  3. Allow optional filtering by severity level to view specific log events.
  4. Print a structured summary report.
- **Tips**:
  <details><summary>Tip 1:</summary>

  `collections.Counter` makes counting frequency of log level occurrences very clean and efficient.

  </details>

  <details><summary>Tip 2:</summary>

  Use structured regular expressions with named or ordered capturing groups to separate timestamp, level, and message safely.

  </details>
    

### 17. Duplicate File Finder

- **Difficulty**: 6.0/10
- **Description**: Find files with identical contents inside a directory and its subdirectories without deleting or changing files.
- **Solution**: [Intermediate/17_duplicate_file_finder.py](Intermediate/17_duplicate_file_finder.py)
- **Run**: `python Intermediate/17_duplicate_file_finder.py path/to/folder` (omit the path to scan the current folder).
- **Steps**:
  1. Walk through the directory tree and group regular files by size, skipping symbolic links.
  2. Hash only files sharing a size, reading them in chunks to conserve memory.
  3. Group matching SHA-256 digests and print groups of two or more files.
  4. Report unreadable files separately; never automatically remove duplicates.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Use `os.walk()` to traverse folders, `pathlib.Path.stat()` to get file sizes, and `hashlib.sha256()` to compare contents.

  </details>

### 18. Advanced Sorting Algorithms

- **Difficulty**: 7.0/10
- **Description**: Implement the O(n log n) sorting workhorses -- merge sort, quick sort, and heap sort -- plus counting sort, a non-comparison sort. Includes a benchmark that times each algorithm and counts its element comparisons, a self-test mode, and PNG export of a before/after bar chart.
- **Solution**: [Intermediate/18_advanced_sorting_algorithms.py](Intermediate/18_advanced_sorting_algorithms.py)
- **Run**: `python Intermediate/18_advanced_sorting_algorithms.py` (add `--test` for self-tests, `--sizes 100 1000 10000` to benchmark, or `--output sorting.png` to save a before/after bar chart image).
- **Steps**:
  1. Implement merge sort by splitting the list, sorting each half, and merging while taking the left element on ties to stay stable.
  2. Implement quick sort with a Hoare partition and a median-of-three pivot, recursing into the smaller partition to bound the stack.
  3. Implement heap sort by building a max-heap with sift-down, then repeatedly swapping the maximum to the end.
  4. Implement counting sort by tallying each non-negative integer key into an array and reading the keys back in order.
  5. Wrap the data in a counting `int` subclass to measure comparisons, time each run, and verify the result against `sorted()`.
  6. Optionally render a before/after bar chart to a PNG with `--output` so the result is visible outside the terminal.
- **Tips**:
  <details><summary>Tip 1:</summary>

  A subclass of `int` that overrides `__lt__` lets you count comparisons without changing any sorting code.

  </details>

  <details><summary>Tip 2:</summary>

  Counting sort never compares two elements -- it uses keys as array indices -- so it beats comparison sorts when the key range is small, but needs O(k) memory.

  </details>

### 19. Sorting Visualizer

- **Difficulty**: 6.5/10
- **Description**: Watch sorting algorithms work as an animated bar chart in the terminal, or export a PNG filmstrip of the animation. Each algorithm is a generator that yields the indices it touches, so the drawing loop is completely separate from the sorting logic.
- **Solution**: [Intermediate/19_sorting_visualizer.py](Intermediate/19_sorting_visualizer.py)
- **Run**: `python Intermediate/19_sorting_visualizer.py --algorithm quick --size 40` (needs a real terminal; redirected output prints a static summary). Add `--output filmstrip.png` to save a multi-frame PNG instead of animating.
- **Steps**:
  1. Write each sort as a generator that mutates the list and `yield`s the indices it just swapped or wrote.
  2. Use `yield from` to forward the steps of recursive quick sort and merge sort calls.
  3. Render one frame per yield as a vertical bar chart, highlighting the active bars with ANSI color.
  4. Redraw in place with ANSI cursor-home and clear codes, hiding the cursor during the animation.
  5. Fall back to a static final chart and step count when output is not a terminal.
  6. Optionally capture several stages of the sort into a PNG filmstrip with `--output` so the animation can be viewed without a terminal.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Generators let a function pause after every step, which is a clean way to drive an animation without threads or callbacks.

  </details>

  <details><summary>Tip 2:</summary>

  Build each frame as a single string and write it once to reduce flicker; restore the cursor in a `finally` block so Ctrl+C never leaves it hidden.

  </details>

### 20. Maze Generator & Solver

- **Difficulty**: 7.5/10
- **Description**: Carve a random "perfect" maze with the recursive backtracker, then solve it with three classic graph searches -- BFS, DFS, and A* -- and compare how many cells each one explores. Can save the solved maze as a PNG image.
- **Solution**: [Intermediate/20_maze_generator_solver.py](Intermediate/20_maze_generator_solver.py)
- **Run**: `python Intermediate/20_maze_generator_solver.py --width 20 --height 10 --seed 7` (add `--algorithm astar` for a single solver, `--test`, or `--output maze.png` to save a PNG; with `--algorithm all` one PNG per solver is written).
- **Steps**:
  1. Represent the maze as a grid with cells at odd coordinates and walls between them.
  2. Carve passages with the recursive backtracker using an explicit stack so huge mazes cannot overflow the call stack.
  3. Solve with BFS (a queue) to guarantee a shortest path, counting explored cells.
  4. Solve with DFS (a stack) and A* (a priority queue ordered by distance-so-far plus Manhattan heuristic).
  5. Draw each solution path over the maze and print a comparison of path lengths and cells explored.
  6. Optionally save the solved maze as a PNG with `--output`, coloring walls, the path, the start, and the exit.
- **Tips**:
  <details><summary>Tip 1:</summary>

  A perfect maze has exactly one route between any two cells, so all three solvers find the same path -- the interesting difference is how many cells each explores.

  </details>

  <details><summary>Tip 2:</summary>

  A* with an admissible heuristic (Manhattan distance never overestimates) finds a shortest path while usually expanding far fewer cells than BFS.

  </details>

### 21. Fibonacci Word Fractal

- **Difficulty**: 6.5/10
- **Description**: Draw the Fibonacci word fractal, a self-similar curve grown from the Fibonacci sequence. The Fibonacci word is built by concatenation (S(n) = S(n-1) + S(n-2)), its lengths are the Fibonacci numbers, and reading it as turtle-graphics instructions draws the fractal. Exports crisp SVG and PNG images.
- **Solution**: [Intermediate/21_fibonacci_word_fractal.py](Intermediate/21_fibonacci_word_fractal.py)
- **Run**: `python Intermediate/21_fibonacci_word_fractal.py --svg fibonacci.svg` (or `--png fibonacci.png`; add `--word` to see the words and their Fibonacci lengths, and `--stroke` / `--png-width` to tune the PNG).
- **Steps**:
  1. Build the Fibonacci word by repeatedly concatenating the previous two words.
  2. Walk the word as turtle instructions: every digit steps forward; a "0" turns left on even positions and right on odd positions; a "1" goes straight.
  3. Rasterize the path into an ASCII preview, using two characters per cell to keep the proportions.
  4. Auto-pick the largest iteration that fits the preview box, or set it with `--iterations`.
  5. Optionally export the curve as a crisp SVG polyline or a thin-stroked PNG using only the standard library.
- **Tips**:
  <details><summary>Tip 1:</summary>

  The word lengths 1, 2, 3, 5, 8, 13, ... are exactly the Fibonacci numbers from Beginner project 21 -- the same sequence now drives a fractal.

  </details>

  <details><summary>Tip 2:</summary>

  SVG's y axis points down while the turtle's y grows upward, so mirror the y coordinate when writing the polyline.

  </details>

  <details><summary>Tip 3:</summary>

  The curve is rectilinear (only 90-degree turns), so right angles are expected. If a raster preview looks chunky, use thin strokes (`--stroke 2`) and a larger `--png-width`, or prefer the vector SVG, to reveal the delicate self-similar detail.

  </details>

### 22. Mandelbulb Raymarcher

- **Difficulty**: 8.5/10
- **Description**: Render the Mandelbulb, a 3D generalization of the Mandelbrot set, using a pure-Python ray marcher. A distance estimator lets each ray jump safely through empty space until it hits the fractal surface, which is then shaded with an estimated normal. Exports PNG images with a hand-written encoder.
- **Solution**: [Intermediate/22_mandelbulb_raymarcher.py](Intermediate/22_mandelbulb_raymarcher.py)
- **Run**: `python Intermediate/22_mandelbulb_raymarcher.py --output bulb.png --width 400 --height 260` (start small; big images take longer).
- **Steps**:
  1. Implement the Mandelbulb distance estimator by iterating z -> z^power + c in spherical coordinates while tracking the running derivative.
  2. Set up an orbiting camera and shoot one ray per pixel, intersecting a bounding sphere first to skip empty corners.
  3. Ray-march using the distance estimate, stopping when the remaining distance is tiny (a hit) or the ray leaves the bounding sphere.
  4. Estimate the surface normal from four distance samples and shade with diffuse lighting plus step-count ambient occlusion.
  5. Write the image as a PNG using only `zlib` and `struct`, and downsample it to an ASCII terminal preview.
- **Tips**:
  <details><summary>Tip 1:</summary>

  The distance estimate 0.5 * log(r) * r / dr is a safe lower bound on the distance to the surface, which is what lets rays jump without missing detail.

  </details>

  <details><summary>Tip 2:</summary>

  A PNG is just a signature plus length/type/data/CRC chunks; compressing the filtered scanlines with `zlib` is enough to produce a valid image with no third-party libraries.

  </details>

> [!NOTE]
> Working code solutions are in the `/Intermediate` folder.

## Advanced Projects

These projects assume you are comfortable with Python and are ready to dig into algorithms, parsers, and tooling.

### 1. A* Pathfinder

- **Difficulty**: 9.0/10
- **Description**: Compare A* search with Dijkstra and greedy best-first on a weighted terrain grid, then export the map with every route overlaid as a PNG.
- **Solution**: [Advanced/1_astar_pathfinder.py](Advanced/1_astar_pathfinder.py)
- **Run**: `python Advanced/1_astar_pathfinder.py --size 25 --seed 3` (add `--show-path` to print the grid, `--output path.png` to save the image, or `--test`).
- **Steps**:
  1. Load a grid where every cell has a terrain cost and walls are impassable.
  2. Implement one priority-queue search skeleton and switch the priority function for each algorithm.
  3. Scale the heuristic by the cheapest terrain cost so it never overestimates, keeping A* optimal.
  4. Report path cost, cells visited, and peak frontier size, then save an overlaid PNG.
- **Tips**:
  <details><summary>Tip 1:</summary>

  In a terminal report the honest comparison is visited cells, not path length: A* costs the same as Dijkstra but settles far fewer cells.

  </details>

  <details><summary>Tip 2:</summary>

  Use an admissible heuristic (one that never overestimates) and A* finds the shortest path without exploring the whole map.

  </details>

### 2. Text Diff Tool

- **Difficulty**: 8.5/10
- **Description**: Compute line-by-line diffs from an LCS implementation and render them as unified, context, side-by-side, or standalone HTML output.
- **Solution**: [Advanced/2_text_diff_tool.py](Advanced/2_text_diff_tool.py)
- **Run**: `python Advanced/2_text_diff_tool.py old.txt new.txt` (add `--format side-by-side`, `--format html --output diff.html`, or `--test`).
- **Steps**:
  1. Build the LCS length table for two lists of lines.
  2. Walk the table to emit an equal/remove/add edit script.
  3. Trim the common prefix and suffix first so the table stays small for real files.
  4. Group changes into hunks with a few lines of context and render each format.
- **Tips**:
  <details><summary>Tip 1:</summary>

  The prefix/suffix trim is the single biggest speed-up: a one-line change in a 10,000-line file only needs a 1x1 table.

  </details>

  <details><summary>Tip 2:</summary>

  Return a different exit code when differences exist (1) versus none (0), so the tool chains like `diff` in a script.

  </details>

### 3. JSON Query Engine

- **Difficulty**: 8.5/10
- **Description**: Query JSON documents with a small JSONPath-style language: keys, indices, wildcards, recursive descent, Python-style slices, and filters with comparisons.
- **Solution**: [Advanced/3_json_query_engine.py](Advanced/3_json_query_engine.py)
- **Run**: `python Advanced/3_json_query_engine.py --file data.json --path '$.users[?(@.age >= 30)].name'` (or `--json '{"a": [1, 2]}' --path '$.a[-1]'`, or `--test`).
- **Steps**:
  1. Parse a path into steps, tracking positions so errors are reported clearly.
  2. Evaluate steps over a list of candidates, so wildcards can fan out to many matches.
  3. Track the path of every match so results can say where a value was found.
  4. Implement recursive descent and filters on top of the same step machinery.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Keep the evaluator working on a *list* of candidates from the start, even when the path is unambiguous -- otherwise a wildcard further along the path forces a rewrite.

  </details>

  <details><summary>Tip 2:</summary>

  Filters that compare numbers with strings should return "no match", not raise `TypeError`; wrap the comparison in a guard.

  </details>

### 4. Graph Algorithms Toolkit

- **Difficulty**: 9.0/10
- **Description**: A reusable adjacency-list graph with BFS, Dijkstra, Bellman-Ford, topological sort, cycle detection, Tarjan's strongly connected components, and Kruskal/Prim minimum spanning trees.
- **Solution**: [Advanced/4_graph_algorithms.py](Advanced/4_graph_algorithms.py)
- **Run**: `python Advanced/4_graph_algorithms.py --demo` (add `--directed`, `--file graph.txt --source A --sink D`, `--random 12 --edges 20`, or `--test`).
- **Steps**:
  1. Store edges as `(neighbour, weight)` adjacency lists and track unique edges for undirected graphs.
  2. Implement Dijkstra with a heap and a settled set, and Bellman-Ford for negative weights.
  3. Detect cycles, and use Kahn's algorithm for a topological order or Tarjan's algorithm for SCCs.
  4. Grow a spanning tree with union-find (Kruskal) or a heap of edges (Prim), and compare totals.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Write the algorithms iteratively. A recursive DFS on a graph with thousands of nodes can exceed Python's recursion limit.

  </details>

  <details><summary>Tip 2:</summary>

  Union-find with path compression and union-by-rank makes Kruskal's edge loop nearly O(E log E), dominated by the sort.

  </details>

### 5. Expression Parser & Calculator

- **Difficulty**: 9.0/10
- **Description**: A real calculator: a lexer, a recursive-descent parser that builds an abstract syntax tree, and an evaluator supporting precedence, unary minus, right-associative powers, functions, constants, and variables.
- **Solution**: [Advanced/5_expression_parser.py](Advanced/5_expression_parser.py)
- **Run**: `python Advanced/5_expression_parser.py --expression "sqrt(16) + max(2, 7, 1)"` (add `--var x=3` for variables, `--tree` to print the AST, or `--test`).
- **Steps**:
  1. Tokenize numbers (including `2e3`), names, operators, and brackets, recording each token's position.
  2. Parse with precedence climbing: `+ -`, then `* / // %`, then `^`, and unary minus in between.
  3. Build AST tuples such as `("binary", "*", left, right)` and print them as an indented tree.
  4. Evaluate the tree against a whitelist of maths functions, turning division by zero and domain errors into friendly messages.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Power is right associative: `2^3^2` is `2^(3^2) = 512`, not `(2^3)^2 = 64`. Re-enter the parser with the same precedence instead of one higher.

  </details>

  <details><summary>Tip 2:</summary>

  Never call `eval()` on user input. A tokenizer plus a whitelist of functions gives you the same power without letting arbitrary Python run.

  </details>

> [!NOTE]
> Working code solutions are in the `/Advanced` folder.

## Tkinter Projects

These projects introduce desktop graphical user interface (GUI) development in Python using the built-in `tkinter` library.

### 1. Hello Tkinter
- **Difficulty**: 1.0/10
- **Description**: Build a basic desktop window containing a greeting text label and a functional quit button to close the application cleanly.
- **Solution**: [GitHub Repository](https://github.com/Infinitode/Python-Projects/blob/main/Tkinter/1_hello_tk.py) - Original version by [Ericwasepic127](https://github.com/Ericwasepic127/Python-Projects/).
- **Steps**:
  1. Initialize the main Tkinter root window object (`tk.Tk()`).
  2. Create a `Label` widget to display a custom text message on the window.
  3. Create a `Button` widget configured with `command=root.destroy` to handle window closure when clicked.
  4. Use geometry management (`.pack()`) to position both elements inside the window frame.
  5. Call `root.mainloop()` to launch the event loop and keep the window open.
- **Tips**:
  <details><summary>Tip 1:</summary>
  
  Pass function references to the button `command` parameter without invoking them directly (e.g., use `command=root.destroy`, not `root.destroy()`).
  
  </details>
  
  <details><summary>Tip 2:</summary>
  
  Use padding arguments (`padx`, `pady`) in `.pack()` to prevent widgets from touching window edges directly.
  
  </details>

### 2. Interactive Text Toggle
- **Difficulty**: 2.5/10
- **Description**: Build an interactive GUI application featuring a multi-line text input field and a toggle button that dynamically enables or disables text editing.
- **Solution**: [GitHub Repository](https://github.com/Infinitode/Python-Projects/blob/main/Tkinter/2_text_box.py) - Original version by [Ericwasepic127](https://github.com/Ericwasepic127/Python-Projects/).
- **Steps**:
  1. Initialize the Tkinter application window and add a title.
  2. Instantiate a `Text` area widget and a `Button` widget.
  3. Create a closure or event handler function that checks the current button label and toggles both the text widget state (`"normal"` vs. `"disabled"`) and the button text.
  4. Assign the toggle command to the button using `.config(command=...)`.
  5. Lay out the widgets with `.pack()` using `fill=tk.BOTH` and `expand=True` to allow the text box to resize smoothly with the window.
- **Tips**:
  <details><summary>Tip 1:</summary>
  
  To allow a widget like `tk.Text` to resize dynamically when expanding the main window, pair `fill=tk.BOTH` with `expand=True` in `.pack()`.
  
  </details>
  
  <details><summary>Tip 2:</summary>
  
  Use higher-order functions or closures to safely bind widget references to command callbacks without relying on global variables.
  
  </details>


### 3. Click Counter GUI
- **Difficulty**: 1.5/10
- **Description**: Build a desktop GUI application that maintains a tally count with increment, decrement, and reset buttons.
- **Solution**: [GitHub Repository](https://github.com/Infinitode/Python-Projects/blob/main/Tkinter/3_click_counter.py)
- **Steps**:
  1. Initialize Tkinter main window and state variables.
  2. Add a prominent text `Label` widget displaying the current tally count.
  3. Add `Button` widgets for `+` (increment), `-` (decrement), and `Reset`.
  4. Update the label value and fg color dynamically when count changes (e.g. positive=green, negative=red).
- **Tips**:
  <details><summary>Tip 1:</summary>

  Group related control buttons using a `tk.Frame` container and organize them side-by-side using `.grid()`.

  </details>


### 4. Simple Notepad GUI
- **Difficulty**: 3.0/10
- **Description**: Build a desktop text editor GUI featuring file open, save, save as, and multi-line editing capabilities.
- **Solution**: [GitHub Repository](https://github.com/Infinitode/Python-Projects/blob/main/Tkinter/4_simple_notepad.py)
- **Steps**:
  1. Create main window with a scrollable `tk.Text` widget.
  2. Create a top menu bar (`tk.Menu`) with a `File` cascade menu containing `New`, `Open`, `Save`, `Save As`, and `Exit`.
  3. Connect menu items to handlers utilizing `tkinter.filedialog` (`askopenfilename`, `asksaveasfilename`) and `tkinter.messagebox`.
  4. Handle reading and writing text files cleanly using UTF-8 encoding.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Attach a `tk.Scrollbar` to the `tk.Text` widget using `yscrollcommand=scrollbar.set` and `scrollbar.config(command=text_area.yview)`.

  </details>


### 5. RGB Color Mixer

- **Difficulty**: 3.0/10
- **Description**: Mix red, green, and blue values with sliders, preview the color, and copy its hexadecimal code.
- **Solution**: [Tkinter/5_color_mixer.py](Tkinter/5_color_mixer.py)
- **Run**: `python Tkinter/5_color_mixer.py` (requires a desktop display with Tkinter installed).
- **Steps**:
  1. Create a Tkinter window with three `Scale` widgets ranging from 0 to 255.
  2. Convert the slider values to a `#RRGGBB` hex string.
  3. Update a preview label each time a slider moves.
  4. Add a button to copy the hex code to the clipboard.
- **Tips**:
  <details><summary>Tip 1:</summary>

  Use `{:02X}` to format each channel as a two-digit hexadecimal value, including leading zeros.

  </details>

> [!NOTE]
> Working code solutions are in the `/Tkinter` folder.

## Contributing

Contributions are welcome! If you have project ideas or improvements, feel free to fork the repository and open a pull request.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
