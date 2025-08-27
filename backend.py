import time
import random

class EscapeRoomPuzzle:
    def _init_(self):  
        self.puzzles = [
            self.adventure_puzzle,
            self.hidden_message_puzzle,
            self.logic_puzzle,
            self.mysterious_box_puzzle
        ]
        random.shuffle(self.puzzles)  # Shuffle puzzles for variety
        self.introduction()

    def introduction(self):
        print("\n" + "=" * 50)
        print("🏆 Welcome to the Extreme Student Life Escape Room! 🏆")
        print("=" * 50)
        print("You will face a series of challenging puzzles.")
        print("Solve them all to escape! Good luck!\n")
        time.sleep(2)

    def ask_question(self, question, correct_answer, prompt="Enter your answer: "):
        attempts = 3
        print(f"\n❓ {question}")  # Display question before prompt
        while attempts > 0:
            answer = input(prompt).strip().lower()
            if answer == correct_answer.lower():
                print("✅ Correct! Moving to the next puzzle...\n")
                time.sleep(1)
                return True
            else:
                attempts -= 1
                if attempts == 0:
                    print("❌ Incorrect. You have no more attempts left. Game Over.")
                    return False
                else:
                    print(f"❌ Incorrect. You have {attempts} attempts left. Try again!")
        return False

    def adventure_puzzle(self):
        print("\n🌍 Puzzle 1: Adventures in the Tiny World 🌍")
        time.sleep(1)
        questions = [
            ("The year the first moon landing happened?", "1969"),
            ("The more you take, the more you leave behind. What am I?", "footprints"),
            ("What is always in front of you, but you can never see it?", "future"),
            ("What has a neck but no head?", "bottle"),
            ("I fly without wings. I cry without eyes. Wherever I go, darkness follows me. What am I?", "cloud"),
            ("I am not alive, but I grow. I don’t have lungs, but I need air. I don’t have a mouth, yet water kills me. What am I?", "fire")
        ]

    def hidden_message_puzzle(self):
        print("\n🕵 Puzzle 2: Hidden Message 🕵")
        time.sleep(1)
        questions = [
            ("What comes once in a minute, twice in a moment, but never in a thousand years?", "m"),
            ("I'm tall when I'm young, and I'm short when I'm old. What am I?", "candle"),
            ("What's the longest word in the dictionary?", "smiles"),
            ("What begins with T, ends with T, and has T in it?", "teapot"),
            ("What has to be broken before you can use it?", "egg")
        ]

    def logic_puzzle(self):
        print("\n🧠 Puzzle 3: Logic Puzzle 🧠")
        time.sleep(1)
        questions = [
            ("What did the ocean say to the beach?", "nothing"),
            ("What did one wall say to the other wall?", " meet you at corner"),
            ("What can travel around the world while staying in the corner?", "stamp"),
            ("What comes down but never goes up?", "rain"),
            ("I shave every day, but my beard stays the same. What am I?", "barber")
        ]

    def mysterious_box_puzzle(self):
        print("\n🎁 Puzzle 4: The Mysterious Box 🎁")
        time.sleep(1)
        questions = [
            ("I speak without a mouth and hear without ears. I have no body, but I come alive with the wind?", "echo"),
            ("I have cities, but no houses. I have mountains, but no trees. I have water, but no fish?", "map"),
            ("What has many keys, but cannot open a single door?", "piano"),
            ("What can you break, even if you never pick it up or touch it?", "promise"),
            ("What has hands but can’t clap?", "clock")
        ]
        

    def start(self):
        for puzzle in self.puzzles:
            if not puzzle():  
                break
        else:
            print("\n🎉 CONGRATULATIONS! 🎉")
            print("You have successfully completed all the puzzles and escaped the room! 🏆")

# Execute the game
if _name_ == "_main_":
    game = EscapeRoomPuzzle()
    game.start()