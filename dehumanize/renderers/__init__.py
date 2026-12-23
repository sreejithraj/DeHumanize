from . import ascii
from . import ascii_color
from . import braille
from . import braille_color
from . import shadeblock
from . import shadeblock_color
from . import halfblock
from . import halfblock_color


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