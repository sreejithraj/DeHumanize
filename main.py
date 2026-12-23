from players.image import play_image
from players.video import play_video
from players.webcam import play_webcam
from renderers import RENDERERS


def select_media():

    print("\n===== DeHumanize =====")
    print("1. Image")
    print("2. Video")
    print("3. Webcam")
    print("4. Exit")

    return input("\nSelect media type: ").strip()


def select_mode():

    modes = list(RENDERERS.keys())

    print("\nRendering Modes")
    print("-" * 30)

    for i, mode in enumerate(modes, start=1):
        print(f"{i}. {mode}")

    choice = int(input("\nSelect rendering mode: "))

    if not 1 <= choice <= len(modes):
        raise ValueError("Invalid rendering mode")

    return modes[choice - 1]


def select_width():

    value = input(
        "\nRendering width (Enter for auto-fit): "
    ).strip()

    if not value:
        return None

    width = int(value)

    if width <= 0:
        raise ValueError("Width must be positive")

    return width


def main():

    while True:

        try:

            media = select_media()

            if media == "4":
                print("\nExiting DeHumanize...")
                break

            if media not in ("1", "2", "3"):
                print("Invalid media type")
                continue

            if media in ("1", "2"):
                path = input(
                    "\nEnter file path or URL: "
                ).strip().strip('"')

                if not path:
                    raise ValueError("Media path or URL cannot be empty")

            else:
                camera_index = int(
                    input("\nCamera index (default 0): ") or "0"
                )

                if camera_index < 0:
                    raise ValueError("Invalid camera index")

            mode = select_mode()
            width = select_width()

            if media == "1":
                play_image(path, mode, width)

            elif media == "2":
                play_video(path, mode, width)

            elif media == "3":
                play_webcam(mode, width, camera_index)

            input("\nPress Enter to return to main menu...")

        except (ValueError, OSError) as e:
            print(f"\nError: {e}")

        except (KeyboardInterrupt, EOFError):
            print("\nExiting DeHumanize...")
            break


if __name__ == "__main__":
    main()