"""Backend-neutral translator interface, the model format check and the holder that keeps a model loaded."""
import os
import threading
import time
from dataclasses import dataclass, field

GGUF_MAGIC = b'GGUF'
SPM_FILES = ('sentencepiece.bpe.model', 'source.spm', 'spm.model')


class TranslateError(Exception):
    """A translation that cannot be done, e.g. a language pair the model does not have."""


@dataclass
class TranslatorCaps:
    gpu: bool = False              # runs on a GPU in this build and on this computer
    prompt: bool = False           # takes extra instructions
    terms: bool = False            # takes the terms list
    context: bool = False          # takes earlier lines as context
    pairs: list = field(default_factory=list)   # [(src, tgt)] it can translate; empty = any


@dataclass
class TranslateRequest:
    text: str
    src: str                       # language code of the text
    tgt: str                       # language code to translate into
    history: list = field(default_factory=list)   # [(source line, translation)] before this one, oldest first
    terms: list = field(default_factory=list)
    prompt: str = ''               # extra instructions (chat models)


class Translator:
    """Base class of the translation engines; translate() is called from the translation thread only."""
    name = ''
    caps = TranslatorCaps()

    def load(self, path, tcfg):
        raise NotImplementedError

    def unload(self):
        raise NotImplementedError

    def is_loaded(self):
        raise NotImplementedError

    def translate(self, req, tcfg):
        """
        Translate one caption line.

        Args:
            req: TranslateRequest
            tcfg: TranslateCfg with the decoding options

        Returns:
            the translation (one line)

        Raises:
            TranslateError: this model cannot translate req.src into req.tgt
        """
        raise NotImplementedError

    def abort(self):
        """Ask a running translate() to stop early (called from another thread)."""

    def describe(self):
        """Return a short text for the status line, e.g. the model and the device."""
        return self.name


def detect_mt_format(path):
    """
    Detect what a translation model file or folder is.

    Returns:
        'ct2mt' (CTranslate2 folder with SentencePiece files: NLLB, Opus-MT), 'gguf' (llama.cpp) or None
    """
    if os.path.isdir(path):
        names = set(os.listdir(path))
        if 'model.bin' in names and 'config.json' in names and any(n in names for n in SPM_FILES):
            return 'ct2mt'
        return None
    if not os.path.isfile(path):
        return None
    try:
        with open(path, 'rb') as f:
            magic = f.read(4)
    except OSError:
        return None
    if magic != GGUF_MAGIC or 'mmproj' in os.path.basename(path).lower():   # mmproj: a vision/audio adapter only
        return None
    return 'gguf'


def create_translator(fmt):
    """Return an unloaded translator for a model format from detect_mt_format()."""
    if fmt == 'ct2mt':
        from livecaptions.translate.ct2 import CT2Translator
        return CT2Translator()
    if fmt == 'gguf':
        from livecaptions.translate.llama import LlamaTranslator
        return LlamaTranslator()
    raise TranslateError('not a translation model this app can read')


class TranslatorHolder:
    """Keeps the loaded translation model between sessions; reloads when the model or its device settings change."""

    def __init__(self):
        self.translator = None
        self.key = None
        self.last_used = time.monotonic()
        self.lock = threading.Lock()

    def get(self, path, tcfg):
        """Return a translator with this model loaded (loads or reloads as needed)."""
        key = (path, tcfg.device, tcfg.gpu_device, tcfg.threads, tcfg.ctx_tokens)
        with self.lock:
            if self.translator is None or self.key != key or not self.translator.is_loaded():
                self.unload_locked()
                fmt = detect_mt_format(path)
                if fmt is None:
                    raise TranslateError('not a translation model this app can read: ' + path)
                tr = create_translator(fmt)
                tr.load(path, tcfg)
                self.translator, self.key = tr, key
            self.last_used = time.monotonic()
            return self.translator

    def unload_locked(self):
        if self.translator is not None:
            self.translator.unload()
        self.translator, self.key = None, None

    def unload(self):
        with self.lock:
            self.unload_locked()

    def is_loaded(self):
        return self.translator is not None and self.translator.is_loaded()

    def abort(self):
        tr = self.translator
        if tr is not None:
            tr.abort()
