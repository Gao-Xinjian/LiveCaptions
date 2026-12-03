"""CTranslate2 translation models with SentencePiece tokenizers: NLLB-200 (any direction) and Opus-MT (one pair)."""
import json
import os
import re
import time

from livecaptions.engines.base import get_threads
from livecaptions.translate.base import TranslateError, Translator, TranslatorCaps
from livecaptions.translate.languages import NLLB_CODES, get_base

TARGET_TOKEN = re.compile(r'^>>(\w+)<<$')   # Opus-MT models with several targets start the source with >>id<<
OPUS_TARGETS = {'zh': ('cmn_Hans', 'zho_Hans', 'zho', 'cmn'), 'zh-Hant': ('cmn_Hant', 'zho_Hant', 'yue_Hant')}
OPUS_NAME = re.compile(r'opus-mt-([a-z]{2,3}(?:_[a-zA-Z]+)?)-([a-z]{2,3}(?:_[a-zA-Z]+)?)', re.IGNORECASE)


def get_cuda_count():
    """Return the CUDA devices CTranslate2 can use (0 without CUDA or without CTranslate2)."""
    try:
        import ctranslate2
        return ctranslate2.get_cuda_device_count()
    except Exception:
        return 0


def read_vocabulary(path):
    """Return the target vocabulary of a CTranslate2 model folder as a list of tokens ([] if not found)."""
    for name in ('shared_vocabulary.json', 'target_vocabulary.json'):
        p = os.path.join(path, name)
        if os.path.isfile(p):
            with open(p, encoding='utf-8') as f:
                return json.load(f)
    for name in ('shared_vocabulary.txt', 'target_vocabulary.txt'):
        p = os.path.join(path, name)
        if os.path.isfile(p):
            with open(p, encoding='utf-8') as f:
                return [line.rstrip('\n') for line in f]
    return []


def get_opus_pair(path):
    """Return (src, tgt) of an Opus-MT folder from its name, e.g. 'opus-mt-en-zh' -> ('en', 'zh'); None if unknown."""
    m = OPUS_NAME.search(os.path.basename(os.path.normpath(path)))
    return (m.group(1).lower(), m.group(2).lower()) if m else None


class CT2Translator(Translator):
    name = 'ctranslate2'

    def __init__(self):
        self.model = None
        self.kind = ''          # 'nllb' or 'opus'
        self.sp_src = self.sp_tgt = None
        self.pair = None        # Opus-MT: (src, tgt)
        self.target_tokens = []  # Opus-MT: the >>id<< tokens of a model with several targets
        self.device = 'cpu'
        self.desc = ''
        self.caps = TranslatorCaps()

    def load(self, path, tcfg):
        import ctranslate2
        import sentencepiece as spm
        if os.path.isfile(os.path.join(path, 'sentencepiece.bpe.model')):
            self.kind = 'nllb'
            self.sp_src = self.sp_tgt = spm.SentencePieceProcessor(model_file=os.path.join(path, 'sentencepiece.bpe.model'))
        elif os.path.isfile(os.path.join(path, 'source.spm')):
            self.kind = 'opus'
            self.sp_src = spm.SentencePieceProcessor(model_file=os.path.join(path, 'source.spm'))
            tgt = os.path.join(path, 'target.spm')
            self.sp_tgt = spm.SentencePieceProcessor(model_file=tgt) if os.path.isfile(tgt) else self.sp_src
            self.pair = get_opus_pair(path)
            self.target_tokens = [t for t in read_vocabulary(path) if TARGET_TOKEN.match(t)]
        else:
            raise TranslateError('no SentencePiece model in ' + path)
        n_cuda = get_cuda_count()
        self.device = 'cuda' if tcfg.device == 'gpu' and n_cuda > 0 else 'cpu'
        index = min(max(0, tcfg.gpu_device), max(0, n_cuda - 1)) if self.device == 'cuda' else 0
        compute = 'int8_float16' if self.device == 'cuda' else 'int8'
        t0 = time.monotonic()
        self.model = ctranslate2.Translator(path, device=self.device, device_index=index, compute_type=compute,
                                            intra_threads=get_threads(tcfg.threads), inter_threads=1)
        pairs = [self.pair] if self.kind == 'opus' and self.pair else []
        self.caps = TranslatorCaps(gpu=self.device == 'cuda', pairs=pairs)
        name = os.path.basename(os.path.normpath(path))
        self.desc = f'{name} · {"CUDA" if self.device == "cuda" else "CPU"}'
        print(f'[translate] loaded {name} ({self.kind}, {self.device}) in {time.monotonic() - t0:.1f} s', flush=True)

    def unload(self):
        self.model = None
        self.sp_src = self.sp_tgt = None

    def is_loaded(self):
        return self.model is not None

    def describe(self):
        return self.desc

    def _get_opus_target(self, tgt):
        """Return the >>id<< token for tgt on a model with several targets, '' on a single-target model."""
        if not self.target_tokens:
            return ''
        names = OPUS_TARGETS.get(tgt, (get_base(tgt),))
        for want in names:
            for t in self.target_tokens:
                if TARGET_TOKEN.match(t).group(1) == want:
                    return t
        raise TranslateError(f'this model cannot translate into {tgt}')

    def translate(self, req, tcfg):
        text = req.text.strip()
        if not text:
            return ''
        opts = dict(beam_size=max(1, tcfg.beam_size), max_decoding_length=max(32, 4 * len(text) + 16))
        if self.kind == 'nllb':
            src, tgt = NLLB_CODES.get(req.src), NLLB_CODES.get(req.tgt)
            if src is None or tgt is None:
                raise TranslateError(f'NLLB has no code for {req.src if src is None else req.tgt}')
            tokens = [src] + self.sp_src.encode(text, out_type=str) + ['</s>']
            res = self.model.translate_batch([tokens], target_prefix=[[tgt]], **opts)
            out = res[0].hypotheses[0][1:]   # without the target language token
        else:
            if self.pair and (get_base(req.src) != get_base(self.pair[0]) or get_base(req.tgt) != get_base(self.pair[1])):
                raise TranslateError(f'this Opus-MT model translates {self.pair[0]} into {self.pair[1]} only')
            prefix = self._get_opus_target(req.tgt)
            tokens = ([prefix] if prefix else []) + self.sp_src.encode(text, out_type=str) + ['</s>']
            res = self.model.translate_batch([tokens], **opts)
            out = res[0].hypotheses[0]
        return self.sp_tgt.decode(out).strip()
