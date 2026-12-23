from PIL import Image
import numpy as np


DOT_WEIGHTS = np.array([
    [1, 8],
    [2, 16],
    [4, 32],
    [64, 128]
], dtype=np.uint16)


def render(img, width=80):

    w, h = img.size
    height = max(1, int(h / w * width * 0.5))

    img = img.resize(
        (width * 2, height * 4),
        Image.Resampling.LANCZOS
    )

    mask = img.convert("L").convert("1")

    pixels = np.asarray(img)
    mask_pixels = np.asarray(mask)

    # Group pixels into 4x2 Braille cells
    pixel_blocks = pixels.reshape(
        height, 4, width, 2, 3
    ).transpose(0, 2, 1, 3, 4)

    mask_blocks = mask_pixels.reshape(
        height, 4, width, 2
    ).transpose(0, 2, 1, 3)

    # Calculate Braille character values
    values = (mask_blocks * DOT_WEIGHTS).sum(
        axis=(2, 3)
    )

    # Count active dots
    counts = mask_blocks.sum(axis=(2, 3))

    # Sum RGB values of active dots
    rgb_sums = (
        pixel_blocks * mask_blocks[..., None]
    ).sum(axis=(2, 3))

    # Calculate average RGB and ensure integer values
    colors = (
        rgb_sums // np.maximum(counts[..., None], 1)
    ).astype(np.uint8)

    # Convert NumPy arrays into native Python lists
    values = values.tolist()
    counts = counts.tolist()
    colors = colors.tolist()

    # Generate Braille characters and ANSI sequences
    lines = []

    for y in range(height):
        line = []

        for x in range(width):

            char = chr(0x2800 + values[y][x])

            if counts[y][x]:
                r, g, b = colors[y][x]

                line.append(
                    f"\033[38;2;{r};{g};{b}m{char}"
                )
            else:
                line.append(char)

        lines.append("".join(line) + "\033[0m")

    return "\n".join(lines)