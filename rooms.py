
import random
from collections import Counter

def get_answer(prompt, player):
    answer = input(prompt).strip()

    if answer.lower() == "quit":
        return None

    return answer


# ROOM 1: PRIME DOOR

def prime_room(player):

    number = random.randint(10, 50)

    def is_prime(n):
        if n < 2:
            return False

        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False

        return True

    answer = number + 1

    while not is_prime(answer):
        answer += 1

    print("\n========== ROOM 1: PRIME DOOR ==========")
    print("Find the next prime number after", number)

    while True:
        choice = get_answer("Your answer (or quit): ", player)

        if choice is None:
            return False

        try:
            if int(choice) == answer:
                print("Correct! Prime Door opened!")
                return True
            else:
                print("Wrong! 10-second penalty.")
                player.penalties += 10

        except ValueError:
            print("Invalid input! Enter a number.")
            player.penalties += 10


# ROOM 2: FIBONACCI LOCK

def fibonacci_room(player):

    fib = [1, 1]

    while len(fib) < 20:
        fib.append(fib[-1] + fib[-2])

    start = random.randint(0, 7)

    sequence = fib[start:start + 5]
    answer = fib[start + 5]

    print("\n========== ROOM 2: FIBONACCI LOCK ==========")
    print("Find the next number:")
    print(", ".join(map(str, sequence)), ", ?")

    while True:
        choice = get_answer("Your answer (or quit): ", player)

        if choice is None:
            return False

        try:
            if int(choice) == answer:
                print("Correct! Fibonacci Lock opened!")
                return True
            else:
                print("Wrong! 10-second penalty.")
                player.penalties += 10

        except ValueError:
            print("Invalid input! Enter a number.")
            player.penalties += 10


# ROOM 3: TRIANGLE GATE

def triangle_room(player):

    scale = random.randint(1, 5)

    correct = (3 * scale, 4 * scale, 5 * scale)

    options = [correct]

    while len(options) < 3:
        a = random.randint(2, 12)
        b = random.randint(a, 15)
        c = random.randint(b, 22)

        if a + b > c and a*a + b*b != c*c:
            candidate = (a, b, c)

            if candidate not in options:
                options.append(candidate)

    random.shuffle(options)

    correct_option = chr(65 + options.index(correct))

    print("\n========== ROOM 3: TRIANGLE GATE ==========")
    print("Which set of sides forms a right-angled triangle?")

    for i, triangle in enumerate(options):
        print(chr(65 + i) + ".", triangle)

    while True:
        choice = get_answer("Choose A, B or C (or quit): ", player)

        if choice is None:
            return False

        if choice.upper() == correct_option:
            print("Correct! Triangle Gate opened!")
            return True

        else:
            print("Wrong or invalid choice! 10-second penalty.")
            player.penalties += 10


# ROOM 4: SECRET FILE

def secret_room(player):

    print("\n========== ROOM 4: SECRET FILE ==========")

    try:
        with open("clues.txt", "r") as file:
            content = file.read().lower()

        words = content.split()
        counts = Counter(words)

        secret_words = [
            word for word, count in counts.items()
            if count == 3
        ]

        if len(secret_words) != 1:
            print("Error: Clue file must contain exactly one word three times.")
            return False

        answer = secret_words[0]

        print("The file contains:")
        print(content)
        print("\nFind the word that appears exactly three times.")

        while True:
            choice = get_answer("Your answer (or quit): ", player)

            if choice is None:
                return False

            if choice.lower() == answer:
                print("Correct! Secret File opened!")
                return True

            else:
                print("Wrong answer! 10-second penalty.")
                player.penalties += 10

    except FileNotFoundError:
        print("Clue file not found!")
        return False
