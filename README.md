```text
██████╗ ███████╗██╗  ██╗██╗   ██╗███╗   ███╗ █████╗ ███╗   ██╗██╗███████╗███████╗
██╔══██╗██╔════╝██║  ██║██║   ██║████╗ ████║██╔══██╗████╗  ██║██║╚══███╔╝██╔════╝
██║  ██║█████╗  ███████║██║   ██║██╔████╔██║███████║██╔██╗ ██║██║  ███╔╝ █████╗
██║  ██║██╔══╝  ██╔══██║██║   ██║██║╚██╔╝██║██╔══██║██║╚██╗██║██║ ███╔╝  ██╔══╝
██████╔╝███████╗██║  ██║╚██████╔╝██║ ╚═╝ ██║██║  ██║██║ ╚████║██║███████╗███████╗
╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝╚══════╝╚══════╝
```

# DEHUMANIZE // MEDIA BEYOND PIXELS

**Pixels are optional.**

\
\
\


A terminal-based media rendering engine that transforms images, videos and live webcam feeds into ASCII characters, Unicode patterns and ANSI-colored text.


---

## [01] // SYSTEM PREVIEW

### Video Playback

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/assets/neon.gif" width="100%" alt="Neon video demo">
      <br>
      <code>NEON // ASCII COLOR</code>
    </td>
    <td align="center" width="50%">
      <img src="docs/assets/countdown.gif" width="100%" alt="Countdown video demo">
      <br>
      <code>COUNTDOWN // HALF BLOCK</code>
    </td>
  </tr>
</table>

### Terminal Interface

<p align="center">
  <img src="docs/assets/5.png" width="100%" alt="Main menu">
  <br>
  <code>01 // MAIN MENU</code>
</p>

<p align="center">
  <img src="docs/assets/6.png" width="100%" alt="Rendering menu">
  <br>
  <code>02 // RENDERING MODE SELECTION</code>
</p>

---

## [02] // CAPABILITIES

- **Image rendering** — Convert local and online images into terminal art.

- **Video playback** — Watch videos directly inside your terminal.

- **Live webcam** — Render real-time camera feeds with named device selection.

- **Eight rendering modes** — From classic ASCII to full-color Unicode half-blocks.

- **Automatic terminal fitting** — Calculate rendering dimensions based on available terminal space.

- **True-color rendering** — 24-bit RGB output through ANSI escape sequences.

- **Frame synchronization** — Maintain video playback timing through adaptive frame skipping.

- **Performance statistics** — Monitor playback performance and dropped frames.

- **Interactive interface** — Responsive terminal menus powered by Rich.

- **Online media** — Load images and supported direct video URLs.

---

## [03] // RENDERING MODES

| ID | Mode | Character set | Color |
| - | - | - | - |
| 01 | ASCII | ` .:-=+*#%@` | Monochrome |
| 02 | ASCII Color | ` .:-=+*#%@` | RGB |
| 03 | Braille | `⣿⣷⣶⣤⡀` | Monochrome |
| 04 | Braille Color | `⣿⣷⣶⣤⡀` | RGB |
| 05 | Shadeblock | `░▒▓█` | Monochrome |
| 06 | Shadeblock Color | `░▒▓█` | RGB |
| 07 | Halfblock | `▀▄` | Grayscale |
| 08 | Halfblock Color | `▀▄` | RGB |

### Visual Comparison

The same source image rendered using all eight rendering modes.

<p align="center">
  <img src="docs/assets/dog.png" width="70%" alt="Original source image">
  <br>
  <code>00 // SOURCE IMAGE</code>
</p>

#### ASCII

Classic character-based rendering using varying character densities.

<p align="center">
  <img src="docs/assets/4.png" width="100%" alt="ASCII rendering comparison">
</p>

#### Braille

High-density rendering using Unicode Braille patterns,
with eight addressable dots per character.

<p align="center">
  <img src="docs/assets/3.png" width="100%" alt="Braille rendering comparison">
</p>

#### Shade Block

Brightness-based rendering using Unicode shading characters.

<p align="center">
  <img src="docs/assets/2.png" width="100%" alt="Shade block rendering comparison">
</p>

#### Half Block

Pixel-like rendering using foreground and background colors
to represent two vertically adjacent pixels per character.

<p align="center">
  <img src="docs/assets/1.png" width="100%" alt="Half block rendering comparison">
</p>

---


Each rendering mode provides a different balance between visual detail, character density and computational cost.

---

## [04] // INSTALLATION

### System requirements

- Windows

- Python 3.14 or later

- A Unicode-capable terminal with ANSI true-color support

- A compatible camera for webcam functionality

Windows Terminal is recommended for the best visual experience.

### Install using pipx (recommended)

```powershell
python -m pip install pipx
python -m pipx ensurepath
```

Restart your terminal.

Once DeHumanize is published on PyPI:

```powershell
pipx install dehumanize
```

### Install using pip

Once published:

```powershell
pip install dehumanize
```

### Launch

```powershell
dehumanize
```

Alternatively:

```powershell
python -m dehumanize
```

---

## [05] // OPERATING INSTRUCTIONS

Launch DeHumanize and select your media source.

```text
╭──────────────── MAIN MENU ────────────────╮
│                                           │
│  01  Image     Render a static image      │
│  02  Video     Real-time video playback   │
│  03  Webcam    Live camera rendering      │
│  04  Exit      Terminate session          │
│                                           │
╰───────────────────────────────────────────╯

❯ Select media type:
```

### Image

1. Select Image.

2. Enter a local file path or direct image URL.

3. Select a rendering mode.

4. Enter a custom rendering width or press Enter for automatic fitting.

### Video

1. Select Video.

2. Enter a local video path or supported direct video URL.

3. Select a rendering mode.

4. Choose automatic or manual rendering resolution.

Press `Ctrl+C` to stop playback.

### Webcam

1. Select Webcam.

2. Choose a detected camera by name or enter a camera index manually.

3. Select a rendering mode.

4. Choose the rendering resolution.

Press `Ctrl+C` to stop the camera feed.

---

## [06] // PERFORMANCE

DeHumanize uses NumPy-based optimizations in its Braille renderers to reduce Python-level pixel processing overhead.

### Renderer benchmark

```text
RENDER WIDTH     : 160 characters
ITERATIONS       : 100 per renderer
SOURCE VIDEO FPS : 30
FRAME BUDGET     : 33.33 ms
```

| Rendering mode | Average time | Theoretical render FPS |
| - | -: | -: |
| ASCII | 2.83 ms | 353.01 |
| ASCII Color | 9.94 ms | 100.59 |
| Braille | 4.45 ms | 224.82 |
| Braille Color | 15.49 ms | 64.54 |
| Shadeblock | 3.14 ms | 318.82 |
| Shadeblock Color | 10.96 ms | 91.24 |
| Halfblock | 9.38 ms | 106.59 |
| Halfblock Color | 12.73 ms | 78.53 |

All eight renderers operated within the 33.33 ms rendering budget in this development benchmark.

These measurements represent renderer execution time, not actual playback FPS. Video decoding, terminal output, camera capture, hardware and rendering resolution affect real-world performance.

---

## [07] // ARCHITECTURE

```text
                    MEDIA INPUT
                         │
           ┌─────────────┼─────────────┐
           │             │             │
         IMAGE         VIDEO         WEBCAM
           │             │             │
           └─────────────┼─────────────┘
                         │
                  FRAME PROCESSING
                         │
                  RESOLUTION FITTING
                         │
                   RENDERING ENGINE
                         │
           ┌─────────────┼─────────────┐
           │             │             │
         ASCII        UNICODE      ANSI RGB
           │             │             │
           └─────────────┼─────────────┘
                         │
                    TERMINAL
```

### Built with

| Technology | Purpose |
| - | - |
| Python | Application core |
| Pillow | Image processing and resampling |
| OpenCV | Video decoding and webcam capture |
| NumPy | Vectorized rendering operations |
| Rich | Interactive terminal interface |
| Pygrabber | Windows DirectShow camera discovery |

### Project structure

```text
dehumanize/
├── __init__.py
├── __main__.py
├── main.py
├── players/
│   ├── image.py
│   ├── video.py
│   └── webcam.py
├── renderers/
│   ├── ascii.py
│   ├── ascii_color.py
│   ├── braille.py
│   ├── braille_color.py
│   ├── shadeblock.py
│   ├── shadeblock_color.py
│   ├── halfblock.py
│   └── halfblock_color.py
├── ui/
│   └── menu.py
└── utils/
    ├── preprocessing.py
    └── resolution.py
```

---

## [08] // DEVELOPMENT

From the cloned repository:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m dehumanize
```

### Run benchmarks

With a local test video:

```powershell
python -c "from benchmark import benchmark; benchmark('media/test1.mp4', 160)"
```

Replace the example media path with your own video file.

### Build distributions

```powershell
python -m pip install build
python -m build
```

---

## [09] // KNOWN LIMITATIONS

- Windows is the officially supported platform for v1.0.0.

- Video playback does not include audio.

- YouTube, Instagram and other streaming platform page URLs are not supported.

- Online video playback depends on the source format and OpenCV compatibility.

- Online image downloads are limited to 25 MB.

- Automatic terminal fitting occurs at the beginning of rendering rather than dynamically during playback.

- Playback performance depends on terminal speed, hardware and rendering resolution.

- Camera availability depends on Windows DirectShow device support.

---

## [10] // CONTRIBUTING

Bug reports, suggestions, performance improvements and pull requests are welcome.

When reporting an issue, include your Python version, Windows version, terminal application, rendering mode and relevant error output.

---

## [11] // LICENSE

Released under the [MIT License](LICENSE).

Copyright © 2026 Sreejith Raj.

---

```text
> SESSION TERMINATED.
> MEDIA BEYOND PIXELS.
> END OF TRANSMISSION_
```
