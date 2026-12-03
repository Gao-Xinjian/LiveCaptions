# LiveCaptions

Live lecture captions for Windows and macOS, made to run on a laptop on battery. It captions the microphone or what the laptop plays, and everything runs locally with [whisper.cpp](https://github.com/ggml-org/whisper.cpp) (GPU through
Vulkan or Metal) or [faster-whisper](https://github.com/SYSTRAN/faster-whisper).

## Features

- **Sources**: microphone, or system audio (Windows; macOS 14.2+, all audio or chosen apps).
- **Streaming**: three policies, for early text (*LocalAgreement-n*), low load (*VAD-chunked*) or a rolling window (*Sliding window*).
- **Power saving**: no inference while nobody speaks (voice activity detection), with a live monitor of the audio, resources and power.
- **Captions**: a floating window (always on top, click-through) or docked in the main window, with scroll back, copy and optional hotkeys.
- **Translation**: finished lines translated locally with llama.cpp (TranslateGemma, Qwen3) or CTranslate2 (NLLB-200, Opus-MT), shown under the original or beside it.
- **Saving**: audio (WAV, FLAC, Opus) and transcripts (txt, srt, vtt, jsonl, md) per session, with their translation, written as it goes.
- **Sharing**: a read-only web page with the live captions and their translation for this computer or the local network.
- **Terms**: per-course term lists that help with names and jargon, editable while running.
- **Interface**: English and Chinese; every setting has a tooltip.

## Usage

1. Install the app or set it up from source: see [Installation](docs/install.md).
2. Start LiveCaptions (from source: `python -m livecaptions` in the virtual environment).
3. On the first run, download the offered model or choose a model file you have. More models are on the **Model** page
   under **Download…**.
4. Choose the microphone or system audio on the **Audio** page, then press **Start**.

To watch the captions in a browser, turn on *Share the captions in a web page* on the **Sharing** page and open
`http://127.0.0.1:8765/`.

To translate the captions, choose a translation model on the **Model** page (**Download…** next to *Translation model*),
then turn on *Translate the captions* on the **Translation** page.

More documentation:

- [Installation](docs/install.md)
- [Translation](docs/translation.md)
- [Sharing](docs/sharing.md)
- [Development](docs/development.md)

## Licence

MIT, see [LICENSE](LICENSE). `lc_native` links in whisper.cpp, llama.cpp and ggml (MIT) and miniaudio (public domain or MIT-0);
packages ship their notices (and those of all bundled Python packages) in `licenses`. The TEN VAD library is not part
of this repository: it is downloaded on request and keeps its own licence (Apache 2.0 with Agora's conditions).
