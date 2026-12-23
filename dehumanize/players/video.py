import cv2
from PIL import Image
from dehumanize.renderers import RENDERERS
from dehumanize.utils.resolution import get_auto_width
import math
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

    render_width = width

    if render_width is None:
        video_width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
        video_height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)

        if (
            math.isfinite(video_width)
            and math.isfinite(video_height)
            and video_width > 0
            and video_height > 0
        ):
            render_width = get_auto_width(
                int(video_width), int(video_height), mode
            )

    fps = cap.get(cv2.CAP_PROP_FPS)

    if not fps > 0:
        fps = 30.0

    frame_index = 0
    displayed_frames = 0
    skipped_frames = 0

    try:
        sys.stdout.write("\033[2J\033[H\033[?25l")
        sys.stdout.flush()

        start_time = time.perf_counter()

        while True:

            # Calculate the expected frame
            elapsed = time.perf_counter() - start_time
            expected_frame = int(elapsed * fps)

            # Calculate how many frames we are behind
            frames_to_skip = max(
                0, expected_frame - frame_index
            )

            # Skip outdated frames
            end_of_video = False

            for _ in range(frames_to_skip):
                if not cap.grab():
                    end_of_video = True
                    break

                frame_index += 1
                skipped_frames += 1

            if end_of_video:
                break

            # Read the next frame
            success, frame = cap.read()

            if not success:
                break

            # Convert frame to Pillow image
            rgb_frame = cv2.cvtColor(
                frame, cv2.COLOR_BGR2RGB
            )

            img = Image.fromarray(rgb_frame)

            # Calculate auto width once from the first frame if metadata was unavailable
            if render_width is None:
                render_width = get_auto_width(
                    img.width, img.height, mode
                )

            # Render frame
            output = renderer(img, render_width)

            # Synchronize playback timing
            target_time = start_time + frame_index / fps
            delay = target_time - time.perf_counter()

            if delay > 0:
                time.sleep(delay)

            # Display frame
            footer = "\n\033[0m\033[2KPress Ctrl+C to stop video"
            sys.stdout.write("\033[H" + output+footer)
            sys.stdout.flush()

            frame_index += 1
            displayed_frames += 1

    except KeyboardInterrupt:
        pass

    finally:
        cap.release()

        sys.stdout.write("\033[0m\033[?25h\n")
        sys.stdout.flush()

    # Playback statistics
    total_frames = displayed_frames + skipped_frames

    skip_percentage = (
        skipped_frames / total_frames * 100
        if total_frames > 0 else 0
    )

    print("\nPlayback Statistics")
    print("-" * 35)
    print(f"Total frames:     {total_frames}")
    print(f"Displayed frames: {displayed_frames}")
    print(f"Skipped frames:   {skipped_frames}")
    print(f"Skip percentage:  {skip_percentage:.2f}%")