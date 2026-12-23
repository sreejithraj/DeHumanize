from PIL import Image, ImageOps

DOT_MAP = [
    [0, 3],
    [1, 4],
    [2, 5],
    [6, 7]
]

def render(img, width=80):

    w, h = img.size
    height = max(1, int(h / w * width * 0.5))

    img = img.resize(
        (width * 2, height * 4),
        Image.Resampling.LANCZOS
    )

    mask = img.convert("L").convert("1")

    pixels = img.load()
    mask_pixels = mask.load()

    lines = []

    for y in range(0, height * 4, 4):
        line = ""

        for x in range(0, width * 2, 2):
            value = 0
            r_sum = g_sum = b_sum = count = 0

            for dy in range(4):
                for dx in range(2):

                    if mask_pixels[x+dx, y+dy]:
                        value |= 1 << DOT_MAP[dy][dx]

                        r, g, b = pixels[x+dx, y+dy]

                        r_sum += r
                        g_sum += g
                        b_sum += b
                        count += 1

            char = chr(0x2800 + value)

            if count:
                r = r_sum // count
                g = g_sum // count
                b = b_sum // count

                line += f"\033[38;2;{r};{g};{b}m{char}"
            else:
                line += char

        lines.append(line + "\033[0m")

    return "\n".join(lines)