from PIL import Image
import numpy as np


DOT_WEIGHTS = np.array([
    [1, 8],
    [2, 16],
    [4, 32],
    [64, 128]
], dtype=np.uint16)


def render(img, width=80):

    img = img.convert("L")

    w, h = img.size
    height = max(1, int(h / w * width * 0.5))

    img = img.resize(
        (width * 2, height * 4),
        Image.Resampling.LANCZOS
    )

    img = img.convert("1")

    pixels = np.asarray(img)

    # Group pixels into 4x2 Braille cells
    blocks = pixels.reshape(
        height, 4, width, 2
    ).transpose(0, 2, 1, 3)

    # Calculate Braille character values
    values = (blocks * DOT_WEIGHTS).sum(
        axis=(2, 3)
    )

    # Convert to native Python lists
    values = values.tolist()

    # Generate Braille characters
    lines = []

    for row in values:
        line = "".join(
            chr(0x2800 + value) for value in row
        )

        lines.append(line)

    return "\n".join(lines)