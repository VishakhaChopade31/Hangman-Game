# Task 1: Hangman Game 🎮

## Project Overview
A classic text-based Hangman word-guessing game built with Python. Players try to guess a secret word one letter at a time, with 6 incorrect guesses allowed before game over.

## Features ✨
- **5 Predefined Words**: python, programming, computer, developer, internship
- **Visual Hangman Display**: ASCII art showing game progress
- **6 Lives System**: Maximum of 6 incorrect guesses
- **Input Validation**: Prevents invalid inputs and duplicate guesses
- **Win/Loss Detection**: Automatic game ending
- **Replay Option**: Play multiple rounds
- **Progress Tracking**: Shows guessed letters and remaining lives

## How to Run 🚀

### Prerequisites
- Python 3.7 or higher

### Installation
1. Download the `hangman_game.py` file
2. Open terminal/command prompt
3. Navigate to the file location:
   ```bash
   cd path/to/file
   ```

### Running the Game
```bash
python hangman_game.py
```

## Gameplay Instructions 🎯

1. **Start**: The game will choose a random word from the list
2. **Guess**: Enter one letter at a time when prompted
3. **Progress**: Watch the word reveal itself with correct guesses
4. **Lives**: You have 6 incorrect guesses before game over
5. **Win**: Guess all letters correctly to win
6. **Lose**: Use all 6 lives and the word is revealed
7. **Replay**: Choose to play again or exit

## Sample Gameplay

```
==================================================
Welcome to HANGMAN!
==================================================

You have 6 incorrect guesses allowed.
Guess the word one letter at a time.

   --------
   |      |
   |      
   |     
   |      
   |     
___|___

Word: _ _ _ _ _ _
Guessed letters: None
Incorrect guesses remaining: 6

Guess a letter: p

✓ Good guess! 'p' is in the word!
```

## Code Structure 📁

```python
hangman_game.py
├── HANGMAN_STAGES         # ASCII art for visual display
├── WORD_LIST              # 5 predefined words
├── display_hangman()      # Shows current hangman stage
├── display_word_progress()# Shows word with guessed letters
├── get_player_guess()     # Gets and validates user input
├── play_hangman()         # Main game logic
└── main()                 # Game loop with replay option
```

## Key Python Concepts Used 🐍

### 1. Random Module
```python
import random
word = random.choice(WORD_LIST)  # Randomly select a word
```

### 2. While Loops
```python
while incorrect_count < max_incorrect:
    # Game continues until win or max incorrect guesses
```

### 3. Sets for Data Storage
```python
guessed_letters = set()  # Efficient storage for unique letters
```

### 4. Conditional Logic
```python
if guess in word:
    print("Good guess!")
else:
    incorrect_count += 1
```

### 5. String Manipulation
```python
for letter in word:
    if letter in guessed_letters:
        display += letter + " "
    else:
        display += "_ "
```

### 6. Input Validation
```python
if len(guess) != 1:
    print("Please enter only one letter!")
    continue
```

### 7. Functions
```python
def display_hangman(incorrect_count):
    """Display the current hangman stage"""
    print(HANGMAN_STAGES[incorrect_count])
```

## Customization Ideas 💡

Want to enhance the game? Try these:

1. **Add More Words**: Expand the `WORD_LIST`
   ```python
   WORD_LIST = ["python", "programming", "computer", "developer", 
                "internship", "algorithm", "function", "variable"]
   ```

2. **Add Difficulty Levels**: Create easy, medium, hard word lists
   ```python
   EASY_WORDS = ["cat", "dog", "sun"]
   MEDIUM_WORDS = ["python", "computer"]
   HARD_WORDS = ["algorithm", "cryptocurrency"]
   ```

3. **Add Categories**: Implement word categories
   ```python
   CATEGORIES = {
       "animals": ["elephant", "giraffe", "penguin"],
       "programming": ["python", "javascript", "database"]
   }
   ```

4. **Add Hints**: Give players hints after wrong guesses
   ```python
   HINTS = {
       "python": "A popular programming language",
       "computer": "You're using one right now"
   }
   ```

5. **Track High Scores**: Save best performances
   ```python
   high_score = {
       "wins": 0,
       "best_streak": 0
   }
   ```

## Testing Checklist ✅

- [ ] Run the game and complete successfully
- [ ] Test with all correct guesses (win scenario)
- [ ] Test with all wrong guesses (lose scenario)
- [ ] Try entering numbers (should reject)
- [ ] Try entering multiple letters (should reject)
- [ ] Try entering same letter twice (should notify)
- [ ] Test the replay feature
- [ ] Verify all 5 words can be selected

## Common Issues & Solutions 🔧

**Issue**: Game doesn't start
- **Solution**: Ensure Python 3.7+ is installed: `python --version`

**Issue**: Import error
- **Solution**: The `random` module is built-in, no installation needed

**Issue**: Visual display looks wrong
- **Solution**: Use a terminal with proper character encoding (UTF-8)

## Learning Outcomes 📚

After completing this task, you will understand:
- ✅ How to use the `random` module for randomization
- ✅ Implementing game loops with `while`
- ✅ Input validation techniques
- ✅ Using sets for efficient data storage
- ✅ String manipulation and formatting
- ✅ Function-based code organization
- ✅ Creating user-friendly console interfaces

## Screenshots 📸

### Game Start
```
========================================================
Welcome to HANGMAN!
========================================================

You have 6 incorrect guesses allowed.
```

### During Gameplay
```
Word: p _ _ _ _ n
Guessed letters: e, p, t
Incorrect guesses remaining: 3
```

### Win Screen
```
==================================================
🎉 CONGRATULATIONS! YOU WON! 🎉
==================================================
The word was: PYTHON
You guessed it with 2 incorrect guesses!
```

## Project Timeline ⏱️

- **Understanding**: 15-30 minutes
- **Testing**: 15-30 minutes
- **Customization** (optional): 30-60 minutes
- **Documentation**: 30 minutes
- **Total**: 1.5-2.5 hours

## Author 👨‍💻
Created as part of the CodeAlpha Python Programming Internship

## License 📄
Free to use for educational purposes

## Next Steps 🚶

1. **Test thoroughly**: Play multiple rounds
2. **Understand the code**: Read through with comments
3. **Customize**: Add your own features
4. **Document**: Update README with your changes
5. **Share**: Upload to GitHub and post on LinkedIn

---

**Ready to play? Run `python hangman_game.py` and have fun! 🎮**
