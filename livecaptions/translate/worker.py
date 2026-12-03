"""
The translation thread: finished lines are translated in order; the unfinished line, when asked for, at most once
per interval and only while no finished line waits. Results go out through emit(kind, payload):
    'translation'  {'id': line id, 'text': ..., 'final': True | False, 'same': bool, 'src': ..., 'tgt': ...}
                   final=False is a preview of the unfinished line that will get this id; same=True: the line is
                   already in the target language and stands as it is
    'tr_status'    {'state': 'loading' | 'ready' | 'error' | 'skipped', 'text': ...}
    'tr_done'      None: the thread has ended (after finish() or stop())
"""
import collections
import threading
import time
import traceback

from livecaptions.translate.base import TranslateError, TranslateRequest
from livecaptions.translate.languages import is_same

MAX_WAITING = 200   # finished lines waiting; beyond this the oldest are dropped (the model cannot keep up)


class TranslationWorker:
    def __init__(self, cfg, holder, emit):
        """
        Args:
            cfg: Config, shared with the UI; the translate options are read on every line
            holder: TranslatorHolder
            emit: callback(kind, payload), called on the translation thread
        """
        self.cfg = cfg
        self.holder = holder
        self.emit = emit
        self.terms = []
        self.history = collections.deque(maxlen=20)   # (source line, translation) of the last finished lines
        self._finals = collections.deque()
        self._partial = None          # (line id, text, src) of the unfinished line, newest only
        self._partial_done = ('', '')  # (text, tgt) of the last preview, so an unchanged line is not translated again
        self._t_partial = 0.0
        self._cond = threading.Condition()
        self._stop = False
        self._finish = False          # end once the waiting lines are translated
        self._skipped = set()         # (src, tgt) pairs already reported as not possible
        self.busy_s = 0.0             # time spent translating
        self.n_done = 0
        self.thread = threading.Thread(target=self._run, name='translate', daemon=True)

    def start(self):
        self.thread.start()

    def finish(self):
        """Translate the lines that wait, then end the thread; returns at once ('tr_done' follows)."""
        with self._cond:
            self._partial = None
            self._finish = True
            self._cond.notify_all()

    def stop(self):
        """End the thread soon, dropping the lines that wait (translation switched off, the app quits)."""
        with self._cond:
            self._stop = True
            self._finals.clear()
            self._partial = None
            self._cond.notify_all()
        self.holder.abort()

    def join(self, timeout=None):
        self.thread.join(timeout)

    def is_alive(self):
        return self.thread.is_alive()

    def set_terms(self, words):
        self.terms = list(words)

    def add_line(self, line_id, text, src):
        """Queue a finished line."""
        with self._cond:
            self._finals.append((line_id, text, src))
            while len(self._finals) > MAX_WAITING:
                self._finals.popleft()
            if self._partial is not None and self._partial[0] <= line_id:
                self._partial = None   # that line is finished now
            self._cond.notify_all()

    def set_partial(self, line_id, text, src):
        """Offer the unfinished line (its final part and the grey tail); only the newest is kept."""
        with self._cond:
            self._partial = (line_id, text, src) if text.strip() else None
            self._cond.notify_all()

    def _next_job(self):
        """Wait (lock held) for the next job: (line id, text, src, final) or None to stop."""
        while not self._stop:
            if self._finals:
                return self._finals.popleft() + (True,)
            if self._finish:
                return None
            tc = self.cfg.translate
            if tc.partial and self._partial is not None:
                due = self._t_partial + max(0.2, tc.partial_interval_s) - time.monotonic()
                if due <= 0:
                    job = self._partial + (False,)
                    self._partial = None
                    return job
                self._cond.wait(due)
                continue
            self._cond.wait(1.0)
        return None

    def _run(self):
        try:   # load the model while the first words are still being recognised
            self._load()
        except Exception as e:
            traceback.print_exc()
            self.emit('tr_status', {'state': 'error', 'text': f'{type(e).__name__}: {e}'})
        while True:
            with self._cond:
                job = self._next_job()
            if job is None:
                self.emit('tr_done', None)
                return
            line_id, text, src, final = job
            if not final:
                self._t_partial = time.monotonic()
            try:
                self._translate(line_id, text, src, final)
            except Exception as e:   # one failed line must not stop the translation
                traceback.print_exc()
                self.emit('tr_status', {'state': 'error', 'text': f'{type(e).__name__}: {e}'})

    def _load(self):
        """Return the loaded translator, loading the model (and saying so) when needed."""
        tc = self.cfg.translate
        loading = not self.holder.is_loaded()
        if loading:
            self.emit('tr_status', {'state': 'loading', 'text': ''})
        translator = self.holder.get(self.cfg.model.mt_path, tc)
        if loading:
            self.emit('tr_status', {'state': 'ready', 'text': translator.describe()})
        return translator

    def _translate(self, line_id, text, src, final):
        tc = self.cfg.translate
        tgt = tc.target
        if not src or is_same(src, tgt):
            if final:   # nothing to translate: the line stands as it is
                self.emit('translation', {'id': line_id, 'text': text.strip(), 'final': True, 'same': True,
                                          'src': src, 'tgt': tgt})
            return
        if not final and self._partial_done == (text, tgt):
            return
        translator = self._load()
        req = TranslateRequest(text=text, src=src, tgt=tgt, history=list(self.history),
                               terms=self.terms if tc.use_terms else [], prompt=tc.prompt)
        t0 = time.monotonic()
        try:
            out = translator.translate(req, tc)
        except TranslateError as e:
            if (src, tgt) not in self._skipped:
                self._skipped.add((src, tgt))
                self.emit('tr_status', {'state': 'skipped', 'text': str(e)})
            return
        self.busy_s += time.monotonic() - t0
        self.n_done += 1
        if final:
            self.history.append((text.strip(), out))
        else:
            self._partial_done = (text, tgt)
        self.emit('translation', {'id': line_id, 'text': out, 'final': final, 'same': False, 'src': src, 'tgt': tgt})
