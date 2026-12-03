"""
Chat models in GGUF files through llama.cpp (in lc_native): TranslateGemma with its fixed prompt, Qwen3 and other
chat models with instructions, the terms and earlier lines as context.
"""
import os
import re

from livecaptions import native
from livecaptions.engines.base import get_threads
from livecaptions.translate.base import TranslateError, TranslateRequest, Translator, TranslatorCaps
from livecaptions.translate.languages import get_base, get_name

THINK = re.compile(r'<think>.*?</think>', re.DOTALL)
TEMPLATE_LANGS = re.compile(r'"([A-Za-z]{2,3}(?:-[A-Za-z0-9]+)*)"\s*:\s*"([^"]+)"')   # TranslateGemma's language table
LABEL = re.compile(r'^(translation|译文|翻译)\s*[:：]\s*', re.IGNORECASE)
QUOTES = ('""', '“”', '「」', "''")
FLAG_STOP_NEWLINE, FLAG_YIELD = 1, 2


def get_family(arch, name, template):
    """Return the prompt family of a GGUF model: 'translategemma', 'qwen3', 'gemma' or 'chat'."""
    text = f'{name} {template}'.lower()
    if arch.startswith('gemma') and ('translategemma' in text or 'source_lang_code' in text):
        return 'translategemma'
    if arch.startswith('qwen3'):
        return 'qwen3'
    if arch.startswith('gemma'):
        return 'gemma'
    return 'chat'


def get_tg_code(code):
    """Return the language code TranslateGemma's prompt uses: the script for Chinese (zh-Hans, zh-Hant), else the base."""
    if get_base(code) == 'zh':
        return 'zh-Hant' if code == 'zh-Hant' else 'zh-Hans'
    return get_base(code)


def read_template_languages(template):
    """Return TranslateGemma's {code: language name} from its chat template ({} if there is none)."""
    return dict(TEMPLATE_LANGS.findall(template))


def make_translategemma_prompt(req, names=None):
    """Return TranslateGemma's prompt, as its chat template writes it: a fixed instruction, no context or terms."""
    s, t = get_tg_code(req.src), get_tg_code(req.tgt)
    names = names or {}
    src, tgt = names.get(s, get_name(req.src)), names.get(t, get_name(req.tgt))
    instruction = (f'You are a professional {src} ({s}) to {tgt} ({t}) translator. Your goal is to accurately convey '
                   f'the meaning and nuances of the original {src} text while adhering to {tgt} grammar, vocabulary, '
                   f'and cultural sensitivities.\nProduce only the {tgt} translation, without any additional '
                   f'explanations or commentary. Please translate the following {src} text into {tgt}:\n\n\n')
    return f'<start_of_turn>user\n{instruction}{req.text.strip()}<end_of_turn>\n<start_of_turn>model\n'


def make_system_prompt(req):
    """Return the instructions for chat models: the task, the terms and any extra instructions."""
    src, tgt = get_name(req.src), get_name(req.tgt)
    out = (f'You translate live speech captions from {src} into {tgt}. Each message is one caption line, possibly '
           f'part of a longer sentence. Reply with the {tgt} translation of that line only, as one line, without '
           'notes, quotes or explanations. Keep names and numbers.')
    if req.terms:
        out += ' Use these terms as they are spelled here: ' + ', '.join(req.terms) + '.'
    if req.prompt.strip():
        out += ' ' + req.prompt.strip()
    return out


def make_messages(req):
    """Return the chat messages [(role, text)]: instructions, earlier lines as turns, then the line."""
    msgs = [('system', make_system_prompt(req))]
    for src_line, tr_line in req.history:
        msgs += [('user', src_line), ('assistant', tr_line)]
    msgs.append(('user', req.text.strip()))
    return msgs


def make_qwen3_prompt(req):
    """Return a ChatML prompt for Qwen3 with thinking switched off (the empty think block of its template)."""
    parts = [f'<|im_start|>{role}\n{text}<|im_end|>\n' for role, text in make_messages(req)]
    return ''.join(parts) + '<|im_start|>assistant\n<think>\n\n</think>\n\n'


def make_gemma_prompt(req):
    """Return a Gemma prompt: Gemma has no system role, so the instructions open the first user turn."""
    msgs = make_messages(req)
    system, turns = msgs[0][1], msgs[1:]
    out = ''
    for i, (role, text) in enumerate(turns):
        if role == 'user' and i == 0:
            text = system + '\n\n' + text
        out += f'<start_of_turn>{"model" if role == "assistant" else "user"}\n{text}<end_of_turn>\n'
    return out + '<start_of_turn>model\n'


def clean_output(text):
    """Return the translation from a model's reply: without thinking, labels, quotes and further lines."""
    text = THINK.sub('', text).replace('<think>', '').strip()
    text = text.split('\n')[0].strip()
    text = LABEL.sub('', text)
    if len(text) >= 2 and any(text[0] == q[0] and text[-1] == q[1] for q in QUOTES):
        text = text[1:-1].strip()
    return text


class LlamaTranslator(Translator):
    name = 'llama.cpp'

    def __init__(self):
        self.llm = None
        self.family = 'chat'
        self.tg_names = {}      # TranslateGemma: its language names
        self.desc = ''
        self.caps = TranslatorCaps()

    def load(self, path, tcfg):
        if not native.has_llm():
            raise TranslateError('this build of lc_native has no llama.cpp; rebuild it with scripts/build_native.py')
        use_gpu = tcfg.device == 'gpu' and bool(native.list_gpus())
        self.llm = native.LlmModel(path, use_gpu, tcfg.gpu_device, tcfg.ctx_tokens, get_threads(tcfg.threads))
        arch = self.llm.meta('general.architecture')
        name = self.llm.meta('general.name') or os.path.basename(path)
        template = self.llm.meta('tokenizer.chat_template')
        self.family = get_family(arch, name, template)
        self.tg_names = read_template_languages(template) if self.family == 'translategemma' else {}
        chat = self.family != 'translategemma'
        self.caps = TranslatorCaps(gpu=use_gpu, prompt=chat, terms=chat, context=chat)
        self.desc = f'{name} · {"GPU" if use_gpu else "CPU"}'
        # A first run compiles the GPU kernels (seconds on Vulkan): do it now, not on the first caption line.
        self.llm.generate(self.make_prompt(TranslateRequest(text='Hello.', src='en', tgt='zh')), 4,
                          FLAG_YIELD if tcfg.yield_to_asr else 0)
        print(f'[translate] loaded {name} ({arch}, prompt family {self.family}, {"GPU" if use_gpu else "CPU"})', flush=True)

    def unload(self):
        if self.llm is not None:
            self.llm.free()
        self.llm = None

    def is_loaded(self):
        return self.llm is not None

    def describe(self):
        return self.desc

    def abort(self):
        if self.llm is not None:
            self.llm.abort(1)

    def make_prompt(self, req):
        """Return the prompt text for this model's family."""
        if self.family == 'translategemma':
            return make_translategemma_prompt(req, self.tg_names)
        if self.family == 'qwen3':
            return make_qwen3_prompt(req)
        if self.family == 'gemma':
            return make_gemma_prompt(req)
        return self.llm.apply_template(make_messages(req))

    def translate(self, req, tcfg):
        text = req.text.strip()
        if not text:
            return ''
        req.history = req.history[-tcfg.context_lines:] if self.caps.context and tcfg.context_lines > 0 else []
        prompt = self.make_prompt(req)
        while req.history and self.llm.count_tokens(prompt) > tcfg.ctx_tokens - 256:   # keep room for the reply
            req.history = req.history[1:]
            prompt = self.make_prompt(req)
        flags = FLAG_STOP_NEWLINE | (FLAG_YIELD if tcfg.yield_to_asr else 0)
        self.llm.abort(0)
        out = self.llm.generate(prompt, max(32, 3 * len(text) + 32), flags)
        return clean_output(out)
