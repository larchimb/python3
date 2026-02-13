import sys


def check_arg(data: list[str]) -> bool:
    try:
        for argv in data:
            int(argv)
            if int(argv) > sys.maxsize:
                return False
        return True
    except ValueError:
        return False


if (__name__) == "__main__":
    print("=== Player Score Analytics ===")
    if (len(sys.argv) == 1):
        print("No arguments provided!\n"
              "No score provided. Usage: python3 "
              f"{sys.argv[0]} <score1> <score2> ...")
    elif not check_arg(sys.argv[1:]):
        print("You need to enter integer for scores !!")
    else:
        scores = [int(arg) for arg in sys.argv[1:]]
        print(f"Scores processed: {scores}")
        print(f"Total players: {len(scores)}")
        print(f"Total score: {sum(scores)}")
        print(f"Average score: {sum(scores)/len(scores):.2f}")
        print(f"High score: {max(scores)}")
        print(f"Low score: {min(scores)}")
        print(f"Score range: {max(scores)-min(scores)}")
