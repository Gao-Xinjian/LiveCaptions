# Translation

LiveCaptions can translate the captions while they run. Each finished line is translated on its own thread after
recognition, so the captions never wait for it. Everything runs locally.

## Turning it on

1. On the **Model** page, choose a *Translation model*: **Download…** lists the models below, and **Browse…** takes a
   GGUF file or a CTranslate2 folder you have.
2. On the **Translation** page, turn on *Translate the captions* and choose the language under *Translate into*.

The source language is the recognised one (English with Whisper's translate option). Lines already in the target
language stay as they are.

## Models

| Model | Engine | Languages | Instructions, terms, context | Download | Licence |
|---|---|---|---|---|---|
| TranslateGemma 4B / 12B (community GGUF) | llama.cpp | 55 | no: its fixed prompt | 2.5 / 7.3 GB | Gemma terms |
| Qwen3 1.7B / 4B / 8B (official GGUF) | llama.cpp | many | yes | 1.8 / 2.5 / 5.0 GB | Apache 2.0 |
| NLLB-200 distilled 600M / 1.3B | CTranslate2 | 200, any direction | no | 0.65 / 1.4 GB | CC-BY-NC 4.0 (non-commercial) |
| Opus-MT en↔zh, en↔de | CTranslate2 | one pair per model | no | 0.15 GB | Apache 2.0 / CC-BY 4.0 |

A GGUF file runs in llama.cpp, which is built into `lc_native` and uses the same GPU as whisper.cpp (Vulkan, Metal or
CUDA). A CTranslate2 folder runs in CTranslate2, on the CPU or an NVIDIA GPU (CUDA); it needs the `translation`
extra (see [Installation](install.md)). The Hugging Face revisions of the downloads are pinned, as some are community
conversions.

## Options

- **Unfinished text** (off by default): a grey preview translation of the line being spoken, at most every 2 s.
- **Chat models** (Qwen3 and others) take extra instructions, the terms of the **Terms** page and the two lines before
  as context. Qwen3's thinking is switched off.
- **GPU sharing**: while Whisper runs, a llama.cpp translation waits between tokens, so it never delays the captions
  (advanced option).
- **Layouts**: original and translation line by line, original only, translation only, two columns (original left) or
  two panes (original above). Set on the **Captions** page, and on the **Sharing** page for the web page, where each
  viewer can switch.

## Saving

The translation is saved as `transcript.<language>.<format>` next to the original transcripts, with the times of the
original lines. The JSON lines also keep the original text.

## Speed

Measured after loading, on a laptop with an Intel Arc B390 (Vulkan): Qwen3 1.7B Q8_0 takes about 0.3–0.4 s per line
(1.3 s on the CPU) and TranslateGemma 4B Q4_K_M about 0.7 s; on the CPU, NLLB-200 600M takes about 0.15 s and Opus-MT
about 0.05 s. A llama.cpp model loads in 2–16 s at Start, including a first run that compiles the GPU kernels.

## Limits

Lines are translated, not sentences: a long sentence that the captions break into two lines is translated as two
halves, and chat models may then finish the first half themselves and repeat it in the second.
