from utils.preprocessing import load_image
from renderers import RENDERERS



def play_image(path, mode="ascii", width=80):

    if mode not in RENDERERS:
        raise ValueError("Invalid rendering mode")

    img = load_image(path)

    renderer = RENDERERS[mode]

    output = renderer(img, width)

    print(output)