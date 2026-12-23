from PIL import Image, ImageOps

DOT_MAP = [
    [0, 3],
    [1, 4],
    [2, 5],
    [6, 7]
]

def render(img, width=80):
    img = img.convert("L")

    w, h = img.size
    height = max(1, int(h / w * width * 0.5))

    img = img.resize(
        (width * 2, height * 4),
        Image.Resampling.LANCZOS
    )

    img = img.convert("1")
    pixels = img.load()

    lines = []

    for y in range(0, height * 4, 4):
        line = ""

        for x in range(0, width * 2, 2):
            value = 0

            for dy in range(4):
                for dx in range(2):
                    if pixels[x+dx, y+dy]:
                        value |= 1 << DOT_MAP[dy][dx]

            line += chr(0x2800 + value)

        lines.append(line)

    return "\n".join(lines)