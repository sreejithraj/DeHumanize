from PIL import Image, ImageOps

SHADE_CHARS = " ░▒▓█"

def render(img, width=80):
    img = img.convert("L")

    w, h = img.size
    height = max(1, int(h / w * width * 0.5))

    img = img.resize((width, height), Image.Resampling.LANCZOS)

    pixels = img.get_flattened_data()
    output = ""

    for pixel in pixels:
        index = pixel * (len(SHADE_CHARS)-1) // 255
        output += SHADE_CHARS[index]

    lines = []

    for i in range(0, len(output), width):
        lines.append(output[i:i+width])

    return "\n".join(lines)