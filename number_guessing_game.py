import random

def calculate_score(attempts, max_attempts):
    return max(0, (max_attempts - attempts + 1) * 10)

def play_round(low=1, high=100, max_attempts=7):
    secret = random.randint(low, high)
    print(f"\nGuess the number between {low} and {high}. You have {max_attempts} attempts.")

    for attempt in range(1, max_attempts + 1):
        try:
            guess = int(input(f"Attempt {attempt}/{max_attempts}: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            score = calculate_score(attempt, max_attempts)
            print(f"Correct! You got it in {attempt} attempt(s). Score: {score}")
            return score

    print(f"Out of attempts! The number was {secret}.")
    return 0

def main():
    total_score = 0
    rounds = 0

    print("=== Number Guessing Game ===")
    while True:
        total_score += play_round()
        rounds += 1
        print(f"Total Score: {total_score} after {rounds} round(s).")
        if input("Play again? (y/n): ").strip().lower() != "y":
            break

    print(f"\nGame Over! Final Score: {total_score} in {rounds} round(s).")

if __name__ == "__main__":
    main()
