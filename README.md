# Media Downloader Toolkit

A modular Python toolkit for downloading **audio (MP3)** and **video** from YouTube using [yt-dlp](https://github.com/yt-dlp/yt-dlp).  
Includes helper modules for URL parsing, path handling, and optional flag extraction. The toolkit can be used as separate utilities or through a single integrated CLI (`main.py`).

---

## Features
- Download audio in **MP3 format** with high quality.
- Download videos in the best available quality.
- Extract multiple YouTube URLs from a single input.
- Automatically resolve save paths to **Music** and **Videos** folders.
- Interactive CLI (`main.py`) with **keyboard shortcuts**:
  - **A** → Download audio
  - **V** → Download video
  - **C** → Cancel
- **Flag support**:  
  - If a flag (`a`, `v`, or `c`) is passed at the end of the URL input, it will automatically decide the action without user selection.

---

## Requirements
- Python 3.7+
- [yt-dlp](https://pypi.org/project/yt-dlp/)
- FFmpeg (required for audio extraction)
- Windows (uses `msvcrt` for key input; Linux/macOS would require modification)

Install dependencies with:
```bash
pip install yt-dlp
