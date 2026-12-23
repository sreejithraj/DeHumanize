import cv2
from PIL import Image
from renderers import RENDERERS
import sys
import time

def get_video_info(path):
    cap = cv2.VideoCapture(path)

    if not cap.isOpened():
        cap.release()
        raise ValueError("Unable to open video")

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    duration = frame_count / fps if fps > 0 else 0

    cap.release()

    return {
        "fps": fps,
        "frame_count": frame_count,
        "width": width,
        "height": height,
        "duration": duration
    }

def extract_frame(path, frame_number=0):
    cap = cv2.VideoCapture(path)

    if not cap.isOpened():
        cap.release()
        raise ValueError("Unable to open video")

    try:
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)

        success, frame = cap.read()

        if not success:
            raise ValueError("Unable to read frame")

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        img = Image.fromarray(rgb_frame)

        return img

    finally:
        cap.release()

def play_video(path, mode="ascii", width=80):
    if mode not in RENDERERS:
        raise ValueError("Invalid rendering mode")

    cap = cv2.VideoCapture(path)

    if not cap.isOpened():
        cap.release()
        raise ValueError("Unable to open video")

    renderer = RENDERERS[mode]

    fps = cap.get(cv2.CAP_PROP_FPS)

    if not fps > 0:
        fps = 30.0

    frame_index = 0

    try:
        sys.stdout.write("\033[2J\033[H\033[?25l")
        sys.stdout.flush()

        start_time = time.perf_counter()

        while True:
            success, frame = cap.read()

            if not success:
                break

            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(rgb_frame)

            output = renderer(img, width)

            target_time = start_time + frame_index / fps
            delay = target_time - time.perf_counter()

            if delay > 0:
                time.sleep(delay)

            sys.stdout.write("\033[H" + output)
            sys.stdout.flush()

            frame_index += 1

    except KeyboardInterrupt:
        pass

    finally:
        cap.release()

        sys.stdout.write("\033[0m\033[?25h\n")
        sys.stdout.flush()