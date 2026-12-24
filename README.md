```text
██████╗ ███████╗██╗  ██╗██╗   ██╗███╗   ███╗ █████╗ ███╗   ██╗██╗███████╗███████╗
██╔══██╗██╔════╝██║  ██║██║   ██║████╗ ████║██╔══██╗████╗  ██║██║╚══███╔╝██╔════╝
██║  ██║█████╗  ███████║██║   ██║██╔████╔██║███████║██╔██╗ ██║██║  ███╔╝ █████╗
██║  ██║██╔══╝  ██╔══██║██║   ██║██║╚██╔╝██║██╔══██║██║╚██╗██║██║ ███╔╝  ██╔══╝
██████╔╝███████╗██║  ██║╚██████╔╝██║ ╚═╝ ██║██║  ██║██║ ╚████║██║███████╗███████╗
╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝╚══════╝╚══════╝
```

# DEHUMANIZE

A terminal-based media rendering engine that transforms images, videos and live webcam feeds into ASCII characters, Unicode patterns and ANSI-colored text.

---

## [01] // SYSTEM PREVIEW

### Video Playback

<table>
  <tr>
    <td align="center" width="50%">
      <img src="https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/docs/assets/neon.gif" width="100%" alt="Neon video demo">
      <br>
      <code>NEON // ASCII COLOR</code>
    </td>
    <td align="center" width="50%">
      <img src="https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/docs/assets/countdown.gif" width="100%" alt="Countdown video demo">
      <br>
      <code>COUNTDOWN // HALF BLOCK</code>
    </td>
  </tr>
</table>

### Terminal Interface

<p align="center">
  <img src="https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/docs/assets/5.png" width="100%" alt="Main menu">
  <br>
  <code>01 // MAIN MENU</code>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/docs/assets/6.png" width="100%" alt="Rendering menu">
  <br>
  <code>02 // RENDERING MODE SELECTION</code>
</p>

---

## [02] // CAPABILITIES

- **Image rendering** — Convert local and online images into terminal art.
- **Video playback** — Watch videos directly inside your terminal.
- **Live webcam** — Render real-time camera feeds with named device selection.
- **Eight rendering modes** — From classic ASCII to full-color Unicode half blocks.
- **Automatic terminal fitting** — Calculate rendering dimensions based on available terminal space.
- **True-color rendering** — 24-bit RGB output through ANSI escape sequences.
- **Frame synchronization** — Maintain video playback timing through adaptive frame skipping.
- **Performance statistics** — Monitor playback performance and skipped frames.
- **Interactive interface** — Responsive terminal menus powered by Rich.
- **Online media** — Load images and supported direct video URLs.

---

## [03] // RENDERING MODES

| ID | Mode | Characters | Color |
|---|---|---|---|
| 01 | ASCII | ` .:-=+*#%@` | Monochrome |
| 02 | ASCII Color | ` .:-=+*#%@` | RGB |
| 03 | Braille | `⣿⣷⣶⣤⡀` | Monochrome |
| 04 | Braille Color | `⣿⣷⣶⣤⡀` | RGB |
| 05 | Shade Block | `░▒▓█` | Monochrome |
| 06 | Shade Block Color | `░▒▓█` | RGB |
| 07 | Half Block | `▀` | Grayscale |
| 08 | Half Block Color | `▀` | RGB |

### Visual Comparison

The same source image rendered using all eight rendering modes.

<p align="center">
  <img src="https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/docs/assets/dog.png" width="70%" alt="Original source image">
  <br>
  <code>00 // SOURCE IMAGE</code>
</p>

#### ASCII

Classic character-based rendering using varying character densities.

<p align="center">
  <img src="https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/docs/assets/4.png" width="100%" alt="ASCII rendering comparison">
</p>

#### Braille

High-density rendering using Unicode Braille patterns, with eight addressable dots per character.

<p align="center">
  <img src="https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/docs/assets/3.png" width="100%" alt="Braille rendering comparison">
</p>

#### Shade Block

Brightness-based rendering using Unicode shading characters.

<p align="center">
  <img src="https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/docs/assets/2.png" width="100%" alt="Shade Block rendering comparison">
</p>

#### Half Block

Pixel-like rendering using foreground and background colors to represent two vertically adjacent pixels per character.

<p align="center">
  <img src="https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/docs/assets/1.png" width="100%" alt="Half Block rendering comparison">
</p>

#### Live Webcam Rendering

Live webcam feeds can be rendered using any of the eight rendering modes.

<p align="center">
  <img src="https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/https://raw.githubusercontent.com/sreejithraj/DeHumanize/main/docs/assets/webcam.png" width="100%" alt="Webcam rendering">
</p>

Each rendering mode provides a different balance between visual detail, character density and computational cost.

---

## [04] // INSTALLATION

### Requirements

- Windows
- Python 3.14+
- Unicode-capable terminal with ANSI true-color support

Windows Terminal is recommended.

### Quick Start

```powershell
pip install dehumanize
dehumanize
```

### Alternative Installation

For an isolated installation using pipx:

```powershell
pipx install dehumanize
```

### Update

```powershell
pip install --upgrade dehumanize
```

### Uninstall

```powershell
pip uninstall dehumanize
```

---

## [05] // OPERATING INSTRUCTIONS

Launch DeHumanize and select your media source.

### Image

1. Select Image.
2. Enter a local file path or direct image URL.
3. Select a rendering mode.
4. Enter a custom rendering width or press Enter for automatic fitting.

### Video

1. Select Video.
2. Enter a local video path or supported direct video URL.
3. Select a rendering mode.
4. Enter a custom rendering width or press Enter for automatic fitting.

Press `Ctrl+C` to stop playback.

### Webcam

1. Select Webcam.
2. Choose a detected camera by name or enter a camera index manually.
3. Select a rendering mode.
4. Enter a custom rendering width or press Enter for automatic fitting.

Press `Ctrl+C` to stop the camera feed.

---

## [06] // ARCHITECTURE

```text
                    MEDIA INPUT
                         │
           ┌─────────────┼─────────────┐
         IMAGE         VIDEO         WEBCAM
           └─────────────┼─────────────┘
                         │
                  FRAME PROCESSING
                         │
                  RESOLUTION FITTING
                         │
                   RENDERING ENGINE
                         │
                      TERMINAL
```

### Built With

| Technology | Purpose |
|---|---|
| Python | Application core |
| Pillow | Image processing and resampling |
| OpenCV | Video decoding and webcam capture |
| NumPy | Vectorized rendering operations |
| Rich | Interactive terminal interface |
| Pygrabber | Windows DirectShow camera discovery |

---

## [07] // PERFORMANCE

In development benchmarks at a rendering width of 160 characters, all eight rendering modes achieved average rendering times below 16 ms per frame.

Actual playback performance depends on hardware, terminal speed, media decoding and rendering resolution.

### Run Benchmark

From the source repository:

```powershell
python -c "from benchmark import benchmark; benchmark('path/to/video.mp4', 160)"
```

---

## [08] // KNOWN LIMITATIONS

- Windows-only support for v1.0.0.
- Video playback does not include audio.
- Online media requires supported direct media URLs.
- Online image downloads are limited to 25 MB.
- Automatic terminal fitting occurs at the start of rendering.
- Performance varies with hardware and terminal capabilities.

---

## [09] // CONTRIBUTING

Bug reports, suggestions and pull requests are welcome.

---

## [10] // LICENSE

Released under the [MIT License](https://github.com/sreejithraj/DeHumanize/blob/main/LICENSE).

Copyright © 2026 Sreejith Raj.

---

```text
> SESSION TERMINATED.
> END OF TRANSMISSION_
```
