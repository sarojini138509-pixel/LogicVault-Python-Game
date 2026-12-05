
import time
import datetime
import rooms


# PLAYER CLASS

class Player:

    def __init__(self, name):
        self.name = name
        self.penalties = 0
        self.escape_time = 0


# SAVE SCORE

def save_score(player):

    date = datetime.datetime.now().strftime("%Y-%m-%d")

    with open("leaderboard.txt", "a") as file:
        file.write(
            f"{player.name}|{player.escape_time}|{date}\n"
        )

    print("\nScore successfully saved!")


# VIEW LEADERBOARD

def view_leaderboard():

    print("\n========== LEADERBOARD ==========")

    try:
        scores = []

        with open("leaderboard.txt", "r") as file:

            for line in file:
                parts = line.strip().split("|")

                if len(parts) == 3:
                    name, score, date = parts

                    try:
                        scores.append((name, int(score), date))
                    except ValueError:
                        continue

        scores.sort(key=lambda x: x[1])

        if not scores:
            print("No scores available yet.")
            return

        print("Rank   Name        Escape Time   Date")
        print("------------------------------------------")

        for i, (name, score, date) in enumerate(scores[:5], 1):
            print(f"{i:<7}{name:<12}{score:<14}{date}")

    except FileNotFoundError:
        print("Leaderboard file not found!")


# START GAME

def start_game():

    name = input("\nEnter your name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    player = Player(name)

    print("\nWelcome to LogicVault,", player.name)
    print("Solve all four rooms to escape!")
    print("Type 'quit' at any room to exit without saving.")

    # Timer starts after entering name
    start_time = time.time()

    # Play rooms in order
    room_functions = [
        rooms.prime_room,
        rooms.fibonacci_room,
        rooms.triangle_room,
        rooms.secret_room
    ]

    for room in room_functions:

        result = room(player)

        if result is False:
            print("\nGame ended. No score saved.")
            return

    # Calculate final escape time
    end_time = time.time()

    actual_time = int(end_time - start_time)

    player.escape_time = actual_time + player.penalties

    print("\n===================================")
    print("CONGRATULATIONS! YOU ESCAPED!")
    print("===================================")

    print("Player Name:", player.name)
    print("Actual Time:", actual_time, "seconds")
    print("Penalty:", player.penalties, "seconds")
    print("Escape Time:", player.escape_time, "seconds")

    save_score(player)


# MAIN MENU

def main():

    while True:

        print("\n========== LOGICVAULT ==========")
        print("1. Start Game")
        print("2. View Leaderboard")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            start_game()

        elif choice == "2":
            view_leaderboard()

        elif choice == "3":
            print("\nThank you for playing LogicVault!")
            break

        else:
            print("Invalid menu choice! Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
