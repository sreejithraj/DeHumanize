from PIL import Image, ImageOps
from urllib.request import urlopen, Request
from urllib.error import URLError
from io import BytesIO


MAX_IMAGE_SIZE = 25 * 1024 * 1024
DOWNLOAD_TIMEOUT = 15


def preprocess(img):

    img = ImageOps.exif_transpose(img)

    if "A" in img.getbands() or "transparency" in img.info:

        img = img.convert("RGBA")

        background = Image.new(
            "RGBA", img.size, (0, 0, 0, 255)
        )

        img = Image.alpha_composite(background, img)

    return img.convert("RGB")


def is_url(path):

    return str(path).lower().startswith(
        ("http://", "https://")
    )


def load_online_image(url):

    request = Request(
        url,
        headers={"User-Agent": "DeHumanize/1.0"}
    )

    try:

        with urlopen(
            request, timeout=DOWNLOAD_TIMEOUT
        ) as response:

            data = response.read(MAX_IMAGE_SIZE + 1)

            if len(data) > MAX_IMAGE_SIZE:
                raise ValueError(
                    "Online image exceeds 25 MB limit"
                )

    except (URLError, TimeoutError) as e:

        raise ValueError(
            f"Unable to download image: {e}"
        ) from e

    with Image.open(BytesIO(data)) as img:

        return preprocess(img)


def load_image(path):

    if is_url(path):
        return load_online_image(path)

    with Image.open(path) as img:
        return preprocess(img)