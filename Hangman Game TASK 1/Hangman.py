import random

while True:
    words = ["python", "coding", "alpha", "intern", "script"]
    word = random.choice(words)

    guessed_letters = []
    attempts = 6

    print("\nWelcome to Hangman Game!")

    while attempts > 0:
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter
            else:
                display_word += "_"

        print("\nWord:", display_word)
        print("Remaining attempts:", attempts)

        if "_" not in display_word:
            print("Congratulations! You guessed the word.")
            break

        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            attempts -= 1
            print("Wrong guess!")

    if attempts == 0:
        print("Game Over! The word was:", word)

    play_again = input("\nDo you want to play again? (Y/N): ").lower()
    if play_again == "Y" or "y":
        continue
    else :
        print("thanks for playing")
        break
        
