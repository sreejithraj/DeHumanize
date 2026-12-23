from players.image import play_image
from renderers import RENDERERS


def main():
    print("\n=== ASCII MEDIA PLAYER ===\n")

    path = input("Enter image path: ").strip().strip('"')

    print("\nAvailable rendering modes:\n")

    modes = list(RENDERERS.keys())

    for i, mode in enumerate(modes, start=1):
        print(f"{i}. {mode}")

    try:
        choice = int(input("\nSelect rendering mode: "))

        if not 1 <= choice <= len(modes):
            print("Invalid rendering mode.")
            return

        mode = modes[choice - 1]

        width = int(input("Enter width (default 80): ") or "80")

        if width <= 0:
            print("Width must be positive.")
            return

        play_image(path, mode, width)

    except (ValueError, OSError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()