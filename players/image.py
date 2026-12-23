from utils.preprocessing import load_image

from renderers import (
    ascii,
    ascii_color,
    braille,
    braille_color,
    shadeblock,
    shadeblock_color,
    halfblock,
    halfblock_color
)

RENDERERS = {
    "ascii": ascii.render,
    "ascii_color": ascii_color.render,
    "braille": braille.render,
    "braille_color": braille_color.render,
    "shadeblock": shadeblock.render,
    "shadeblock_color": shadeblock_color.render,
    "halfblock": halfblock.render,
    "halfblock_color": halfblock_color.render
}


def play_image(path, mode="ascii", width=80):

    if mode not in RENDERERS:
        raise ValueError("Invalid rendering mode")

    img = load_image(path)

    renderer = RENDERERS[mode]

    output = renderer(img, width)

    print(output)