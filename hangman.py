import random

def play_hangman():
    # 1. Small list of 5 predefined words
    words = ["python", "variable", "function", "string", "developer"]
    secret_word = random.choice(words)
    
    guessed_letters = set()
    incorrect_guesses = 0
    # 2. Limit incorrect guesses to 6
    max_incorrect = 6
    
    print("--- Welcome to Hangman! ---")
    print(f"The secret word has {len(secret_word)} letters.")
    
    # 3. while loop for the game state
    while incorrect_guesses < max_incorrect:
        # Create a string for the display word (e.g., "_ y _ h o n")
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("\nWord:", display_word.strip())
        print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
        
        # Check for win condition
        if all(letter in guessed_letters for letter in secret_word):
            print(f"\nCongratulations! You guessed the word correctly: {secret_word}")
            return
            
        # Basic console input
        guess = input("Enter a letter: ").lower()
        
        # Input validation using if-else
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetical letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter. Try a different one!")
            continue
            
        guessed_letters.add(guess)
        
        # Check if the guess is correct
        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            incorrect_guesses += 1
            
    print("\nGame Over! You've run out of guesses.")
    print(f"The secret word was: {secret_word}")

if __name__ == "__main__":
    play_hangman()
