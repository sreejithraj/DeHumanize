from PIL import Image, ImageOps

def render(img, width=80):
    

    w, h = img.size

    height = max(2, int(h / w * width))
    height += height % 2

    img = img.resize(
        (width, height),
        Image.Resampling.LANCZOS
    )

    pixels = img.load()
    lines = []

    for y in range(0, height, 2):
        line = ""

        for x in range(width):
            r1, g1, b1 = pixels[x, y]
            r2, g2, b2 = pixels[x, y + 1]

            line += (
                f"\033[38;2;{r1};{g1};{b1}m"
                f"\033[48;2;{r2};{g2};{b2}m"
                "▀"
            )

        lines.append(line + "\033[0m")

    return "\n".join(lines)