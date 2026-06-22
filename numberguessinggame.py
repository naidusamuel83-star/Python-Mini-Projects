def guess_number(secret_number):
    while True:
        guess = int(input("Enter your guess: "))

        if guess == secret_number:
            print("Congratulations! You guessed the number.")
            break
        elif guess < secret_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")


def main():
    while True:
        # Get bounds
        i = int(input("Enter the lower bound: "))
        j = int(input("Enter the upper bound: "))

        # Swap if needed
        if i >= j:
            i, j = j, i

        print(f"Guess a number between {i} and {j}")

        # Get secret number
        secret_number = int(input("Enter the secret number: "))

        # Validate secret number
        if secret_number < i or secret_number > j:
            print("Secret number must be between the lower and upper bounds.")
            continue

        print("Secret number is set. Let's start the game!")

        # Start guessing
        guess_number(secret_number)

        print("Game Over. Thank you for playing!")

        # Play again?
        choice = input("Would you like to play again? (yes/no): ").lower()

        if choice != "yes":
            print("Thank you for playing! Goodbye.")
            break


main()