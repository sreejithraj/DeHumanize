from PIL import Image, ImageOps

def preprocess(img):
    img = ImageOps.exif_transpose(img)

    if "A" in img.getbands() or "transparency" in img.info:
        img = img.convert("RGBA")

        background = Image.new(
            "RGBA", img.size, (0, 0, 0, 255)
        )

        img = Image.alpha_composite(background, img)

    return img.convert("RGB")


def load_image(path):
    with Image.open(path) as img:
        return preprocess(img)