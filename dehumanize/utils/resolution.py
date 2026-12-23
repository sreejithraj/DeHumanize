import math
import shutil
from dehumanize.renderers import RENDERERS


DEFAULT_TERMINAL_SIZE = (80, 24)
HORIZONTAL_MARGIN = 1
VERTICAL_MARGIN = 2
HALFBLOCK_MODES = {"halfblock", "halfblock_color"}


def _estimate_rows(image_width, image_height, render_width, mode):
    """Estimate rendered row count using each renderer's exact rounding."""
    if mode in HALFBLOCK_MODES:
        pixel_height = max(2, int(image_height / image_width * render_width))
        pixel_height += pixel_height % 2
        return pixel_height // 2

    return max(1, int(image_height / image_width * render_width * 0.5))


def get_auto_width(image_width, image_height, mode="ascii"):
    """Calculate the largest rendering width that fits the current terminal."""
    if mode not in RENDERERS:
        raise ValueError("Invalid rendering mode")

    cols, rows = shutil.get_terminal_size(fallback=DEFAULT_TERMINAL_SIZE)

    if cols <= 0 or rows <= 0:
        cols, rows = DEFAULT_TERMINAL_SIZE

    max_cols = max(1, cols - HORIZONTAL_MARGIN)
    max_rows = max(1, rows - VERTICAL_MARGIN)

    valid_dimensions = (
        isinstance(image_width, (int, float))
        and isinstance(image_height, (int, float))
        and not isinstance(image_width, bool)
        and not isinstance(image_height, bool)
        and math.isfinite(image_width)
        and math.isfinite(image_height)
        and image_width > 0
        and image_height > 0
    )

    if not valid_dimensions:
        return max(1, min(80, max_cols))

    low = 1
    high = max_cols
    best_width = 1

    while low <= high:
        mid = (low + high) // 2

        if _estimate_rows(image_width, image_height, mid, mode) <= max_rows:
            best_width = mid
            low = mid + 1
        else:
            high = mid - 1

    return best_width
