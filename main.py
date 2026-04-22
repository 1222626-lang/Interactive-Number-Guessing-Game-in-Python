import random


class TurnBasedGuessGame:
    def __init__(self):
        self.min_num = 1
        self.max_num = 100

    # 📌 Intro
    def intro(self):
        print("🎮 Welcome to Turn-Based Guess Game!")
        print("📌 Rules:")
        print("- You and the computer choose secret numbers.")
        print("- You take turns guessing each other's number.")
        print("- First one to guess correctly wins!\n")

    # 👤 User number
    def get_user_number(self):
        while True:
            try:
                num = int(input(f"Choose your secret number ({self.min_num}-{self.max_num}): "))
                if self.min_num <= num <= self.max_num:
                    print("🔒 Your number is locked!\n")
                    return num
                else:
                    print("❌ Out of range.")
            except ValueError:
                print("❌ Enter a valid number.")

    # 🤖 Computer number
    def get_computer_number(self):
        return random.randint(self.min_num, self.max_num)

    # 👤 User turn
    def user_turn(self, secret):
        try:
            guess = int(input("👤 Your turn - guess computer's number: "))
        except ValueError:
            print("❌ Invalid input!")
            return False

        if guess < secret:
            print("📉 Too low!\n")
            return False
        elif guess > secret:
            print("📈 Too high!\n")
            return False
        else:
            print("🎉 You guessed correctly!")
            return True

    # 🤖 Computer turn
    def computer_turn(self, secret, low, high):
        guess = random.randint(low, high)
        print(f"🤖 Computer guesses: {guess}")

        if guess < secret:
            print("📉 Too low!\n")
            return False, guess + 1, high
        elif guess > secret:
            print("📈 Too high!\n")
            return False, low, guess - 1
        else:
            print("🎉 Computer guessed your number!")
            return True, low, high

    # 🚀 One round
    def play_round(self):
        user_secret = self.get_user_number()
        computer_secret = self.get_computer_number()

        low, high = self.min_num, self.max_num

        print("🔄 Game Start!\n")

        while True:
            print("➡️ Your turn:")
            if self.user_turn(computer_secret):
                print("🏆 YOU WIN!")
                break

            print("➡️ Computer turn:")
            win, low, high = self.computer_turn(user_secret, low, high)
            if win:
                print("💀 COMPUTER WINS!")
                break

            print("🔁 Next turn...\n")

        # 📊 Final result (SHOW NUMBERS)
        print("\n📊 Final Numbers:")
        print(f"👤 Your secret number: {user_secret}")
        print(f"🤖 Computer secret number: {computer_secret}")

    # 🔁 Replay system
    def start(self):
        self.intro()

        while True:
            self.play_round()

            again = input("\n🔁 Do you want to play again? (y/n): ").lower()

            if again != "y":
                print("👋 Thanks for playing! Goodbye!")
                break

            print("\n🔄 Starting new game...\n")


if __name__ == "__main__":
    game = TurnBasedGuessGame()
    game.start()