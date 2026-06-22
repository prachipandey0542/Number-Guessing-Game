import random

def number_guessing_game():
    print("=" * 50)
    print("     WELCOME TO NUMBER GUESSING GAME")
    print("=" * 50)
    print("\nI'm thinking of a number between 1 and 100.")
    print("Can you guess it?\n")
    
    secret_number = random.randint(1, 100)
    attempts = 0
    guessed = False
    
    while not guessed:
        try:
            user_guess = int(input("Enter your guess: "))
            
            if user_guess < 1 or user_guess > 100:
                print("Please enter a number between 1 and 100!\n")
                continue
            
            attempts += 1
            
            if user_guess == secret_number:
                print(f"\n{'*' * 50}")
                print(f"🎉 CONGRATULATIONS! YOU WON! 🎉")
                print(f"{'*' * 50}")
                print(f"The number was {secret_number}")
                print(f"You guessed it in {attempts} attempts!")
                print(f"{'*' * 50}\n")
                guessed = True
            elif user_guess < secret_number:
                print(f"❌ Too low! Try a higher number. (Attempts: {attempts})\n")
            else:
                print(f"❌ Too high! Try a lower number. (Attempts: {attempts})\n")
        
        except ValueError:
            print("Invalid input! Please enter a valid number.\n")

if __name__ == "__main__":
    number_guessing_game()
    
    while True:
        play_again = input("Do you want to play again? (yes/no): ").lower().strip()
        if play_again in ['yes', 'y']:
            print("\n")
            number_guessing_game()
        elif play_again in ['no', 'n']:
            print("\nThanks for playing! Goodbye! 👋\n")
            break
        else:
            print("Please enter 'yes' or 'no'.\n")
