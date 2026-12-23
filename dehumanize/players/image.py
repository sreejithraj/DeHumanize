from dehumanize.utils.preprocessing import load_image
from dehumanize.utils.resolution import get_auto_width
from dehumanize.renderers import RENDERERS



def play_image(path, mode="ascii", width=80):

    if mode not in RENDERERS:
        raise ValueError("Invalid rendering mode")

    img = load_image(path)

    if width is None:
        width = get_auto_width(img.width, img.height, mode)

    renderer = RENDERERS[mode]

    output = renderer(img, width)

    print(output)