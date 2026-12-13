import random

player_score = 0
computer_score = 0

while True:

    num = random.randint(1, 100)

    for i in range(5):
        try:
            n = int(input("Enter number: "))

            if n == num:
                print(f"YOU HAVE GUESSED IT CORRECTLY! IT WAS {num}!!!")
                player_score += 1
                print(f"Computer: {computer_score} Player: {player_score}")
                break

            elif n > num:
                if (n - 20) > num:
                    print("Too high")
                else:
                    print("High")

            elif n < num:
                if (n + 20) < num:
                    print("Too low")
                else:
                    print("Low")

        except ValueError:
            print("Invalid Choice")

    else:
       
        print(f"You couldn't guess it. The number was {num}")
        computer_score += 1
        print(f"Computer: {computer_score} Player: {player_score}")