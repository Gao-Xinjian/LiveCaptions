"""Languages of the translation: the target choices and each language's code in the model families."""

# (code, English name, NLLB-200 code). Codes are Whisper's (ISO 639-1); zh-Hant is Traditional Chinese.
LANGS = [
    ('zh', 'Simplified Chinese', 'zho_Hans'),
    ('zh-Hant', 'Traditional Chinese', 'zho_Hant'),
    ('en', 'English', 'eng_Latn'),
    ('de', 'German', 'deu_Latn'),
    ('fr', 'French', 'fra_Latn'),
    ('es', 'Spanish', 'spa_Latn'),
    ('it', 'Italian', 'ita_Latn'),
    ('pt', 'Portuguese', 'por_Latn'),
    ('nl', 'Dutch', 'nld_Latn'),
    ('ru', 'Russian', 'rus_Cyrl'),
    ('uk', 'Ukrainian', 'ukr_Cyrl'),
    ('pl', 'Polish', 'pol_Latn'),
    ('cs', 'Czech', 'ces_Latn'),
    ('sv', 'Swedish', 'swe_Latn'),
    ('da', 'Danish', 'dan_Latn'),
    ('fi', 'Finnish', 'fin_Latn'),
    ('no', 'Norwegian', 'nob_Latn'),
    ('el', 'Greek', 'ell_Grek'),
    ('hu', 'Hungarian', 'hun_Latn'),
    ('ro', 'Romanian', 'ron_Latn'),
    ('tr', 'Turkish', 'tur_Latn'),
    ('ar', 'Arabic', 'arb_Arab'),
    ('he', 'Hebrew', 'heb_Hebr'),
    ('fa', 'Persian', 'pes_Arab'),
    ('hi', 'Hindi', 'hin_Deva'),
    ('ja', 'Japanese', 'jpn_Jpan'),
    ('ko', 'Korean', 'kor_Hang'),
    ('vi', 'Vietnamese', 'vie_Latn'),
    ('th', 'Thai', 'tha_Thai'),
    ('id', 'Indonesian', 'ind_Latn'),
    ('ms', 'Malay', 'zsm_Latn'),
    ('yue', 'Cantonese', 'yue_Hant'),
]
TARGET_CHOICES = [(code, name) for code, name, _ in LANGS if code != 'yue']
NAMES = {code: name for code, name, _ in LANGS}
NLLB_CODES = {code: nllb for code, _, nllb in LANGS}


def get_name(code):
    """Return the English name of a language code (the code itself if unknown)."""
    return NAMES.get(code, code)


def get_base(code):
    """Return the language without its script or region: 'zh-Hant' -> 'zh'."""
    return (code or '').split('-')[0].lower()


def is_same(src, tgt):
    """Return whether text in src needs no translation into tgt (Whisper's Chinese is made Simplified)."""
    return src == tgt or (get_base(src) == get_base(tgt) and get_base(tgt) != 'zh')
