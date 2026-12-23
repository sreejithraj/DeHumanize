from PIL import Image, ImageOps

ASCII_CHARS = " .:-=+*#%@"

def render(img, width=80):

    w, h = img.size
    height = max(1, int((h / w) * width * 0.5))

    img = img.convert("L")
    img = img.resize((width, height), Image.Resampling.LANCZOS)

    pixels = img.get_flattened_data()

    ascii_str = ""

    for pixel in pixels:
        index = pixel * (len(ASCII_CHARS) - 1) // 255
        ascii_str += ASCII_CHARS[index]

    lines = []

    for i in range(0, len(ascii_str), width):
        lines.append(ascii_str[i:i + width])

    return "\n".join(lines)