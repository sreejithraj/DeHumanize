import sys

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

from dehumanize.renderers import RENDERERS
from dehumanize.players.webcam import detect_cameras

console = Console()

ACCENT = "bright_green"


# ==================== LOGOS ====================

LOGO = """
██████╗ ███████╗██╗  ██╗██╗   ██╗███╗   ███╗ █████╗ ███╗   ██╗██╗███████╗███████╗
██╔══██╗██╔════╝██║  ██║██║   ██║████╗ ████║██╔══██╗████╗  ██║██║╚══███╔╝██╔════╝
██║  ██║█████╗  ███████║██║   ██║██╔████╔██║███████║██╔██╗ ██║██║  ███╔╝ █████╗
██║  ██║██╔══╝  ██╔══██║██║   ██║██║╚██╔╝██║██╔══██║██║╚██╗██║██║ ███╔╝  ██╔══╝
██████╔╝███████╗██║  ██║╚██████╔╝██║ ╚═╝ ██║██║  ██║██║ ╚████║██║███████╗███████╗
╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝╚══════╝╚══════╝
"""

COMPACT_LOGO = """
█▀▄ █▀▀ █ █ █ █ █▄ ▄█ ▄▀█ █▄ █ █ ▀█ █▀▀
█▄▀ ██▄ █▀█ █▄█ █ ▀ █ █▀█ █ ▀█ █ █▄ ██▄
"""


# ==================== RENDERING MODES ====================

MODE_INFO = {
    "ascii": (
        "ASCII",
        "Classic text characters",
        "@%#*+=-:."
    ),
    "ascii_color": (
        "ASCII Color",
        "RGB text characters",
        "@%#*+=-:."
    ),
    "braille": (
        "Braille",
        "High-detail Unicode dots",
        "⣿⣷⣶⣤⡀"
    ),
    "braille_color": (
        "Braille Color",
        "Colored Unicode dots",
        "⣿⣷⣶⣤⡀"
    ),
    "shadeblock": (
        "Shadeblock",
        "Grayscale block shading",
        "█▓▒░"
    ),
    "shadeblock_color": (
        "Shadeblock Color",
        "RGB block shading",
        "█▓▒░"
    ),
    "halfblock": (
        "Halfblock",
        "Grayscale half-block pixels",
        "▀▄▀▄▀"
    ),
    "halfblock_color": (
        "Halfblock Color",
        "Full RGB half-block pixels",
        "▀▄▀▄▀"
    ),
}


# ==================== TERMINAL UTILITIES ====================

def clear_screen():

    sys.stdout.write("\033[0m\033[2J\033[H")
    sys.stdout.flush()


def panel_width():

    return min(78, console.width)


def get_adaptive_logo():

    terminal_width = console.width
    terminal_height = console.height

    logos = [
        (LOGO, 25),
        (COMPACT_LOGO, 15),
        ("DeHumanize", 0)
    ]

    for logo, min_height in logos:

        logo = logo.strip("\n")

        logo_width = max(
            len(line) for line in logo.splitlines()
        )

        if (
            logo_width <= terminal_width - 1
            and terminal_height >= min_height
        ):
            return logo

    return "DeHumanize"


def create_preview(mode, sample):

    preview = Text()

    colors = [
        "#ff5555",
        "#ffaa00",
        "#ffff55",
        "#55ff55",
        "#55ffff",
        "#5555ff",
        "#ff55ff"
    ]

    for i, char in enumerate(sample):

        if mode.endswith("_color"):
            color = colors[i % len(colors)]
        else:
            color = "white"

        preview.append(char, style=color)

    return preview


# ==================== HEADER ====================

def show_header():

    clear_screen()

    console.print(
        get_adaptive_logo(),
        style=f"bold {ACCENT}",
        highlight=False
    )


    console.print(
        "v1.0.0 // Terminal Media Engine\n",
        style="dim",
        highlight=False
    )


# ==================== MAIN MENU ====================

def show_main_menu():

    show_header()

    table = Table(
        box=None,
        show_header=False,
        padding=(0, 2)
    )

    table.add_column(style=f"bold {ACCENT}")
    table.add_column(style="bold white")
    table.add_column(style="dim")

    table.add_row(
        "01", "Image", "Render a static image"
    )

    table.add_row(
        "02", "Video", "Real-time video playback"
    )

    table.add_row(
        "03", "Webcam", "Live camera rendering"
    )

    table.add_row(
        "04", "Exit", "Terminate session"
    )

    console.print(
        Panel(
            table,
            title="MAIN MENU",
            border_style=ACCENT,
            box=box.ROUNDED,
            width=panel_width()
        )
    )

    return ask("Select media type").lstrip("0")


# ==================== USER INPUT ====================

def ask(message):

    console.print()

    return console.input(
        f"[{ACCENT}]❯[/{ACCENT}] {message}: "
    ).strip()


def select_source():

    path = ask(
        "Enter file path or URL"
    ).strip('"')

    if not path:
        raise ValueError(
            "Media path or URL cannot be empty"
        )

    return path

def select_camera():

    console.print()

    with console.status(
        f"[{ACCENT}]Detecting available cameras...[/{ACCENT}]",
        spinner="dots"
    ):
        cameras = detect_cameras()

    if not cameras:

        console.print(
            "Unable to detect cameras automatically.",
            style="yellow"
        )

        return select_camera_manually()

    table = Table(
        box=None,
        show_header=False,
        padding=(0, 2)
    )

    table.add_column(style=f"bold {ACCENT}")
    table.add_column(style="bold white")

    for i, camera in enumerate(cameras, start=1):

        table.add_row(
            f"{i:02}",
            camera["name"]
        )

    manual_option = len(cameras) + 1

    table.add_row(
        f"{manual_option:02}",
        "Manual selection"
    )

    console.print(
        Panel(
            table,
            title="SELECT CAMERA",
            border_style=ACCENT,
            box=box.ROUNDED,
            width=panel_width()
        )
    )

    choice = int(ask("Select camera"))

    if choice == manual_option:

        return select_camera_manually()

    if not 1 <= choice <= len(cameras):

        raise ValueError("Invalid camera selection")

    return cameras[choice - 1]["index"]

def select_camera_manually():

    value = ask("Enter camera index (default 0)")

    camera_index = int(value or "0")

    if camera_index < 0:

        raise ValueError("Invalid camera index")

    return camera_index
# ==================== MODE SELECTION ====================

def select_mode():

    modes = list(RENDERERS.keys())

    table = Table(
        box=box.SIMPLE,
        header_style=f"bold {ACCENT}",
        expand=True
    )

    table.add_column(
        "No.",
        style=ACCENT
    )

    table.add_column(
        "Rendering Mode",
        style="bold white"
    )

    table.add_column(
        "Description",
        style="dim"
    )

    show_preview = console.width >= 78

    if show_preview:

        table.add_column(
            "Preview",
            no_wrap=True
        )

    for i, mode in enumerate(modes, start=1):

        name, description, sample = MODE_INFO.get(
            mode, (mode, "", "")
        )

        if show_preview:

            table.add_row(
                str(i),
                name,
                description,
                create_preview(mode, sample)
            )

        else:

            table.add_row(
                str(i),
                name,
                description
            )

    console.print()

    console.print(
        Panel(
            table,
            title="RENDERING MODES",
            border_style=ACCENT,
            box=box.ROUNDED,
            width=panel_width()
        )
    )

    choice = int(
        ask("Select rendering mode")
    )

    if not 1 <= choice <= len(modes):
        raise ValueError("Invalid rendering mode")

    return modes[choice - 1]


# ==================== RESOLUTION ====================

def select_width():

    console.print(
        "\n[bold]Rendering Resolution[/bold]"
    )

    console.print(
        "Press Enter for automatic terminal fitting.",
        style="dim"
    )

    value = ask("Rendering width")

    if not value:
        return None

    width = int(value)

    if width <= 0:
        raise ValueError("Width must be positive")

    return width


# ==================== ERROR & NAVIGATION ====================

def show_error(message):

    console.print()

    console.print(
        Panel(
            Text(str(message), style="red"),
            title="ERROR",
            border_style="red",
            expand=False
        )
    )


def wait_for_menu():

    console.input(
        "\n[dim]Press Enter to return to main menu...[/dim]"
    )


def show_exit():

    try:

        console.print(
            "\n[bright_green]Session terminated.[/bright_green]"
        )

        console.print(
            "Thank you for using DeHumanize.",
            style="dim"
        )

    except (KeyboardInterrupt, EOFError):
        pass