from PIL import Image, ImageOps

ASCII_CHARS = " .:-=+*#%@"

def render(img, width=80):

    w, h = img.size
    height = max(1, int(h / w * width * 0.5))

    img = img.resize((width, height), Image.Resampling.LANCZOS)
    pixels = img.load()

    lines = []

    for y in range(height):
        line = ""

        for x in range(width):
            r, g, b = pixels[x, y]

            brightness = 0.299*r + 0.587*g + 0.114*b
            index = int(brightness * (len(ASCII_CHARS)-1) / 255)

            char = ASCII_CHARS[index]
            line += f"\033[38;2;{r};{g};{b}m{char}"

        lines.append(line + "\033[0m")

    return "\n".join(lines)