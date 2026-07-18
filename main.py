import random

def play_game():
    print("=" * 40)
    print("🎯 Welcome to Guess the Number Game!")
    print("Guess a number between 1 and 100")
    print("=" * 40)

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("📉 Too Low! Try Again.")

            elif guess > secret_number:
                print("📈 Too High! Try Again.")

            else:
                print(f"\n🎉 Congratulations! You guessed the number in {attempts} attempts.")
                break

        except ValueError:
            print("❌ Please enter a valid number.")

while True:
    play_game()

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("\n👋 Thank you for playing!")
        break