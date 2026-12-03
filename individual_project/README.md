# Rock-Paper-Scissors with an Adaptive AI

A game Rock-Paper-Scissors written in Python for CSC141.
The computer tracks which move the player uses most often and
counters it.

## How to run
completed_version.py

## Features
- Choose how many rounds to play
- Input valid move and number (invalid moves and non-numeric round counts are treated)
- Adaptive AI: counts the player's moves and plays the move that beats
  the player's most common move
- Final score and move record at the end

## Project roles
- Game Logic: rules, rounds, and scoring
- AI: pattern tracking and counter-moves
- UI: command line interface

## Files
- `basic.py`: basic game with random computer moves
- `rounds.py`: round system added
- `ai.py`: the adaptive AI added
- `complete.py`: final version with input handling and comments