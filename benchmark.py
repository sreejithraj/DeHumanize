import time
from dehumanize.renderers import RENDERERS
from dehumanize.players.video import extract_frame, get_video_info
import cv2
import sys
from PIL import Image


def benchmark(path, width=80, iterations=100):
    img = extract_frame(path, 0)

    info = get_video_info(path)
    fps = info["fps"]

    if not fps > 0:
        fps = 30.0

    frame_budget = 1000 / fps

    print(f"\nVideo FPS: {fps:.2f}")
    print(f"Frame budget: {frame_budget:.2f} ms")
    print(f"Rendering width: {width}")
    print(f"Iterations: {iterations}\n")

    print(f"{'Mode':<20}{'Time (ms)':>12}"
          f"{'Max FPS':>12}{'Within budget':>16}")

    print("-" * 60)

    for mode, renderer in RENDERERS.items():

        # Warm-up
        renderer(img, width)

        start = time.perf_counter()

        for _ in range(iterations):
            renderer(img, width)

        elapsed = time.perf_counter() - start

        avg_time = elapsed / iterations
        avg_ms = avg_time * 1000

        max_fps = 1 / avg_time

        status = "YES" if avg_ms <= frame_budget else "NO"

        print(f"{mode:<20}{avg_ms:>12.2f}"
              f"{max_fps:>12.2f}{status:>16}")

def benchmark_playback(path, mode="ascii", width=80, frames=100):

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

    decode_time = 0
    conversion_time = 0
    render_time = 0
    display_time = 0

    count = 0

    try:
        sys.stdout.write("\033[2J\033[H\033[?25l")
        sys.stdout.flush()

        while count < frames:

            # 1. Decode
            start = time.perf_counter()

            success, frame = cap.read()

            if not success:
                break

            decode_time += time.perf_counter() - start

            # 2. Convert
            start = time.perf_counter()

            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(rgb_frame)

            conversion_time += time.perf_counter() - start

            # 3. Render
            start = time.perf_counter()

            output = renderer(img, width)

            render_time += time.perf_counter() - start

            # 4. Display
            start = time.perf_counter()

            sys.stdout.write("\033[H" + output)
            sys.stdout.flush()

            display_time += time.perf_counter() - start

            count += 1

    except KeyboardInterrupt:
        pass

    finally:
        cap.release()

        sys.stdout.write("\033[0m\033[?25h\033[2J\033[H")
        sys.stdout.flush()

    if count == 0:
        print("No frames processed")
        return

    total_time = (
        decode_time
        + conversion_time
        + render_time
        + display_time
    )

    avg_ms = total_time / count * 1000
    max_fps = count / total_time

    print(f"Mode: {mode}")
    print(f"Width: {width}")
    print(f"Frames processed: {count}")
    print(f"Target FPS: {fps:.2f}")
    print(f"Frame budget: {1000 / fps:.2f} ms")

    print("\nAverage time per frame:")
    print("-" * 35)

    print(f"Decoding:    {decode_time/count*1000:.2f} ms")
    print(f"Conversion:  {conversion_time/count*1000:.2f} ms")
    print(f"Rendering:   {render_time/count*1000:.2f} ms")
    print(f"Display:     {display_time/count*1000:.2f} ms")

    print("-" * 35)
    print(f"Total:       {avg_ms:.2f} ms")
    print(f"Maximum FPS: {max_fps:.2f}")

if __name__ == "__main__":
    benchmark("media/test1.mp4")