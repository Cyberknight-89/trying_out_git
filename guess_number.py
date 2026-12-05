import random
import sys


def game(name="Player1"):
    game_count = 0
    player_wins = 0
    Python_wins = 0

    def guess_number():
        nonlocal game_count
        nonlocal player_wins
        nonlocal Python_wins
        print(f"{name} guess which number im thinking of...")
        player_choice = input(f"{name} ,please pick between 1, 2, or 3: \n")

        if player_choice not in ["1", "2", "3"]:
            player_choice = input(f"{name} ,please enter: 1, 2, or 3\n")
            return guess_number()
        player = int(player_choice)
        computer_guess = random.choice(["1", "2", "3"])
        python = int(computer_guess)
        print(f"\n{name}, You chose {player_choice}.")
        print(f"Python chose {python}.")

        def who_won(player, python):
            nonlocal name
            nonlocal player_wins
            nonlocal Python_wins
            if player == python:
                player_wins += 1
                return f"{name.capitalize()},\nYou guessed it\nGreat work! "

            else:
                Python_wins += 1
                return f" Python wins!\nBetter luck next time\n{name}..."

        game_result = who_won(player, python)
        print(game_result)
        nonlocal game_count
        game_count += 1
        win_percentage = player_wins / game_count

        print(f"\nGame count: {game_count}")
        print(f"\n{name}'s wins: {player_wins}")
        print(f"\nPython wins: {Python_wins}")
        print(f"Your win-rate is: {win_percentage:.2%}")
        while True:
            playagain = input("\nY for Yes or \nQ to Quit\n")
            if playagain.lower() not in ["y", "q"]:
                continue
            else:
                break

        if playagain.lower() == "y":
            return guess_number()
        else:
            print("\nggs")
            print("Thank you for playing!\n")
            return

    return guess_number


if __name__ == "__main__":
    import argparse

    # for j in dir(argparse):
    #     print(j)
    parser = argparse.ArgumentParser(
        description="provides a personalized game experience."
    )
    parser.add_argument(
        "-n",
        "--name",
        metavar="name",
        required=True,
        help="The name of the person playing the game.",
    )

    args = parser.parse_args()
    Potential_Man = game(args.name)

    Potential_Man()
