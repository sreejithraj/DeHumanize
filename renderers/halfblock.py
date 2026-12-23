from PIL import Image, ImageOps

def render(img, width=80):
    img = img.convert("L")

    w, h = img.size
    height = max(2, int(h / w * width))
    height += height % 2

    img = img.resize((width, height), Image.Resampling.LANCZOS)
    pixels = img.load()

    lines = []

    for y in range(0, height, 2):
        line = ""

        for x in range(width):
            top = pixels[x, y]
            bottom = pixels[x, y+1]

            line += (
                f"\033[38;2;{top};{top};{top}m"
                f"\033[48;2;{bottom};{bottom};{bottom}m"
                "▀"
            )

        lines.append(line + "\033[0m")

    return "\n".join(lines)