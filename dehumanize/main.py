from dehumanize.players.image import play_image
from dehumanize.players.video import play_video
from dehumanize.players.webcam import play_webcam

from dehumanize.ui.menu import (
    clear_screen,
    show_main_menu,
    select_source,
    select_camera,
    select_mode,
    select_width,
    show_error,
    wait_for_menu,
    show_exit
)


def main():

    while True:

        try:

            media = show_main_menu()

            if media == "4":
                show_exit()
                break

            if media not in ("1", "2", "3"):
                raise ValueError("Invalid media type")

            if media in ("1", "2"):
                path = select_source()

            else:
                camera_index = select_camera()

            mode = select_mode()
            width = select_width()

            clear_screen()

            if media == "1":
                play_image(path, mode, width)

            elif media == "2":
                play_video(path, mode, width)

            elif media == "3":
                play_webcam(mode, width, camera_index)

            wait_for_menu()

        except (ValueError, OSError) as e:

            show_error(e)

            try:
                wait_for_menu()

            except (KeyboardInterrupt, EOFError):
                show_exit()
                break

        except (KeyboardInterrupt, EOFError):

            show_exit()
            break


if __name__ == "__main__":
    main()