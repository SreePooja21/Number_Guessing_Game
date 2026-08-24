import random

print("===== NUMBER GUESSING GAME =====")

while True:
    # Generate a random number between 1 and 100
    number = random.randint(1, 100)

    # Reset attempts for each round
    attempts = 0

    print("\nI have selected a number between 1 and 100.")
    print("Try to guess it!")

    # Keep asking until the user guesses correctly
    while True:
        guess = int(input("Enter your guess: "))

        # Increase attempt count
        attempts += 1

        # Check the guess
        if guess == number:
            print("Correct! 🎉")
            print("You guessed the number in", attempts, "attempts.")
            break

        elif guess > number:
            print("Too high!")

        else:
            print("Too low!")

    # Ask whether the user wants another round
    play_again = input("\nDo you want to play again? (yes/no): ")

    if play_again.lower() != "yes":
        print("Thanks for playing! 👋")
        break