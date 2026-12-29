
# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a Hangman word-guessing game using Python strings, loops, conditionals, user input, and random selection.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description

Use the starter code to select a random secret word and initialize the variables that track the player's progress.

#### Requirements

Completed program should:

- Select a secret word randomly from the provided `words` list.
- Track guessed letters.
- Track the number of incorrect guesses.
- Set a maximum number of incorrect guesses.

### 🛠️ Implement the Guessing Loop

#### Description

Create a loop that lets the player repeatedly guess letters and updates the game state after each guess.

#### Requirements

Completed program should:

- Prompt the player to enter a letter.
- Display the secret word with guessed letters revealed and unguessed letters shown as underscores.
- Add correct guesses to the guessed letters.
- Increase the incorrect guess count for incorrect guesses.
- Continue until the word is guessed or the player runs out of attempts.

### 🛠️ Display the Game Result

#### Description

Add a clear ending to the game that tells the player whether they won or lost.

#### Requirements

Completed program should:

- Display a win message when every letter in the secret word has been guessed.
- Display a lose message when the player reaches the maximum number of incorrect guesses.
- Reveal the secret word after the game ends.
