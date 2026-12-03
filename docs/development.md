# Development

Set up the source first: see [Installation](install.md).

## Layout

```
livecaptions/
  audio/              audio sources (live capture through lc_native, or a WAV file replayed) and device list
  config/             settings schema with UI metadata, TOML storage, term profiles
  engines/            recognition backends behind one interface: whisper.cpp and faster-whisper
  filters/            hallucination filters and Traditional to Simplified Chinese
  forward/            caption bus, share server and its web page
  models/             model registry (registry.json), download and deletion
  output/             session folders: audio recording and transcript writers
  stats/              memory, CPU, GPU, inference load and battery readings for the monitor strip
  streaming/          the three streaming policies, audio buffer, endpointing and Whisper's prompt
  translate/          translation of finished lines on its own thread: llama.cpp (GGUF) and CTranslate2 engines
  ui/                 Qt windows (settings forms generated from the schema); i18n/zh_CN.py holds the Chinese text
  vad/                voice activity detection: Silero, TEN VAD, adaptive energy threshold; automatic gain
  __init__.py         app name, version and sample rate
  __main__.py         runs the app with python -m livecaptions
  main.py             entry point: single instance, Qt application, controller
  native.py           ctypes bindings (struct sizes are checked against the library)
  pipeline.py         capture -> VAD -> streaming policy -> engine -> filters -> writers, on its own thread
  power.py            process priority and Windows efficiency mode (EcoQoS)
  selfcheck.py        --self-check of an install
native/lc_native/     C++ library for ctypes: miniaudio capture, whisper.cpp, Silero VAD, llama.cpp, macOS process tap (one DLL / dylib)
packaging/            PyInstaller spec and entry script
scripts/              build_native.py (lc_native), build_app.py (PyInstaller package)
tools/                replay.py: feeds a WAV file through the pipeline as if it were live
```

## Building the native library

`scripts/build_native.py` builds `lc_native` with CMake and copies it into `livecaptions/bin`.

| Option | Meaning | Default |
|---|---|---|
| `--gpu` | `vulkan`, `metal`, `cuda` or `cpu` | Vulkan on Windows, Metal on macOS, otherwise CPU |
| `--portable` | do not optimise for this CPU, for builds to share | off |
| `--whisper-dir` | whisper.cpp source folder | `../whisper.cpp`, or the pinned commit |
| `--llama-dir` | llama.cpp source folder | `../llama.cpp`, or the pinned tag |
| `--no-llama` | leave llama.cpp out: no translation with GGUF models | off |
| `--build-dir` | CMake build folder; keep it short on Windows | `build` |
| `--jobs` | parallel build jobs | CPU count |

## Packaging

`scripts/build_app.py` makes a folder app with PyInstaller and zips it into `dist/`:
`dist/LiveCaptions/LiveCaptions.exe` on Windows (about 370 MB, 145 MB zipped) and `dist/LiveCaptions.app` on macOS.

It uses the `lc_native` in `livecaptions/bin`, so build that first, with `--portable` for a package to share (on
Windows with Vulkan, which the CI package lacks).

```powershell
.venv\Scripts\python scripts\build_native.py --portable
.venv\Scripts\python -m pip install -e ".[package]"
.venv\Scripts\python scripts\build_app.py
```

| Option | Meaning |
|---|---|
| `--no-faster-whisper` | leave faster-whisper out, about 200 MB less |
| `--no-zip` | only build the folder or `.app` |
| `--dist-dir` | output folder (default: `dist`) |

The licences of everything bundled are in the app's `licenses` folder (`_internal/licenses` on Windows,
`Contents/Resources/licenses` on macOS).

## Checking an install

`LiveCaptions --self-check` (from source: `python -m livecaptions --self-check`) checks an install without starting the
app: the native library, faster-whisper and the bundled data. CI runs it on both packages. The exit code is 0 when all
checks pass.

| Option | Meaning |
|---|---|
| `--model M --wav W` | also transcribe the first 30 s of the WAV file with the model |
| `--cpu` | transcribe on the CPU |
| `--ui` | also build the windows (offscreen with `QT_QPA_PLATFORM=offscreen`) |
| `--report FILE` | also write the report to a file; a packaged Windows app has no console |
| `--timeout S` | after S seconds, write where every thread is and exit (for hangs) |
