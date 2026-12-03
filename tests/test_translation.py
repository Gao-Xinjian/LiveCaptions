"""Translation without models: prompts, output cleanup, the worker with a fake translator, the caption layouts, sharing."""
import json
import os
import time

import pytest

from livecaptions.config.schema import Config
from livecaptions.forward.bus import CaptionBus
from livecaptions.forward.server import ShareServer
from livecaptions.output.session import TranslatedLine, TranslationWriter
from livecaptions.streaming.base import Line
from livecaptions.translate.base import TranslateRequest, Translator, detect_mt_format
from livecaptions.translate.languages import is_same
from livecaptions.translate.llama import (clean_output, get_family, make_qwen3_prompt, make_translategemma_prompt,
                                         read_template_languages)
from livecaptions.translate.worker import TranslationWorker


class FakeTranslator(Translator):
    name = 'fake'

    def __init__(self):
        self.loaded = False
        self.requests = []

    def load(self, path, tcfg):
        self.loaded = True

    def unload(self):
        self.loaded = False

    def is_loaded(self):
        return self.loaded

    def translate(self, req, tcfg):
        self.requests.append(req)
        return req.text.strip().upper()


class FakeHolder:
    def __init__(self):
        self.translator = FakeTranslator()

    def get(self, path, tcfg):
        self.translator.load(path, tcfg)
        return self.translator

    def is_loaded(self):
        return self.translator.is_loaded()

    def abort(self):
        pass


def run_worker(cfg, jobs):
    """Run the worker on [(kind, args)] jobs and return its events once it has finished."""
    events = []
    holder = FakeHolder()
    w = TranslationWorker(cfg, holder, lambda kind, payload: events.append((kind, payload)))
    w.start()
    for kind, args in jobs:
        if kind == 'line':
            w.add_line(*args)
        elif kind == 'partial':
            w.set_partial(*args)
        else:
            time.sleep(args)
    w.finish()
    w.join(5)
    assert not w.is_alive()
    return events, holder.translator


def test_languages():
    assert is_same('en', 'en') and is_same('zh', 'zh')
    assert not is_same('zh', 'zh-Hant')   # Simplified into Traditional is a conversion worth doing
    assert not is_same('en', 'zh')


def test_detect_mt_format(tmp_path):
    gguf = tmp_path / 'model.gguf'
    gguf.write_bytes(b'GGUF' + b'\0' * 16)
    (tmp_path / 'mmproj-x.gguf').write_bytes(b'GGUF' + b'\0' * 16)
    ct2 = tmp_path / 'opus-mt-en-zh'
    ct2.mkdir()
    for name in ('model.bin', 'config.json', 'source.spm'):
        (ct2 / name).write_bytes(b'x')
    assert detect_mt_format(str(gguf)) == 'gguf'
    assert detect_mt_format(str(tmp_path / 'mmproj-x.gguf')) is None
    assert detect_mt_format(str(ct2)) == 'ct2mt'
    assert detect_mt_format(str(tmp_path)) is None


def test_prompts():
    req = TranslateRequest(text=' hello ', src='en', tgt='zh', history=[('one', '一')], terms=['synapse'],
                           prompt='Be brief.')
    qwen = make_qwen3_prompt(req)
    assert qwen.endswith('<|im_start|>assistant\n<think>\n\n</think>\n\n')   # thinking off
    assert 'synapse' in qwen and 'Be brief.' in qwen and '<|im_start|>user\none<|im_end|>' in qwen
    names = read_template_languages('{%- set languages = {\n    "en": "English",\n    "zh-Hans": "Chinese",\n} -%}')
    tg = make_translategemma_prompt(req, names)
    assert tg.startswith('<start_of_turn>user\nYou are a professional English (en) to Chinese (zh-Hans) translator.')
    assert tg.endswith('into Chinese:\n\n\nhello<end_of_turn>\n<start_of_turn>model\n') and 'synapse' not in tg
    assert get_family('gemma3', 'Translategemma 4b It', '') == 'translategemma'
    assert get_family('qwen3', 'Qwen3-1.7B', '') == 'qwen3'


def test_clean_output():
    assert clean_output('<think>\nhm\n</think>\n\n你好。') == '你好。'
    assert clean_output('Translation: "Hallo"\nNote: ...') == 'Hallo'
    assert clean_output('“你好”') == '你好'


def test_worker_order_preview_and_same_language():
    cfg = Config()
    cfg.model.mt_path = 'fake.gguf'
    cfg.translate.partial = True
    cfg.translate.partial_interval_s = 0.5
    events, translator = run_worker(cfg, [('line', (1, 'first.', 'en')), ('line', (2, 'second', 'en')),
                                          ('partial', (3, 'third so far', 'en')), ('wait', 0.3),
                                          ('line', (3, '你好', 'zh'))])
    out = [p for kind, p in events if kind == 'translation']
    assert [(p['id'], p['final']) for p in out] == [(1, True), (2, True), (3, False), (3, True)]
    assert out[0]['text'] == 'FIRST.' and out[2]['text'] == 'THIRD SO FAR'
    assert out[3]['same'] and out[3]['text'] == '你好'   # already Chinese: not sent to the model
    assert translator.requests[1].history == [('first.', 'FIRST.')]   # earlier lines as context
    assert events[-1][0] == 'tr_done'


def test_translation_writer(tmp_path):
    cfg = Config()
    cfg.save.formats = ['srt', 'jsonl']
    w = TranslationWriter(str(tmp_path), cfg.save, 'zh')
    w.write_line(TranslatedLine('你好。', 1.0, 2.5, 'Hello.'))
    w.close()
    rec = json.loads((tmp_path / 'transcript.zh.jsonl').read_text(encoding='utf-8'))
    assert rec == {'t0': 1.0, 't1': 2.5, 'text': '你好。', 'source': 'Hello.'}
    assert '00:00:01,000 --> 00:00:02,500\n你好。' in (tmp_path / 'transcript.zh.srt').read_text(encoding='utf-8')


def test_share_server_keeps_translations():
    cfg = Config()
    cfg.share.port = 18793
    cfg.share.layout = 'columns'
    srv = ShareServer(cfg.share)
    bus = CaptionBus()
    bus.add(srv)
    try:
        bus.send_layout(True, 'columns')
        bus.send_session('started', name='s', engine='e')
        bus.send_final('Hello.\n', 1.0)
        bus.send_lines([Line('Hello.', 0.0, 1.0)], [7])
        bus.send_translation(7, '你好。', True, 'zh')
        data = srv.get_transcript()
        assert data['layout'] == 'columns'
        assert data['lines'][0]['id'] == 7 and data['lines'][0]['translation'] == '你好。'
    finally:
        bus.close()


@pytest.fixture(scope='module')
def qapp():
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    from PySide6.QtWidgets import QApplication
    return QApplication.instance() or QApplication([])


def test_caption_layouts(qapp):
    from livecaptions.ui.caption_window import CaptionPane
    cfg = Config()
    cfg.translate.enabled = True
    pane = CaptionPane(cfg)
    pane.add_committed('one.\n')
    pane.end_lines([1])
    pane.add_committed('two ')
    pane.set_tentative('grey')
    pane.set_translation(2, 'TWO?', False)   # preview of the open line
    pane.add_committed('grey\n')
    pane.end_lines([2])
    pane.set_translation(1, 'ONE.', True)
    pane.set_translation(2, 'TWO GREY', True)
    pane.add_committed('three')
    pane.set_tentative(' more')
    expected = {'both': 'one.\nONE.\ntwo grey\nTWO GREY\nthree more',
                'original': 'one.\ntwo grey\nthree more',
                'translation': 'ONE.\nTWO GREY\n',
                'columns': 'one.\ntwo grey\nthree more\n\nONE.\nTWO GREY\n'}
    for layout, text in expected.items():
        cfg.caption.layout = layout
        pane.apply_layout()
        assert pane.get_all_text() == text, layout
    cfg.translate.enabled = False   # without translation only the original
    pane.apply_layout()
    assert pane.get_layout() == 'original' and not pane.trans.isVisibleTo(pane)
