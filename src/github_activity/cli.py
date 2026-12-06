import sys


def main() -> None:
    username = sys.argv[1] if len(sys.argv) > 1 else "nobody"
    print(f"Hello, {username}!")


if __name__ == "__main__":
    main()
