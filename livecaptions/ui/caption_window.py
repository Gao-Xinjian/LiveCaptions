"""
Caption display: final text is appended, only the grey unfinished tail is redrawn. With translation, a pane holds
the original view (translations as extra lines under their lines, shown or hidden) and a translation view, laid out
as one of LAYOUTS (config/schema.py).
"""
import collections

from PySide6.QtCore import QPoint, Qt, Signal
from PySide6.QtGui import (QColor, QFont, QFontMetricsF, QGuiApplication, QPainter, QTextBlockFormat, QTextCharFormat,
                           QTextCursor)
from PySide6.QtWidgets import QBoxLayout, QFrame, QMenu, QPlainTextEdit, QSizeGrip, QVBoxLayout, QWidget

from livecaptions.ui.fonts import add_cjk_fallback
from livecaptions.ui.i18n import tr

TRANS_FINAL = -10      # userState of a finished line's translation block: TRANS_FINAL - line id
TRANS_PREVIEW = -2     # userState of the unfinished line's grey translation block
MAX_KNOWN_LINES = 5000  # line ids remembered for translations that arrive later


def get_scheme_colors(cc):
    """Return (text, background, unfinished text) colours of a CaptionCfg."""
    if cc.scheme == 'dark':
        return QColor('#FFFFFF'), QColor('#000000'), QColor('#9A9A9A')
    if cc.scheme == 'light':
        return QColor('#000000'), QColor('#FFFFFF'), QColor('#707070')
    return QColor(cc.fg), QColor(cc.bg), QColor(cc.tentative_fg)


def get_trans_color(cc):
    """Return the colour of translation lines under the original lines."""
    if cc.scheme == 'dark':
        return QColor('#FFE08A')
    if cc.scheme == 'light':
        return QColor('#1E4FA0')
    return QColor(cc.trans_fg)


def get_utf16_len(text):
    """Return the length of text in UTF-16 code units, which QTextDocument positions count."""
    return len(text.encode('utf-16-le')) // 2


def get_block_end(block):
    """Return the document position after a block's last character (before its line break)."""
    return block.position() + block.length() - 1


def make_marker(block):
    """Return a cursor that stays at the start of a block: text inserted there does not push it into the next one."""
    cur = QTextCursor(block)
    cur.setKeepPositionOnInsert(True)
    return cur


class CaptionView(QPlainTextEdit):
    """Read-only, selectable text with a transparent background; committed text is append-only.

    The view follows new text until the user scrolls up. It then stays on the lines they scrolled to, while the grey
    tail changes length and the oldest lines are trimmed, until they scroll back to the bottom.

    The open line is the last line block; its grey tail is at its end. A translation goes into a block of its own
    under its line (end_lines() tells which blocks the finished lines are), visible while show_trans is on.
    """

    def __init__(self, cfg):
        super().__init__()
        self.cfg = cfg
        self.setReadOnly(True)
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)  # the wheel still scrolls back
        self.viewport().setAutoFillBackground(False)
        self.setStyleSheet('QPlainTextEdit { background: transparent; }')
        self._tent_len = 0  # UTF-16 length of the unfinished tail at the end of the open line
        self._tent_text = ''
        self.fmt_final = QTextCharFormat()
        self.fmt_tent = QTextCharFormat()
        self.fmt_trans = QTextCharFormat()
        self.fmt_trans_tent = QTextCharFormat()
        self.block_fmt = QTextBlockFormat()
        self.show_trans = False
        self.follow = True       # keep the newest line in view
        self.anchor = None       # QTextCursor in the block the user scrolled to; it moves with edits above it
        self.anchor_line = 0     # the line within that block at the top of the view
        self.holding = False     # a mouse selection is being made: don't scroll new text under it
        self._reset_lines()
        self.verticalScrollBar().actionTriggered.connect(self._on_scroll_action)
        self.apply_style()

    def _reset_lines(self):
        self.line_cur = make_marker(self.document().firstBlock())   # at the start of the open line's block
        self.preview_cur = None                         # the open line's grey translation block, if any
        self.ended = collections.deque()                # (line cursor, preview cursor) of lines waiting for an id
        self.line_blocks = {}                           # line id -> cursor in its block
        self.trans_blocks = {}                          # line id -> cursor in its translation block

    def apply_style(self):
        cc = self.cfg.caption
        fg, _, tent = get_scheme_colors(cc)
        trans = get_trans_color(cc)
        for c in (fg, tent, trans):
            c.setAlphaF(cc.text_opacity)
        font = add_cjk_fallback(QFont(cc.font_family) if cc.font_family else QFont(self.font().family()))
        font.setPointSize(cc.font_size)
        font.setBold(cc.bold)
        self.setFont(font)
        self.fmt_final = QTextCharFormat()
        self.fmt_final.setForeground(fg)
        self.fmt_final.setFont(font)
        self.fmt_tent = QTextCharFormat(self.fmt_final)
        self.fmt_tent.setForeground(tent)
        self.fmt_tent.setFontItalic(cc.tentative_italic)
        small = QFont(font)
        small.setPointSizeF(max(6.0, cc.font_size * cc.trans_size / 100))
        self.fmt_trans = QTextCharFormat(self.fmt_final)
        self.fmt_trans.setFont(small)
        self.fmt_trans.setForeground(trans)
        self.fmt_trans_tent = QTextCharFormat(self.fmt_trans)
        self.fmt_trans_tent.setForeground(tent)
        self.fmt_trans_tent.setFontItalic(cc.tentative_italic)
        self.block_fmt = QTextBlockFormat()
        self.block_fmt.setLineHeight(cc.line_spacing * 100, QTextBlockFormat.LineHeightTypes.ProportionalHeight.value)
        self.block_fmt.setAlignment(Qt.AlignmentFlag.AlignHCenter if cc.align == 'center' else Qt.AlignmentFlag.AlignLeft)
        self.document().setMaximumBlockCount(2 * max(10, cc.scrollback))   # a translation block per line
        self._restyle()
        self._place_view()

    def _restyle(self):
        """Give the text already shown the current formats: lines, translations and the grey tail."""
        cur = QTextCursor(self.document())
        cur.select(QTextCursor.SelectionType.Document)
        cur.mergeBlockFormat(self.block_fmt)
        line_block = self.line_cur.block()
        block = self.document().firstBlock()
        while block.isValid():
            state = block.userState()
            if state <= TRANS_FINAL or state == TRANS_PREVIEW:
                fmt = self.fmt_trans if state <= TRANS_FINAL else self.fmt_trans_tent
                end = get_block_end(block)
            else:
                fmt = self.fmt_final
                end = get_block_end(block) - (self._tent_len if block == line_block else 0)
            cur.setPosition(block.position())
            cur.setPosition(max(block.position(), end), QTextCursor.MoveMode.KeepAnchor)
            cur.mergeCharFormat(QTextCharFormat(fmt))
            block = block.next()
        self._replace_tentative(self._tent_text)

    def get_line_height(self):
        """Return the height of one caption line in pixels."""
        return QFontMetricsF(self.font()).lineSpacing() * self.cfg.caption.line_spacing

    def _set_anchor(self, line):
        """Remember the line at the top of the view by its block, so edits elsewhere don't move it."""
        block = self.document().findBlockByLineNumber(line)
        self.anchor = QTextCursor(block)
        self.anchor.setKeepPositionOnInsert(True)
        self.anchor_line = line - block.firstLineNumber()

    def _on_scroll_action(self, _action):
        """Stop following new text when the user scrolls up (wheel, keys, selection), follow again at the bottom."""
        sb = self.verticalScrollBar()
        pos = sb.sliderPosition()   # the value is only updated after this signal
        self.follow = pos >= sb.maximum()
        self._set_anchor(pos)

    def _place_view(self):
        """After a change: show the newest line while following, else keep the lines the user is reading."""
        sb = self.verticalScrollBar()
        if self.holding and not QGuiApplication.mouseButtons() & Qt.MouseButton.LeftButton:
            self.holding = False   # the release went elsewhere
        if self.follow and not self.holding:
            sb.setValue(sb.maximum())
        elif self.anchor is not None:
            block = self.anchor.block()
            sb.setValue(block.firstLineNumber() + min(self.anchor_line, max(0, block.lineCount() - 1)))

    def is_on_text(self, pos):
        """Return True if pos (viewport coordinates) is over a line's text rather than the blank space around it."""
        offset = self.contentOffset()
        block = self.firstVisibleBlock()
        while block.isValid():
            if not block.isVisible():
                block = block.next()
                continue
            geo = self.blockBoundingGeometry(block).translated(offset)
            if geo.top() > pos.y():
                break
            if pos.y() < geo.bottom():
                layout = block.layout()
                origin = geo.topLeft() + layout.position()
                for i in range(layout.lineCount()):
                    line = layout.lineAt(i)
                    bottom = layout.lineAt(i + 1).y() if i + 1 < layout.lineCount() else line.y() + line.height()
                    if origin.y() + line.y() <= pos.y() < origin.y() + bottom:
                        r = line.naturalTextRect().translated(origin)
                        return line.textLength() > 0 and r.left() - 4 <= pos.x() <= r.right() + 4
                return False
            block = block.next()
        return False

    def get_visible_text(self):
        """Return the text of the blocks shown (hidden translations left out)."""
        out, block = [], self.document().firstBlock()
        while block.isValid():
            if block.isVisible():
                out.append(block.text())
            block = block.next()
        return '\n'.join(out)

    # Original text.

    def _replace_tentative(self, text):
        end = get_block_end(self.line_cur.block())
        cur = QTextCursor(self.document())
        cur.setPosition(max(self.line_cur.block().position(), end - self._tent_len))
        cur.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
        cur.removeSelectedText()
        cur.insertText(text, self.fmt_tent)
        self._tent_len = get_utf16_len(text)
        self._tent_text = text

    def _new_line(self, register):
        """End the open line and open a new one at the end; register: the ended line will get an id."""
        if register:
            self.ended.append((make_marker(self.line_cur.block()), self.preview_cur))
        self.preview_cur = None
        cur = QTextCursor(self.document())
        cur.movePosition(QTextCursor.MoveOperation.End)   # after the open line's grey translation, if any
        cur.insertBlock(self.block_fmt, self.fmt_final)
        cur.block().setUserState(-1)
        self.line_cur = make_marker(cur.block())

    def add_committed(self, text, register=True):
        """Append final text; '\n' starts a new line."""
        self._replace_tentative('')
        parts = text.split('\n')
        for i, part in enumerate(parts):
            if i:
                self._new_line(register)
            if part:
                block = self.line_cur.block()
                if block.length() <= 1:  # a new line starts without the space between words
                    part = part.lstrip()
                cur = QTextCursor(self.document())
                cur.setPosition(get_block_end(block))
                cur.insertText(part, self.fmt_final)
        self._tent_len = 0
        self._place_view()

    def add_separator(self):
        """Start the next session on a new line (a line of its own, which gets no id)."""
        if self.document().characterCount() > 1:
            self.add_committed('\n', register=False)

    def set_tentative(self, text):
        if self.line_cur.block().length() - self._tent_len <= 1:
            text = text.lstrip()
        self._replace_tentative(text)
        self._place_view()

    def end_lines(self, ids):
        """Give the lines that ended (oldest first) their ids, so their translations find them."""
        for line_id in ids:
            if not self.ended:
                return
            line, preview = self.ended.popleft()
            if not line.block().isValid():
                continue
            line.block().setUserState(line_id)
            self.line_blocks[line_id] = line
            if preview is not None and preview.block().userState() == TRANS_PREVIEW:
                self.trans_blocks[line_id] = preview
        while len(self.line_blocks) > MAX_KNOWN_LINES:
            old = min(self.line_blocks)
            self.line_blocks.pop(old)
            self.trans_blocks.pop(old, None)

    # Translations.

    def set_translation(self, line_id, text, final):
        """Show the translation of a finished line (final) or a grey preview of the open line under it."""
        if final:
            line = self.line_blocks.get(line_id)
            if line is None or line.block().userState() != line_id:
                return   # trimmed, or a line from before Clear
            cur = self.trans_blocks.get(line_id)
            if cur is None or cur.block().userState() not in (TRANS_FINAL - line_id, TRANS_PREVIEW):
                cur = self._insert_trans_block(line.block())
                self.trans_blocks[line_id] = cur
            self._set_block_text(cur, text, self.fmt_trans, TRANS_FINAL - line_id)
        else:
            if self.preview_cur is None or self.preview_cur.block().userState() != TRANS_PREVIEW:
                self.preview_cur = self._insert_trans_block(self.line_cur.block())
            self._set_block_text(self.preview_cur, text, self.fmt_trans_tent, TRANS_PREVIEW)
        self._place_view()

    def _insert_trans_block(self, after):
        """Insert an empty translation block right under a line block and return a cursor in it."""
        cur = QTextCursor(self.document())
        cur.setPosition(get_block_end(after))
        cur.insertBlock(self.block_fmt, self.fmt_trans)
        cur.block().setVisible(self.show_trans)
        return make_marker(cur.block())

    def _set_block_text(self, cur, text, fmt, state):
        block = cur.block()
        edit = QTextCursor(self.document())
        edit.setPosition(block.position())
        edit.setPosition(get_block_end(block), QTextCursor.MoveMode.KeepAnchor)
        edit.insertText(text, fmt)
        block.setUserState(state)
        block.setVisible(self.show_trans)
        self.document().markContentsDirty(block.position(), block.length())

    def set_show_trans(self, on):
        """Show or hide the translation blocks."""
        if on == self.show_trans:
            return
        self.show_trans = on
        block = self.document().firstBlock()
        while block.isValid():
            state = block.userState()
            if state <= TRANS_FINAL or state == TRANS_PREVIEW:
                block.setVisible(on)
            block = block.next()
        self.document().markContentsDirty(0, self.document().characterCount())
        self.viewport().update()
        self._place_view()

    def clear_all(self):
        self.clear()
        self._tent_len = 0
        self._tent_text = ''
        self.follow = True
        self.anchor = None
        self._reset_lines()
        cur = QTextCursor(self.document())
        cur.setBlockFormat(self.block_fmt)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:   # hold the view still while text is being selected
            self.holding = True
            if self.follow:
                self._set_anchor(self.verticalScrollBar().value())
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event):
        super().mouseReleaseEvent(event)
        if event.button() == Qt.MouseButton.LeftButton:
            self.holding = False
            self._place_view()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._place_view()   # the lines wrap again


class CaptionPane(QWidget):
    """The original view and the translation view, side by side, one above the other, or one of them alone."""

    def __init__(self, cfg):
        super().__init__()
        self.cfg = cfg
        self.orig = CaptionView(cfg)
        self.trans = CaptionView(cfg)   # the translations as lines of their own
        self.trans_id = 0               # the newest line id the translation view has a final translation of
        self.lay = QBoxLayout(QBoxLayout.Direction.TopToBottom, self)
        self.lay.setContentsMargins(0, 0, 0, 0)
        self.lay.setSpacing(12)
        self.lay.addWidget(self.orig, 1)
        self.lay.addWidget(self.trans, 1)
        self.layout_name = ''
        self.apply_layout()

    def get_views(self):
        return self.orig, self.trans

    def get_layout(self):
        """Return the layout in use: the configured one while translation is on, else 'original'."""
        return self.cfg.caption.layout if self.cfg.translate.enabled else 'original'

    def apply_layout(self):
        name = self.get_layout()
        self.layout_name = name
        self.orig.set_show_trans(name == 'both')
        self.orig.setVisible(name != 'translation')
        self.trans.setVisible(name in ('translation', 'columns', 'rows'))
        horizontal = name == 'columns'
        self.lay.setDirection(QBoxLayout.Direction.LeftToRight if horizontal else QBoxLayout.Direction.TopToBottom)

    def get_rows(self):
        """Return how many view heights the layout stacks (2 for the panes above each other)."""
        return 2 if self.layout_name == 'rows' else 1

    def apply_style(self):
        for v in self.get_views():
            v.apply_style()

    def get_line_height(self):
        return self.orig.get_line_height()

    # Feeding.

    def add_committed(self, text):
        self.orig.add_committed(text)

    def set_tentative(self, text):
        self.orig.set_tentative(text)

    def add_separator(self):
        for v in self.get_views():
            v.add_separator()

    def end_lines(self, ids):
        self.orig.end_lines(ids)

    def set_translation(self, line_id, text, final, same=False):
        """Show a translation: under its line (unless it equals the line) and in the translation view."""
        if not same:
            self.orig.set_translation(line_id, text, final)
        if final:
            if text:
                self.trans.add_committed(text + '\n', register=False)   # its lines need no ids
            self.trans_id = max(self.trans_id, line_id)
        elif line_id > self.trans_id:
            self.trans.set_tentative(text)

    def get_all_text(self):
        """Return the text shown: the original view, then the translation view if it is shown too."""
        parts = [v.get_visible_text() for v in self.get_views() if v.isVisibleTo(self)]
        return '\n\n'.join(p for p in parts if p.strip())

    def clear_all(self):
        for v in self.get_views():
            v.clear_all()


class CaptionFrame(QWidget):
    """Paints the rounded translucent background behind the captions."""

    def __init__(self, cfg, view):
        super().__init__()
        self.cfg = cfg
        self.lay = QVBoxLayout(self)
        self.lay.setContentsMargins(14, 8, 14, 8)
        self.lay.addWidget(view)
        self.setCursor(Qt.CursorShape.SizeAllCursor)   # the edge around the text moves the window

    def paintEvent(self, event):
        cc = self.cfg.caption
        _, bg, _ = get_scheme_colors(cc)
        bg.setAlphaF(cc.bg_opacity)
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(bg)
        p.drawRoundedRect(self.rect(), 10, 10)


class CaptionWindow(QWidget):
    """Frameless floating caption window: drag the text to select it, drag blank space or the edge to move the window,
    resize at the corner, right-click for options."""
    toggled_click_through = Signal(bool)
    toggled_on_top = Signal(bool)
    dock_requested = Signal()
    geometry_changed = Signal(list)

    def __init__(self, cfg):
        super().__init__()
        self.cfg = cfg
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_MacAlwaysShowToolWindow)  # macOS hides tool windows of inactive apps
        self.setWindowTitle(tr('Captions'))
        self.frame = CaptionFrame(cfg, QWidget())
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.addWidget(self.frame)
        self.grip = QSizeGrip(self)
        self.grip.resize(16, 16)
        self.pane = None
        self._drag = None
        self.apply_flags()
        geo = cfg.caption.geometry
        if len(geo) == 4 and geo[2] > 50 and geo[3] > 30:
            self.setGeometry(*geo)
        else:
            self.resize(900, 140)

    def set_pane(self, pane):
        """Put the shared CaptionPane into this window."""
        old = self.frame.lay.itemAt(0).widget() if self.frame.lay.count() else None
        if old is not None and old is not pane:
            self.frame.lay.removeWidget(old)
            if not isinstance(old, CaptionPane):
                old.deleteLater()
        if pane is not self.pane:   # set_pane runs again after each docking: connect once
            for view in pane.get_views():
                view.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
                view.customContextMenuRequested.connect(lambda pos, v=view: self._menu(v, pos))
                view.viewport().installEventFilter(self)
                view.viewport().setMouseTracking(True)   # for the cursor shape over text and blank space
        self.pane = pane
        self.frame.lay.addWidget(pane)
        pane.show()

    def apply_flags(self):
        """Apply always-on-top and click-through (re-shows the window, as Qt requires)."""
        cc = self.cfg.caption
        visible = self.isVisible()
        flags = Qt.WindowType.Window | Qt.WindowType.FramelessWindowHint | Qt.WindowType.Tool
        if cc.on_top:
            flags |= Qt.WindowType.WindowStaysOnTopHint
        if cc.click_through:
            flags |= Qt.WindowType.WindowTransparentForInput
        self.setWindowFlags(flags)
        self.grip.setVisible(not cc.click_through)
        if visible:
            self.show()

    def fit_lines(self):
        """Resize the height to show the configured number of lines (in each pane when they are stacked)."""
        if self.pane is None:
            return
        m = self.frame.lay.contentsMargins()
        rows = self.pane.get_rows()
        h = int(self.pane.get_line_height() * self.cfg.caption.max_lines * rows + m.top() + m.bottom() + 12 * rows)
        self.resize(self.width(), h)

    def resizeEvent(self, event):
        self.grip.move(self.width() - self.grip.width(), self.height() - self.grip.height())
        super().resizeEvent(event)

    def moveEvent(self, event):
        super().moveEvent(event)
        self._emit_geometry()

    def _emit_geometry(self):
        g = self.geometry()
        self.geometry_changed.emit([g.x(), g.y(), g.width(), g.height()])

    def _start_move(self, event):
        """Move the window with the mouse: by the system if it can, else by following the mouse moves."""
        if self.windowHandle() is not None and self.windowHandle().startSystemMove():
            return
        self._drag = event.globalPosition().toPoint() - self.frameGeometry().topLeft()

    def mousePressEvent(self, event):   # the edge around the text
        if event.button() == Qt.MouseButton.LeftButton:
            self._start_move(event)
        else:
            super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self._drag is not None:
            self.move(event.globalPosition().toPoint() - self._drag)
        else:
            super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        self._drag = None
        super().mouseReleaseEvent(event)

    def _get_view(self, obj):
        """Return the caption view whose viewport obj is, while the pane is in this window; else None."""
        if self.pane is None or self.pane.window() is not self:
            return None   # docked in the main window: plain text boxes
        return next((v for v in self.pane.get_views() if v.viewport() is obj), None)

    def eventFilter(self, obj, event):
        # On the text the left button selects; on blank space it moves the window (Shift: always select).
        view = self._get_view(obj)
        if view is None:
            return super().eventFilter(obj, event)
        t = event.type()
        if t == event.Type.MouseMove and not event.buttons():
            on_text = view.is_on_text(event.position())
            obj.setCursor(Qt.CursorShape.IBeamCursor if on_text else Qt.CursorShape.SizeAllCursor)
        if t == event.Type.MouseButtonPress and event.button() == Qt.MouseButton.LeftButton \
                and not (event.modifiers() & Qt.KeyboardModifier.ShiftModifier) \
                and not view.is_on_text(event.position()):
            self._start_move(event)
            return True
        if t == event.Type.MouseMove and self._drag is not None:
            self.move(event.globalPosition().toPoint() - self._drag)
            return True
        if t == event.Type.MouseButtonRelease and self._drag is not None:
            self._drag = None
            return True
        return super().eventFilter(obj, event)

    def _menu(self, view, pos):
        cc = self.cfg.caption
        menu = QMenu(self)
        a_top = menu.addAction(tr('Always on top'))
        a_top.setCheckable(True)
        a_top.setChecked(cc.on_top)
        a_click = menu.addAction(tr('Click-through'))
        a_click.setCheckable(True)
        a_click.setChecked(cc.click_through)
        a_dock = menu.addAction(tr('Show captions inside the main window'))
        menu.addSeparator()
        a_copy_sel = menu.addAction(tr('Copy'))
        a_copy_sel.setEnabled(view.textCursor().hasSelection())
        a_copy = menu.addAction(tr('Copy all'))
        a_clear = menu.addAction(tr('Clear'))
        act = menu.exec(view.mapToGlobal(pos) if view else self.mapToGlobal(QPoint(0, 0)))
        if act is a_top:
            self.toggled_on_top.emit(a_top.isChecked())
        elif act is a_click:
            self.toggled_click_through.emit(a_click.isChecked())
        elif act is a_dock:
            self.dock_requested.emit()
        elif act is a_copy_sel:
            view.copy()
        elif act is a_copy and self.pane:   # without selecting, which would scroll to the end
            QGuiApplication.clipboard().setText(self.pane.get_all_text())
        elif act is a_clear and self.pane:
            self.pane.clear_all()
