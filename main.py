import sys


def main():
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "track":
        from tracker import track
        track()
    elif command == "replay":
        from narrator import narrate
        try:
            narrate(voice="--voice" in sys.argv)
        except FileNotFoundError:
            print("No log yet. Run: python main.py track")
    else:
        print("Usage: python main.py track | replay [--voice]")


if __name__ == "__main__":
    main()
