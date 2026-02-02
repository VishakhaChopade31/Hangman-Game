"""
TASK 1: Hangman Game
CodeAlpha Python Programming Internship

A simple text-based Hangman game where the player guesses a word one letter at a time.

Features:
- 5 predefined words
- 6 maximum incorrect guesses
- Visual hangman display
- Input validation
- Win/Loss detection

Author: CodeAlpha Intern
"""

import random

# Hangman visual stages
HANGMAN_STAGES = [
    """
       --------
       |      |
       |      
       |     
       |      
       |     
    ___|___
    """,
    """
       --------
       |      |
       |      O
       |     
       |      
       |     
    ___|___
    """,
    """
       --------
       |      |
       |      O
       |      |
       |      
       |     
    ___|___
    """,
    """
       --------
       |      |
       |      O
       |     /|
       |      
       |     
    ___|___
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |      
       |     
    ___|___
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |     / 
       |     
    ___|___
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |     / \\
       |     
    ___|___
    GAME OVER!
    """
]

# List of words to choose from
WORD_LIST = ["python", "programming", "computer", "developer", "internship"]

def display_hangman(incorrect_count):
    """Display the current hangman stage"""
    print(HANGMAN_STAGES[incorrect_count])

def display_word_progress(word, guessed_letters):
    """Display the word with guessed letters revealed"""
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()

def get_player_guess(guessed_letters):
    """Get and validate player's guess"""
    while True:
        guess = input("\nGuess a letter: ").lower()
        
        if len(guess) != 1:
            print("Please enter only one letter!")
            continue
        
        if not guess.isalpha():
            print("Please enter a valid letter!")
            continue
        
        if guess in guessed_letters:
            print("You already guessed that letter! Try again.")
            continue
        
        return guess

def play_hangman():
    """Main game logic"""
    # Choose a random word
    word = random.choice(WORD_LIST)
    guessed_letters = set()
    incorrect_count = 0
    max_incorrect = 6
    
    print("=" * 50)
    print("Welcome to HANGMAN!")
    print("=" * 50)
    print(f"\nYou have {max_incorrect} incorrect guesses allowed.")
    print("Guess the word one letter at a time.\n")
    
    # Game loop
    while incorrect_count < max_incorrect:
        # Display current state
        display_hangman(incorrect_count)
        print(f"\nWord: {display_word_progress(word, guessed_letters)}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"Incorrect guesses remaining: {max_incorrect - incorrect_count}")
        
        # Get player's guess
        guess = get_player_guess(guessed_letters)
        guessed_letters.add(guess)
        
        # Check if guess is correct
        if guess in word:
            print(f"\n✓ Good guess! '{guess}' is in the word!")
            
            # Check if word is complete
            if all(letter in guessed_letters for letter in word):
                print("\n" + "=" * 50)
                print("🎉 CONGRATULATIONS! YOU WON! 🎉")
                print("=" * 50)
                print(f"The word was: {word.upper()}")
                print(f"You guessed it with {incorrect_count} incorrect guesses!")
                break
        else:
            incorrect_count += 1
            print(f"\n✗ Sorry! '{guess}' is not in the word.")
    
    # Check if player lost
    if incorrect_count == max_incorrect:
        display_hangman(incorrect_count)
        print("\n" + "=" * 50)
        print("😢 GAME OVER! YOU LOST! 😢")
        print("=" * 50)
        print(f"The word was: {word.upper()}")

def main():
    """Main function to run the game with replay option"""
    while True:
        play_hangman()
        
        # Ask to play again
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print("\nThanks for playing Hangman! Goodbye!")
            break
        print("\n" + "=" * 50 + "\n")

if __name__ == "__main__":
    main()
