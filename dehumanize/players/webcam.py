import sys
import time

import cv2
from PIL import Image
from pygrabber.dshow_graph import FilterGraph
from dehumanize.renderers import RENDERERS
from dehumanize.utils.resolution import get_auto_width


# ==================== CAMERA DETECTION ====================

def detect_cameras():

    try:

        devices = FilterGraph().get_input_devices()

        return [
            {
                "index": index,
                "name": name
            }
            for index, name in enumerate(devices)
        ]

    except Exception:

        return []

# ==================== SINGLE FRAME CAPTURE ====================

def capture_frame(camera_index=1):

    cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)

    try:

        if not cap.isOpened():
            raise ValueError("Unable to open webcam")

        success, frame = cap.read()

        if not success or frame is None or frame.size == 0:
            raise ValueError("Unable to capture webcam frame")

        # Mirror the webcam image
        frame = cv2.flip(frame, 1)

        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(
            frame, cv2.COLOR_BGR2RGB
        )

        return Image.fromarray(rgb_frame)

    finally:

        cap.release()


# ==================== SINGLE FRAME RENDERING ====================

def render_webcam_frame(mode="ascii", width=80, camera_index=1):

    if mode not in RENDERERS:
        raise ValueError("Invalid rendering mode")

    img = capture_frame(camera_index)

    if width is None:

        width = get_auto_width(
            img.width, img.height, mode
        )

    renderer = RENDERERS[mode]

    output = renderer(img, width)

    print(output)


# ==================== LIVE WEBCAM PLAYBACK ====================

def play_webcam(mode="ascii", width=80, camera_index=1):

    if mode not in RENDERERS:
        raise ValueError("Invalid rendering mode")

    cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)

    renderer = RENDERERS[mode]

    render_width = width

    displayed_frames = 0

    start_time = time.perf_counter()

    try:

        if not cap.isOpened():
            raise ValueError("Unable to open webcam")

        # Clear terminal and hide cursor
        sys.stdout.write("\033[2J\033[H\033[?25l")
        sys.stdout.flush()

        start_time = time.perf_counter()

        while True:

            # Capture live frame
            success, frame = cap.read()

            if not success or frame is None or frame.size == 0:

                raise ValueError("Unable to capture webcam frame")

            # Mirror the webcam image
            frame = cv2.flip(frame, 1)

            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(
                frame, cv2.COLOR_BGR2RGB
            )

            img = Image.fromarray(rgb_frame)

            # Calculate automatic width from the first frame
            if render_width is None:

                render_width = get_auto_width(
                    img.width, img.height, mode
                )

            # Render frame
            output = renderer(img, render_width)

            # Persistent playback instruction
            footer = (
                "\n\033[0m\033[2K"
                "Press Ctrl+C to stop webcam"
            )

            # Overwrite previous frame
            sys.stdout.write("\033[H" + output + footer)
            sys.stdout.flush()

            displayed_frames += 1

    except KeyboardInterrupt:

        pass

    finally:

        elapsed = time.perf_counter() - start_time

        # Release camera connection
        cap.release()

        # Reset colours and restore cursor
        sys.stdout.write("\033[0m\033[?25h\n")
        sys.stdout.flush()

    # Performance statistics
    average_fps = (
        displayed_frames / elapsed
        if elapsed > 0 else 0
    )

    print("\nWebcam Statistics")
    print("-" * 35)
    print(f"Frames displayed: {displayed_frames}")
    print(f"Duration:         {elapsed:.2f} seconds")
    print(f"Average FPS:      {average_fps:.2f}")