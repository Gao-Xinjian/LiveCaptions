# Installation

Use the [packaged app](#packaged-app), or set it up from source on [Windows](#from-source-windows) or
[macOS](#from-source-macos).

## Packaged app

CI uploads a zip for Windows and one for macOS as artifacts. Unzip it and run `LiveCaptions.exe` (Windows) or
`LiveCaptions.app` (macOS). The Windows package from CI runs on the CPU only; for the GPU, build a package locally
(see [Development](development.md#packaging)).

- **Opening on macOS**: the app is not signed by Apple. After unzipping, open it with right-click → Open (or System
  Settings → Privacy & Security → Open Anyway), or run `xattr -dr com.apple.quarantine LiveCaptions.app`.
- **Models** are not included. While none is installed, a first-run dialog offers to download one.
- **Permissions**: on macOS the app asks for the microphone and for recording system audio under its own name.
- **Logs**: `%LOCALAPPDATA%\LiveCaptions\Logs\livecaptions.log` (Windows) or
  `~/Library/Logs/LiveCaptions/livecaptions.log` (macOS), with the previous run's log next to it.

## From source: Windows

Needs Python 3.11+, CMake 3.21+, the Visual Studio C++ build tools and, for the GPU, the
[Vulkan SDK](https://vulkan.lunarg.com/sdk/home).

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev,chinese,audio-formats,faster-whisper,translation]"
.venv\Scripts\python scripts\build_native.py            # Vulkan; --gpu cpu without the Vulkan SDK
.venv\Scripts\python -m livecaptions
```

whisper.cpp and llama.cpp are taken from `../whisper.cpp` and `../llama.cpp` if they are there, otherwise CMake fetches
the pinned versions (fetching llama.cpp needs CMake 3.28+). The `translation` extra (CTranslate2, SentencePiece) is
only needed for the NLLB-200 and Opus-MT translation models; GGUF models run in `lc_native`.

## From source: macOS

Needs macOS 13.3+ (system audio: 14.2+), Python 3.11+, CMake 3.28+ and the Xcode command line tools
(`xcode-select --install`).

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[dev,chinese,audio-formats,faster-whisper,translation]"
.venv/bin/python scripts/build_native.py            # Metal and the Core Audio process tap
.venv/bin/python -m livecaptions
```

whisper.cpp and llama.cpp are found as on Windows. From a terminal, the microphone and system audio permissions go to the terminal app
(System Settings → Privacy & Security).
