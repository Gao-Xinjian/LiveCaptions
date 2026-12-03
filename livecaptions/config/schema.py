"""
Settings schema. Every option carries its UI metadata, so the settings window is generated from it.

Metadata keys: label, tip, choices [(value, label)], lo/hi/step, unit, kind, advanced, backends, policies, live.
kind: None (from the type), 'device', 'model', 'mt_model', 'gpu', 'mt_gpu', 'dir', 'file', 'lines', 'multi', 'color',
'font', 'hotkey', 'lang', 'profile', 'hidden'. backends / policies: the backends or streaming policies an option applies to
(others grey it out). live: the option takes effect while captions run; otherwise on the next Start.
"""
from dataclasses import dataclass, field, fields

from livecaptions.translate.languages import TARGET_CHOICES

CONFIG_VERSION = 1


def opt(default, label='', *, tip='', choices=None, lo=None, hi=None, step=None, unit='', kind=None,
        advanced=False, backends=None, policies=None, live=False, decimals=None):
    """Declare one option with its UI metadata."""
    meta = dict(label=label, tip=tip, choices=choices, lo=lo, hi=hi, step=step, unit=unit, kind=kind,
                advanced=advanced, backends=backends, policies=policies, live=live, decimals=decimals)
    if isinstance(default, (list, dict)):
        return field(default_factory=lambda: type(default)(default), metadata=meta)
    return field(default=default, metadata=meta)


WCPP = ('whispercpp',)
FW = ('fasterwhisper',)
LA = ('local_agreement',)
VC = ('vad_chunk',)
SW = ('sliding_window',)

LANGUAGES = [('auto', 'Auto detect'), ('en', 'English'), ('zh', 'Chinese'), ('de', 'German'), ('fr', 'French'),
             ('es', 'Spanish'), ('it', 'Italian'), ('ja', 'Japanese'), ('ko', 'Korean'), ('ru', 'Russian'),
             ('pt', 'Portuguese'), ('nl', 'Dutch')]

LAYOUTS = [('both', 'Original and translation, line by line'), ('original', 'Original only'),
           ('translation', 'Translation only'), ('columns', 'Two columns: original left, translation right'),
           ('rows', 'Two panes: original above, translation below')]

DEFAULT_BLACKLIST = [
    'Thanks for watching', 'Thank you for watching'
]
DEFAULT_EXACT_HALLUCINATIONS = [
    '谢谢观看', '谢谢观看。', 'Thank you.'
    ]


@dataclass
class AudioCfg:
    source: str = opt('mic', 'Audio source', choices=[('mic', 'Microphone'), ('system', 'System audio (Speaker)')],
                      tip='Which sound is captioned: a microphone, or what this computer plays.\n'
                          'System audio uses WASAPI loopback on Windows and a Core Audio process tap on macOS.')
    device_id: str = opt('', 'Device', kind='device',
                         tip='The audio device to capture from.\n'
                             'System default follows device changes; a chosen device stays fixed.')
    device_name: str = opt('', kind='hidden')
    tap_apps: str = opt('', 'Only these apps (macOS)',
                        tip='macOS system audio only: bundle IDs of the apps to capture.\n'
                            'Other apps are ignored. Empty = all system audio. The apps must be running when captions start.')
    pause_close: bool = opt(False, 'Close the device while paused',
                        tip='Releases the audio device while captions are paused.\n'
                            'On: saves a little power, and resuming takes a moment longer.')
    gain_db: float = opt(0.0, 'Input gain', lo=-20.0, hi=30.0, step=1.0, unit='dB', live=True, decimals=0,
                        tip='Digital volume change applied to the captured audio.\n'
                            'Higher helps quiet voices in recordings and speech detection; too high clips. 0 = no change.')
    
    channel_mode: str = opt('mix', 'Channels', choices=[('mix', 'Mix to mono'), ('left', 'Left only'), ('right', 'Right only')], advanced=True,
                            tip='How a stereo input is turned into one channel.\n'
                                'Mix uses both sides. Pick one side if only it carries the voice, which avoids adding noise from the other.')
    period_ms: int = opt(50, 'Device period', lo=10, hi=500, unit='ms', advanced=True,
                         tip='How often the audio device hands new sound to the app.\n'
                             'Longer wakes the processor less, saving power, but adds a little delay.')
    ring_s: int = opt(30, 'Capture buffer', lo=5, hi=120, unit='s', advanced=True,
                      tip='Room for audio that is captured but not yet processed.\n'
                          'Larger survives longer slowdowns and uses more memory. When full, the oldest audio is dropped.')
    lpf_order: int = opt(4, 'Resampler filter order', lo=0, hi=8, advanced=True,
                         tip='Strength of the low-pass filter used when converting the audio to 16 kHz.\n'
                             'Higher gives cleaner sound and costs a little more CPU. 0 = no filter.')


@dataclass
class ModelCfg:
    backend: str = opt('whispercpp', 'Backend', choices=[('whispercpp', 'whisper.cpp'), ('fasterwhisper', 'faster-whisper')],
                       tip='The program library that runs the speech model.\n'
                           'whisper.cpp: CPU, Vulkan (Windows) or Metal (macOS) GPU. faster-whisper: CPU or NVIDIA GPU.')
    path: str = opt('', 'Model', kind='model',
                    tip='The speech recognition model: a ggml-*.bin file (whisper.cpp) or a CTranslate2 folder (faster-whisper).\n'
                        'Larger models are more accurate but slower and use more memory.')
    mt_path: str = opt('', 'Translation model', kind='mt_model',
                       tip='The translation model: a GGUF file (llama.cpp: TranslateGemma, Qwen3) or a CTranslate2 folder (NLLB-200, Opus-MT).\n'
                           'Larger models translate better but are slower and use more memory. Translation is turned on in the Translation page.')
    models_dir: str = opt('', 'Models folder', kind='dir',
                          tip='Folder where models are downloaded to and listed from.\n'
                              'Changing it does not move existing files. Empty = default folder.')
    idle_unload_min: int = opt(3, 'Unload the model when idle for', lo=0, hi=240, unit='min',
                               tip='Removes the model from memory after captions have been stopped this long.\n'
                                   'Frees memory, but the next Start takes a few seconds longer. 0 = keep it loaded.')

    hf_endpoint: str = opt('', 'Download server', advanced=True,
                           tip='Website that models are downloaded from.\n'
                               'A mirror such as https://hf-mirror.com may be faster. Empty = https://huggingface.co.')
    proxy: str = opt('', 'Download proxy', advanced=True,
                     tip='Proxy server for model downloads, e.g. http://127.0.0.1:7890.\n'
                         'Only affects downloading. Empty = system settings.')


@dataclass
class RecogCfg:
    language: str = opt('auto', 'Language', kind='lang', choices=LANGUAGES, live=False,
                        tip='The language being spoken. A language code can also be typed in.\n'
                            'Setting it is faster and more reliable; Auto detect costs extra work until the language is locked.')
    lang_lock_runs: int = opt(3, 'Lock the detected language after', lo=0, hi=50, unit='runs',
                              tip='With Auto detect: after this many runs, the most frequent language is kept.\n'
                                  'Fewer saves work sooner but may lock the wrong one. 0 = detect every run (mixed languages, costs more).')
    translate: bool = opt(False, 'Output English (Whisper translate)',
                          tip='Writes English text whatever language is spoken.\n'
                              'The original wording is not kept. Not supported by turbo, distil and .en models.')
    to_simplified: bool = opt(True, 'Chinese output in Simplified characters', live=True,
                              tip='Converts Chinese text to Simplified characters.\n'
                                  'Fixes the Traditional characters Whisper sometimes writes, at negligible cost.')
    device: str = opt('gpu', 'Compute device', choices=[('gpu', 'GPU'), ('cpu', 'CPU')],
                      tip='The processor that runs the model.\n'
                          'GPU is usually much faster. A discrete GPU can use more power than an integrated one or the CPU.')
    gpu_device: int = opt(0, 'GPU', kind='gpu',
                          tip='Which graphics card runs the model when the compute device is GPU.\n'
                              'Discrete cards are usually faster; integrated ones usually use less power.')
    threads: int = opt(4, 'CPU threads', lo=1, hi=64,
                       tip='Number of CPU threads used for recognition.\n'
                           'More finishes sooner but wakes more cores. Never more than the logical cores are used.')
    compute_type: str = opt('int8', 'Compute type', backends=FW,
                        choices=[('default', 'Model default'), ('int8', 'int8'), ('int8_float16', 'int8_float16'),
                                    ('int8_float32', 'int8_float32'), ('float16', 'float16'), ('float32', 'float32')],
                        tip='Number format used for the model weights.\n'
                            'int8: least memory, fast on CPUs. float16: for NVIDIA GPUs. Larger formats use more memory.')
    beam_size: int = opt(3, 'Beam size', lo=1, hi=10,
                         tip='Number of candidate sentences the decoder keeps while writing.\n'
                             '1 = fastest (greedy). Larger beams are slower and a little more accurate.')
    hotwords: bool = opt(False, 'Also pass the terms as hotwords', backends=FW,
                         tip="Also passes your terms to faster-whisper's hotword input.\n"
                             'May recognise the terms better but can insert them wrongly. Needs "Give the terms to Whisper".')
    
    flash_attn: bool = opt(True, 'Flash attention', backends=WCPP, advanced=True,
                           tip="A more efficient way to compute the model's attention.\n"
                               'On: usually faster, with less GPU memory. Turn off only if the GPU gives errors or wrong text.')
    best_of: int = opt(5, 'Best of (sampling)', lo=1, hi=10, advanced=True,
                       tip='Number of random candidates tried when decoding with a temperature above 0.\n'
                           'More may recover better text from hard audio but makes those retries slower.')
    patience: float = opt(1.0, 'Beam patience', lo=0.5, hi=3.0, step=0.1, backends=FW, advanced=True, decimals=1,
                          tip='How long beam search keeps looking before it picks the result.\n'
                              'Higher is slower and may be slightly more accurate. Only matters with a beam size above 1.')
    temperature: float = opt(0.0, 'Temperature', lo=0.0, hi=1.0, step=0.1, advanced=True, decimals=1,
                             tip='Randomness of the first decoding attempt.\n'
                                 '0 = always the most likely text (recommended). Higher gives more varied and less reliable text.')
    temperature_inc: float = opt(0.2, 'Temperature fallback step', lo=0.0, hi=1.0, step=0.1, advanced=True, decimals=1,
                                 tip='How much the temperature rises when a bad result is decoded again.\n'
                                     'Retries can rescue hard audio but cost time. Larger steps mean fewer retries. 0 = never retry.')
    entropy_thold: float = opt(2.4, 'Entropy / compression ratio threshold', lo=0.0, hi=10.0, step=0.1, advanced=True, decimals=1,
                               tip='Limit for detecting repetitive output, which is then decoded again.\n'
                                   'whisper.cpp: higher retries more often. faster-whisper (compression ratio): lower retries more often.')
    logprob_thold: float = opt(-1.0, 'Log probability threshold', lo=-10.0, hi=0.0, step=0.1, advanced=True, decimals=1,
                               tip='Lowest confidence (average log probability) a result may have before it is decoded again.\n'
                                   'Closer to 0 is stricter: more retries, more time.')
    no_speech_thold: float = opt(0.6, 'No-speech threshold', lo=0.0, hi=1.0, step=0.05, advanced=True, decimals=2,
                                 tip='No-speech probability above which a low-confidence segment counts as silence.\n'
                                     'Lower discards more noise but may lose quiet speech.')
    length_penalty: float = opt(-1.0, 'Length penalty', lo=-1.0, hi=2.0, step=0.1, advanced=True, decimals=1,
                                tip='How strongly longer or shorter results are preferred when candidates are compared.\n'
                                    'Higher values favour longer text. -1 = default.')
    max_initial_ts: float = opt(1.0, 'Max initial timestamp', lo=0.0, hi=30.0, step=0.5, unit='s', advanced=True, decimals=1,
                                tip='Latest time at which the first word of the audio may start.\n'
                                    'Too small can misplace speech after a silence.')
    suppress_blank: bool = opt(True, 'Suppress blank output', advanced=True,
                               tip='Stops the decoder from starting with a blank or ending at once.\n'
                                   'On (recommended): fewer empty results.')
    suppress_nst: bool = opt(True, 'Suppress non-speech tokens', backends=WCPP, advanced=True,
                             tip='Blocks symbols that are not spoken words.\n'
                                 'On: no "*", music notes or brackets in the captions.')
    audio_ctx_mode: str = opt('full', 'Encoder window', backends=WCPP, advanced=True,
                              choices=[('full', 'Full 30 s'), ('auto', 'Fit to the audio'), ('fixed', 'Fixed size')],
                              tip='How much audio the encoder, the heaviest part of the model, processes in each run.\n'
                                  'Smaller is cheaper but loses or invents words. "Fit to the audio" can be slower on GPUs.')
    audio_ctx: int = opt(768, 'Encoder window size', lo=64, hi=1500, unit='frames', backends=WCPP, advanced=True,
                         tip='Encoder window length used with "Fixed size" (50 frames = 1 s).\n'
                             'Smaller is faster and less accurate; it also caps the longest buffer.')
    token_timestamps: bool = opt(True, 'Token timestamps', backends=WCPP, advanced=True,
                                 tip='Estimates a time for every token (piece of a word).\n'
                                     'On: audio is trimmed next to the right words, at a small cost. Max segment length needs it.')
    thold_pt: float = opt(0.01, 'Timestamp probability threshold', lo=0.0, hi=1.0, step=0.01, backends=WCPP, advanced=True, decimals=2,
                          tip='Minimum probability for a predicted token time to be used.\n'
                              'Higher keeps only surer times, leaving more of them rough. Needs token timestamps.')
    thold_ptsum: float = opt(0.01, 'Timestamp sum probability threshold', lo=0.0, hi=1.0, step=0.01, backends=WCPP, advanced=True, decimals=2,
                             tip='Minimum summed probability of all time tokens for a predicted time to be used.\n'
                                 'Higher is stricter. Needs token timestamps.')
    single_segment: bool = opt(False, 'Single segment per run', backends=WCPP, advanced=True,
                               tip='Forces each run to return one segment.\n'
                                   'On: the buffer has fewer places to be cut (see Streaming).')
    max_len: int = opt(0, 'Max segment length', lo=0, hi=500, unit='chars', backends=WCPP, advanced=True,
                       tip='Longest text of one segment, in characters.\n'
                           'Shorter segments give more cut points. Needs token timestamps. 0 = no limit.')
    split_on_word: bool = opt(False, 'Split segments on words', backends=WCPP, advanced=True,
                              tip='Where segments are split when a max segment length is set.\n'
                                  'On: between words. Off: may split inside a word.')
    max_tokens: int = opt(0, 'Max tokens per segment', lo=0, hi=224, backends=WCPP, advanced=True,
                          tip='Most tokens one segment may contain.\n'
                              'A low limit stops runaway output but may cut sentences. No effect with single segment. 0 = no limit.')
    suppress_regex: str = opt('', 'Suppress tokens matching', backends=WCPP, advanced=True,
                              tip='A regular expression; matching tokens are never written.\n'
                                  'Useful to ban unwanted symbols. Empty = nothing banned.')


@dataclass
class StreamCfg:
    policy: str = opt('local_agreement', 'Streaming policy',
                      choices=[('local_agreement', 'LocalAgreement-n (steady text, ~1–2 s)'),
                               ('vad_chunk', 'VAD-chunked (one run per sentence, cheapest)'),
                               ('sliding_window', 'Sliding window (whisper.cpp stream style)')],
                      tip='The method that decides when to run the model and when text becomes final.\n'
                          'LocalAgreement: steady, runs often. VAD-chunked: cheapest, text after each sentence, '
                          'needs a VAD. Sliding window: re-runs a window until it is full.')
    step_s: float = opt(1.0, 'Run every', lo=0.2, hi=10.0, step=0.1, unit='s', decimals=1, policies=LA + SW,
                        tip='Amount of new speech collected before the model runs again.\n'
                            'Shorter shows text sooner but uses more power.')
    preview_on: bool = opt(False, 'Show a preview while speaking', policies=VC,
                           tip='Shows the unfinished sentence in grey while it is being spoken.\n'
                               'On: text appears earlier, at the cost of extra runs and power.')
    adapt_on: bool = opt(False, 'Run less often when inference falls behind', live=True,
                         tip='Automatically waits longer between runs when the computer cannot keep up.\n'
                             'On: text comes later, but the delay stops growing. VAD-chunked spaces out its previews.')
    pause_s: float = opt(1.0, 'Pause that ends a sentence (T2)', lo=0.2, hi=5.0, step=0.1, unit='s', decimals=1,
                         tip='Silence that marks the end of a sentence (T2).\n'
                             'Shorter makes text final sooner but may split sentences.')
    adaptive_pause: bool = opt(False, 'Shorter pauses end long sentences',
                               tip='Lets long sentences end on shorter pauses.\n'
                                   'On: the required pause shrinks from T2 to the minimum as a sentence grows, avoiding very long ones.')
    max_line_chars: int = opt(80, 'Longest caption line', lo=10, hi=400, unit='chars', live=True,
                              tip='Characters after which a new caption line starts.\n'
                                  'Shorter gives more, shorter lines in captions and saved transcripts.')
    break_on_sentence: bool = opt(True, 'New line after each sentence', live=True,
                                  tip='Starts a new line after sentence-ending punctuation.\n'
                                      'Off: lines break only at pauses or the length limit.')

    agree_n: int = opt(2, 'Runs that must agree (n)', lo=2, hi=5, policies=LA, advanced=True,
                       tip='How many runs in a row must give the same text before it is final.\n'
                           'Higher is steadier but final text comes later.')
    preview_s: float = opt(3.0, 'Preview every', lo=0.5, hi=20.0, step=0.5, unit='s', decimals=1, policies=VC, advanced=True,
                           tip='Amount of new speech needed before the preview is refreshed.\n'
                               'Shorter is more up to date but uses more power.')
    window_s: float = opt(10.0, 'Window length', lo=2.0, hi=29.0, step=1.0, unit='s', decimals=0, policies=SW, advanced=True,
                          tip='Length of audio re-recognised by the sliding window before it becomes final.\n'
                              'Longer gives more context and accuracy, but each run costs more and text is final later.')
    keep_s: float = opt(1.0, 'Overlap kept for the next window', lo=0.0, hi=5.0, step=0.1, unit='s', decimals=1, policies=SW, advanced=True,
                        tip='Audio carried from the end of one window into the next.\n'
                            'Helps words at the edge be heard whole; their final text is not repeated.')
    pause_min_s: float = opt(0.3, 'Shortest pause', lo=0.1, hi=2.0, step=0.1, unit='s', decimals=1, advanced=True,
                             tip='The shortest pause required, used for very long sentences.\n'
                                 'Lower breaks long speech sooner, possibly mid-sentence. Used with shorter pauses on.')
    adaptive_from_s: float = opt(5.0, 'Start shrinking at', lo=0.0, hi=30.0, step=1.0, unit='s', decimals=0, advanced=True,
                                 tip='Sentence length at which the required pause starts to shrink.\n'
                                     'Lower splits sentences more readily. Used with shorter pauses on.')
    adaptive_to_s: float = opt(20.0, 'Reach the minimum at', lo=1.0, hi=30.0, step=1.0, unit='s', decimals=0, advanced=True,
                               tip='Sentence length at which the shortest pause applies. Set it above the start value.\n'
                                   'Lower reaches the minimum sooner. Used with shorter pauses on.')
    noise_reset_s: float = opt(2.0, 'Discard unrecognised sound after (T1)', lo=0.5, hi=10.0, step=0.5, unit='s', decimals=1, advanced=True,
                               tip='Sound with no recognised words is discarded after this long (T1).\n'
                                   'Shorter wastes less work on noise but may drop slow or faint beginnings.')
    max_buffer_s: float = opt(25.0, 'Longest buffer (T3)', lo=5.0, hi=29.0, step=1.0, unit='s', decimals=0, advanced=True,
                              tip='Most audio held before a forced cut (T3), made at a quiet point.\n'
                                  'Longer gives more context but slower runs.')
    smart_cut_s: float = opt(3.0, 'Look for the quietest point within', lo=0.5, hi=10.0, step=0.5, unit='s', decimals=1, policies=LA + VC, advanced=True,
                             tip='How far back from the end to look for the quietest point at a forced cut.\n'
                                 'Longer finds better cut points but leaves more audio to recognise again.')
    trim_after_s: float = opt(15.0, 'Trim the buffer once longer than', lo=2.0, hi=28.0, step=1.0, unit='s', decimals=0, policies=LA, advanced=True,
                              tip='Buffer length above which audio with final text is removed.\n'
                                  'Shorter keeps runs fast; longer keeps more context.')
    cut_at: str = opt('segment', 'Trim at', policies=LA, 
                      choices=[('segment', 'End of a final Whisper segment'), ('sentence', 'End of a final sentence')], advanced=True,
                      tip='The kind of boundary where the buffer may be trimmed.\n'
                          'Segment: trims more often, cheaper runs. Sentence: keeps more context.')
    preroll_s: float = opt(0.3, 'Audio kept before speech starts', lo=0.0, hi=2.0, step=0.1, unit='s', decimals=1, advanced=True,
                           tip='Audio kept from just before speech is detected.\n'
                               'Longer protects the first word but adds a little work.')
    idle_end_s: float = opt(1.0, 'End a sentence when the device sends nothing for', lo=0.2, hi=10.0, step=0.1, unit='s', decimals=1, advanced=True,
                            tip='Ends the sentence when the device sends no data for this long, as loopback does while nothing plays.\n'
                                'Shorter makes text final sooner; too short may split speech.')
    commit_on_pause: bool = opt(True, 'Pause makes all text final', advanced=True,
                                tip='What happens to unfinished text when you press Pause.\n'
                                    'On: it becomes final. Off: it is discarded.')
    adapt_load: int = opt(80, 'Inference share that lengthens the step', lo=30, hi=100, step=5, unit='%', advanced=True, live=True,
                          tip='How busy recognition may be before the step is lengthened: run time as a share of the step.\n'
                              'Lower slows down earlier and saves power; higher keeps text quicker with less headroom.')
    adapt_max_s: float = opt(6.0, 'Longest adapted step', lo=1.0, hi=20.0, step=0.5, unit='s', decimals=1, advanced=True, live=True,
                             tip='Upper limit of the automatically lengthened step.\n'
                                 'Higher copes with slower computers but allows longer delays.')


@dataclass
class VadCfg:
    method: str = opt('silero', 'Speech detection (VAD)',
                      choices=[('silero', 'Silero VAD'), ('ten', 'TEN VAD'), ('energy', 'Adaptive energy threshold'),
                               ('off', 'Off (everything is speech)')],
                      tip='How speech is told apart from silence and noise. The model runs only when speech is heard.\n'
                          'Silero and TEN are accurate; energy is nearly free but cruder; Off costs the most power.')
    threshold: float = opt(0.5, 'Speech threshold', lo=0.05, hi=0.95, step=0.05, decimals=2, live=True,
                           tip='Speech probability at which speech is taken to start.\n'
                               'Higher ignores more noise but may miss quiet speech.')
    agc_on: bool = opt(True, 'Automatic gain for speech detection', live=True,
                       tip='Raises quiet audio for Silero or TEN only; recording and recognition are unaffected.\n'
                           'On: catches distant or soft voices, which Silero otherwise misses below about -30 dBFS.')
    margin_db: float = opt(10.0, 'Speech above the noise floor by', lo=1.0, hi=40.0, step=1.0, unit='dB', decimals=0, live=True,
                           tip='How far above the noise floor sound must be for the energy detector to call it speech.\n'
                               'Higher ignores more noise but may miss soft speech.')

    cascade: bool = opt(False, 'Energy gate before the neural VAD', advanced=True,
                        tip='A cheap loudness check that runs before Silero or TEN.\n'
                            'On: saves power in quiet rooms but may miss very faint speech.')
    neg_threshold: float = opt(0.35, 'Silence threshold', lo=0.0, hi=0.9, step=0.05, decimals=2, live=True, advanced=True,
                               tip='Speech probability below which it counts as silence; in between, the previous state holds.\n'
                                   'Higher ends speech sooner; lower rides over brief dips.')
    min_speech_ms: int = opt(150, 'Shortest speech', lo=0, hi=2000, step=10, unit='ms', live=True, advanced=True,
                             tip='Shortest sound that can start a sentence.\n'
                                 'Higher ignores clicks and coughs but may miss very short words.')
    silero_model: str = opt('', 'Silero model', kind='file', advanced=True,
                            tip='The Silero speech detection model file (ggml-silero-*.bin).\n'
                                'Empty = the one in the models folder.')
    ten_library: str = opt('', 'TEN VAD library', kind='file', advanced=True,
                           tip='The TEN VAD library file: ten_vad.dll (Windows) or libten_vad.dylib (macOS).\n'
                               'Empty = the one in the models folder.')
    ten_hop: str = opt('256', 'TEN VAD frame', choices=[('256', '16 ms (256 samples)'), ('160', '10 ms (160 samples)')], advanced=True,
                       tip='Length of audio TEN VAD judges at a time.\n'
                           '10 ms reacts more finely; 16 ms costs a little less.')
    min_level_db: float = opt(-55.0, 'Ignore sound quieter than', lo=-90.0, hi=-10.0, step=1.0, unit='dBFS', decimals=0, live=True, advanced=True,
                              tip='Absolute loudness below which the energy detector always reports silence.\n'
                                  'Higher (closer to 0) ignores more faint sound.')
    silero_threads: int = opt(1, 'Silero threads', lo=1, hi=4, advanced=True,
                              tip='CPU threads used by Silero.\n'
                                  '1 is enough for this tiny model; more mostly wastes power.')
    agc_max_db: float = opt(30.0, 'Most gain', lo=0.0, hi=50.0, step=1.0, unit='dB', decimals=0, live=True, advanced=True,
                            tip='Largest boost the automatic gain may apply.\n'
                                'Higher catches quieter speech but also raises noise.')
    floor_window_s: float = opt(10.0, 'Noise floor window', lo=1.0, hi=60.0, step=1.0, unit='s', decimals=0, advanced=True,
                                tip='Recent audio used by the energy detector to estimate background noise.\n'
                                    'Longer is steadier; shorter adapts faster to a changing room.')
    floor_percentile: float = opt(10.0, 'Noise floor percentile', lo=1.0, hi=50.0, step=1.0, decimals=0, advanced=True,
                                  tip='Which percentile of recent loudness the energy detector takes as the noise floor.\n'
                                      'Higher assumes more noise, so detection is less sensitive.')
    band_limit: bool = opt(True, 'Only speech frequencies (100 - 4000 Hz)', advanced=True,
                           tip='The energy detector measures only 100-4000 Hz, where speech is.\n'
                               'On: hum and hiss outside this range are ignored, at a little extra CPU.')


@dataclass
class FilterCfg:
    blacklist_on: bool = opt(True, 'Drop known hallucinations', live=True,
                             tip='Removes phrases Whisper tends to invent in silence or noise, such as "Thanks for watching".\n'
                                 'On: results matching the two lists below are dropped.')
    blacklist: list = opt(DEFAULT_BLACKLIST, 'Phrases (one per line)', kind='lines', live=True,
                          tip='Phrases that mark a result as invented, one per line.\n'
                              'A whole run containing any of them is dropped, so avoid common words.')
    exact: list = opt(DEFAULT_EXACT_HALLUCINATIONS, 'Whole-text matches (one per line)', kind='lines', live=True,
                      tip='Texts that are dropped only when they are the whole result, one per line.\n'
                          'Safe for short phrases that may also occur inside real speech.')
    no_speech_on: bool = opt(True, 'Drop segments that are probably not speech', live=True,
                             tip='Removes segments that Whisper judges to be non-speech and is unsure about.\n'
                                 'On: less invented text; quiet speech may occasionally be lost.')
    repetition_on: bool = opt(True, 'Cut repeated words', live=True,
                              tip='Cuts loops where Whisper repeats a word or short phrase over and over.\n'
                                  'On: removes the runaway repeats and what follows them in that result.')
    rate_on: bool = opt(True, 'Drop runs with too much text for the audio', live=True,
                        tip='Drops results with more text than anyone could say in that time.\n'
                            'On: removes a typical kind of invented text.')

    blacklist_regex: bool = opt(False, 'Phrases are regular expressions', live=True, advanced=True,
                                tip='How the phrase list is read.\n'
                                    'On: case-sensitive regular expressions. Off: plain text, any case.')
    no_speech_prob: float = opt(0.6, 'No-speech probability above', lo=0.0, hi=1.0, step=0.05, decimals=2, live=True, advanced=True,
                                tip='No-speech probability a segment must exceed to be dropped.\n'
                                    'Higher drops fewer segments. The confidence limit below must also be met.')
    avg_logprob: float = opt(-1.0, 'and average log probability below', lo=-5.0, hi=0.0, step=0.1, decimals=1, live=True, advanced=True,
                             tip='Confidence (average log probability) a segment must be under to be dropped.\n'
                                 'Closer to 0 drops more segments.')
    repetition_max: int = opt(4, 'Repeats allowed', lo=1, hi=20, live=True, advanced=True,
                              tip='Back-to-back repeats allowed before cutting.\n'
                                  'Lower cuts loops earlier but may trim deliberate repetition.')
    max_units_per_s: float = opt(12.0, 'Max words / characters per second', lo=2.0, hi=50.0, step=1.0, decimals=0, live=True, advanced=True,
                                 tip='Speech rate limit; an English word or a Chinese character counts as one.\n'
                                     'Lower is stricter and may drop fast speakers.')
    terms_only: bool = opt(True, 'Drop new lines made only of terms', live=True, advanced=True,
                           tip='Drops a new line consisting only of your terms.\n'
                               'On: avoids terms "heard" in noise; a term said completely alone is also dropped.')
    kana_in_zh: bool = opt(True, 'Drop Japanese kana in Chinese', live=True, advanced=True,
                           tip='Removes Japanese kana from Chinese transcripts.\n'
                               'On: hides a common noise error; turn off if Japanese words matter.')


@dataclass
class TermsCfg:
    profile: str = opt('default', 'Profile', kind='profile', live=True,
                       tip='A named list of terms, e.g. one per course. Edit the terms below.\n'
                           'Switching changes which words Whisper is primed with.')
    use_terms: bool = opt(True, 'Give the terms to Whisper', live=True,
                          tip='Adds your terms to the prompt, the text Whisper reads before listening.\n'
                              'On: terms are spelled correctly more often. Not used when translating.')
    use_context: bool = opt(True, 'Give recent text to Whisper', live=True,
                            tip='Adds recent captions to the prompt.\n'
                                'On: more consistent wording and punctuation, but mistakes may repeat. Costs a little time.')

    context_chars: int = opt(200, 'Recent text', lo=0, hi=1000, unit='chars', live=True, advanced=True,
                             tip='Amount of recent text offered to the prompt.\n'
                                 'More gives more context, limited by the prompt size.')
    prompt_tokens: int = opt(200, 'Prompt size', lo=0, hi=224, unit='tokens', live=True, advanced=True,
                             tip='Longest prompt (terms plus recent text); Whisper reads at most 224 tokens.\n'
                                 'Larger gives more context but slightly slower runs. 0 = no prompt.')
    term_tokens: int = opt(100, 'Terms may use', lo=0, hi=224, unit='tokens', live=True, advanced=True,
                           tip='Share of the prompt that terms may fill.\n'
                               'More fits more terms but leaves less for recent text. Terms at the end are left out first.')


@dataclass
class SaveCfg:
    dir: str = opt('', 'Save folder', kind='dir',
                   tip='Folder where each session is saved in its own subfolder.\n'
                       'Empty = Documents/LiveCaptions.')
    save_audio: bool = opt(True, 'Save audio',
                           tip='Records the captured audio (16 kHz mono).\n'
                               'On: you can replay it later; uses disk space.')
    audio_format: str = opt('wav', 'Audio format', choices=[('wav', 'WAV (16-bit)'), ('flac', 'FLAC'), ('opus', 'Opus (small)')],
                            tip='File format of the recording.\n'
                                'WAV is largest; FLAC is lossless and smaller; Opus is smallest. FLAC and Opus need the soundfile package.')
    save_text: bool = opt(True, 'Save transcript',
                          tip='Saves the final captions as text files.\n'
                              'Off: no transcript is kept on disk.')
    formats: list = opt(['txt'], 'Transcript formats', kind='multi',
                        choices=[('txt', 'Text (.txt)'), ('srt', 'Subtitles (.srt)'), ('vtt', 'WebVTT (.vtt)'),
                                 ('jsonl', 'JSON lines (.jsonl)'), ('md', 'Markdown (.md)')],
                        tip='Which transcript files are written; one per checked format.\n'
                            'SRT and WebVTT are subtitles with times; text and Markdown are for reading; JSON lines is for programs.')

    name_pattern: str = opt('%Y-%m-%d %H-%M-%S {profile}', 'Session folder name', advanced=True,
                            tip='Name of each session folder: strftime date codes, plus {profile} for the terms profile.\n'
                                'Only affects new sessions.')
    flush_s: float = opt(2.0, 'Write to disk every', lo=0.5, hi=60.0, step=0.5, unit='s', decimals=1, advanced=True,
                         tip='How often recordings and transcripts are written to disk.\n'
                             'Shorter loses less in a crash but wakes the disk more often.')


@dataclass
class CaptionCfg:
    docked: bool = opt(False, 'Show captions inside the main window', live=True,
                       tip='Where the captions are shown.\n'
                           'On: at the bottom of this window. Off: in a separate floating window.')
    scheme: str = opt('dark', 'Colours', live=True, choices=[('dark', 'White on black'), ('light', 'Black on white'), ('custom', 'Custom')],
                      tip='Colour set of the captions.\n'
                          'Custom enables the four colour settings below.')
    fg: str = opt('#FFFFFF', 'Text colour', kind='color', live=True,
                  tip='Colour of final text.\n'
                      'Used with custom colours only.')
    bg: str = opt('#000000', 'Background colour', kind='color', live=True,
                  tip='Colour behind the captions.\n'
                      'Used with custom colours only.')
    tentative_fg: str = opt('#9A9A9A', 'Unfinished text colour', kind='color', live=True,
                            tip='Colour of text that may still change.\n'
                                'Used with custom colours only.')
    trans_fg: str = opt('#FFE08A', 'Translation colour', kind='color', live=True,
                        tip='Colour of the translated lines.\n'
                            'Used with custom colours only.')
    bg_opacity: float = opt(0.65, 'Background opacity', lo=0.0, hi=1.0, step=0.05, decimals=2, live=True,
                            tip='How solid the caption background is.\n'
                                '0 = fully transparent, 1 = solid.')
    font_family: str = opt('', 'Font', kind='font', live=True,
                           tip='Typeface of the captions.\n'
                               'Empty = the system font.')
    font_size: int = opt(24, 'Font size', lo=8, hi=96, unit='pt', live=True,
                         tip='Size of the caption text.\n'
                             'Larger is easier to read but fits less text.')
    bold: bool = opt(False, 'Bold', live=True,
                     tip='Uses thicker letters.\n'
                         'On: easier to read over busy backgrounds.')
    max_lines: int = opt(3, 'Visible lines', lo=1, hi=30, live=True,
                         tip='Number of lines the floating caption window is sized for.\n'
                             'More shows more history but covers more of the screen.')
    layout: str = opt('both', 'With translation', choices=LAYOUTS, live=True,
                      tip='How the captions show the translation while it is on (Translation page).\n'
                          'Line by line keeps each translation under its original; two columns or panes keep them apart.')
    trans_size: int = opt(85, 'Translation text size', lo=40, hi=150, step=5, unit='%', live=True,
                          tip='Size of the translated text, relative to the font size.\n'
                              'Smaller keeps the original in front; larger makes the translation easier to read.')
    click_through: bool = opt(False, 'Click-through', live=True,
                              tip='Lets mouse clicks pass through the caption window to what is below.\n'
                                  'On: it cannot be dragged or resized. Turn off with the main window button, tray menu or hotkey.')
    geometry: list = opt([], kind='hidden')

    text_opacity: float = opt(1.0, 'Text opacity', lo=0.1, hi=1.0, step=0.05, decimals=2, live=True, advanced=True,
                              tip='How solid the caption text is.\n'
                                  'Lower lets what is behind show through but is harder to read.')
    line_spacing: float = opt(1.15, 'Line spacing', lo=0.8, hi=3.0, step=0.05, decimals=2, live=True, advanced=True,
                              tip='Distance between lines, as a multiple of normal height.\n'
                                  'Larger is airier and shows less text in the same space.')
    align: str = opt('left', 'Alignment', choices=[('left', 'Left'), ('center', 'Centre')], live=True, advanced=True,
                     tip='Horizontal position of the text.\n'
                         'Left or centred.')
    tentative_italic: bool = opt(False, 'Unfinished text in italics', live=True, advanced=True,
                                 tip='Slants text that may still change.\n'
                                     'On: easier to tell unfinished from final text.')
    on_top: bool = opt(True, 'Always on top', live=True, advanced=True,
                       tip='Keeps the floating caption window above other windows.\n'
                           'Off: other windows can cover the captions.')
    scrollback: int = opt(1000, 'Lines kept for scrolling back', lo=10, hi=100000, live=True, advanced=True,
                          tip='Lines kept in the caption view for scrolling back with the mouse wheel.\n'
                              'More uses a little more memory. Saved files always keep everything.')
    hk_start: str = opt('Ctrl+Alt+S', 'Hotkey: start / pause', kind='hotkey', live=True, advanced=True,
                        tip='Key combination that starts, pauses and resumes captions.\n'
                            'Click the box and press the keys; clear it to disable.')
    hk_stop: str = opt('Ctrl+Alt+X', 'Hotkey: stop', kind='hotkey', live=True, advanced=True,
                       tip='Key combination that stops captions.\n'
                           'Click the box and press the keys; clear it to disable.')
    hk_click: str = opt('Ctrl+Alt+C', 'Hotkey: click-through', kind='hotkey', live=True, advanced=True,
                        tip='Key combination that turns click-through on or off.\n'
                            'Click the box and press the keys; clear it to disable.')
    hk_show: str = opt('Ctrl+Alt+H', 'Hotkey: show / hide captions', kind='hotkey', live=True, advanced=True,
                       tip='Key combination that shows or hides the floating caption window.\n'
                           'Click the box and press the keys; clear it to disable.')


@dataclass
class ShareCfg:
    enabled: bool = opt(False, 'Share the captions in a web page', live=True,
                        tip='Serves the live captions as a read-only web page; programs can read /events and /transcript.txt.\n'
                            'On: browsers on this computer can watch, and other devices if allowed below.')
    lan: bool = opt(False, 'Allow devices on the local network', live=True,
                    tip='Lets phones and computers on the same network open the page.\n'
                        'On: others nearby can read your captions. Windows asks once for firewall permission.')
    use_code: bool = opt(True, 'Local network needs the access code', live=True,
                         tip='Requires an access code from other devices; the links below include it.\n'
                             'Off: anyone on the network can read the captions. This computer never needs it.')
    layout: str = opt('both', 'Page layout with translation', choices=LAYOUTS, live=True,
                      tip='What the page shows first while translation is on.\n'
                          'Each viewer can still switch the layout on the page.')
    code: str = opt('', kind='hidden')

    port: int = opt(8765, 'Port', lo=1024, hi=65535, live=True, advanced=True,
                    tip='The number after the colon in the page address.\n'
                        'Change it if another program already uses it.')
    send_partial: bool = opt(True, 'Also send the grey unfinished text', live=True, advanced=True,
                             tip='Also shows the grey unfinished text on the page.\n'
                                 'Off: only final text, which updates later but never changes.')
    partial_interval_s: float = opt(0.5, 'Send unfinished text at most every', lo=0.1, hi=5.0, step=0.1, unit='s', decimals=1, advanced=True, live=True,
                                    tip='Shortest time between updates of the grey text on the page.\n'
                                        'Longer sends less data but the page lags more.')


@dataclass
class TranslateCfg:
    enabled: bool = opt(False, 'Translate the captions', live=True,
                        tip='Translates each finished line after recognition; the captions never wait for it.\n'
                            'On: needs a translation model (Model page) and costs extra power and memory.')
    target: str = opt('zh', 'Translate into', choices=TARGET_CHOICES, live=True,
                      tip='The language of the translation.\n'
                          'Lines already in this language stay as they are.')
    device: str = opt('gpu', 'Device', choices=[('gpu', 'GPU'), ('cpu', 'CPU')],
                      tip='The processor that runs the translation model.\n'
                          'GPU is usually faster. CTranslate2 models (NLLB, Opus-MT) use only NVIDIA GPUs, otherwise the CPU.')
    gpu_device: int = opt(0, 'GPU', kind='mt_gpu',
                          tip='Which graphics card runs the translation model when the device is GPU.\n'
                              'Discrete cards are usually faster; integrated ones usually use less power.')
    threads: int = opt(4, 'CPU threads', lo=1, hi=64,
                       tip='Number of CPU threads used for translation.\n'
                           'More finishes sooner but wakes more cores. Never more than the logical cores are used.')
    partial: bool = opt(False, 'Also translate the unfinished text', live=True,
                        tip='Shows a grey preview translation of the line being spoken, replaced when the line is finished.\n'
                            'On: the translation appears earlier, at the cost of one more translation per interval.')
    prompt: str = opt('', 'Extra instructions', live=True,
                      tip='Extra instructions for chat models such as Qwen3, e.g. "Use a formal style."\n'
                          'TranslateGemma, NLLB and Opus-MT take none.')
    use_terms: bool = opt(True, 'Give the terms to the model', live=True,
                          tip='Gives the terms of the Terms page to chat models such as Qwen3.\n'
                              'On: terms are translated more consistently; a long list makes each line a little slower.')

    partial_interval_s: float = opt(2.0, 'Translate unfinished text at most every', lo=0.5, hi=30.0, step=0.5, unit='s', decimals=1, live=True, advanced=True,
                                    tip='Shortest time between preview translations of the unfinished line.\n'
                                        'Shorter is more up to date but uses more power.')
    context_lines: int = opt(2, 'Earlier lines as context', lo=0, hi=10, live=True, advanced=True,
                             tip='Earlier lines, with their translations, that chat models see as context.\n'
                                 'More keeps names and terms consistent but makes each line slower.')
    beam_size: int = opt(2, 'Beam size (CTranslate2)', lo=1, hi=8, live=True, advanced=True,
                         tip='Number of candidate translations a CTranslate2 model keeps while writing.\n'
                             '1 = fastest (greedy). Larger beams are slower and a little more accurate.')
    ctx_tokens: int = opt(2048, 'Context size (llama.cpp)', lo=512, hi=32768, step=512, unit='tokens', advanced=True,
                          tip='Most tokens a llama.cpp model holds at once: instructions, earlier lines and the translation.\n'
                              'Larger fits more context but uses more memory.')
    yield_to_asr: bool = opt(True, 'Pause while recognition runs (llama.cpp)', live=True, advanced=True,
                             tip='Makes a llama.cpp translation wait between tokens while Whisper runs.\n'
                                 'On: translation never delays the captions themselves. Off: translations may come sooner.')


@dataclass
class MonitorCfg:
    enabled: bool = opt(True, 'Show the monitor strip', live=True,
                        tip='The strip with the waveform and resource readings above the buttons.\n'
                            'Off: hides it and also disables the silent-input warning.')
    show_wave: bool = opt(True, 'Waveform', live=True,
                          tip='A moving graph of the captured audio: grey before inference has covered it, then blue.\n'
                              'Off: saves a little drawing work.')
    show_vad: bool = opt(True, 'Speech detection under the waveform', live=True,
                         tip='A green line under the waveform where speech was detected.\n'
                             'Useful for tuning the speech detection settings.')
    show_ram: bool = opt(True, 'Memory', live=True,
                         tip='Memory used by this app.\n'
                             'Display only.')
    show_cpu: bool = opt(True, 'CPU', live=True,
                         tip='Processor use of this app.\n'
                             'Display only.')
    show_gpu: bool = opt(True, 'GPU (Windows)', live=True,
                         tip='GPU use of this app (Windows only).\n'
                             'Off: also skips reading it.')
    show_busy: bool = opt(True, 'Load (inference)', live=True,
                          tip='Share of time spent recognising speech.\n'
                              'Near 100 % means the computer is barely keeping up. Display only.')
    show_rtf: bool = opt(True, 'Real-time factor (RTF)', live=True,
                         tip='Real-time factor: seconds of processing per second of audio.\n'
                             'Below 1 keeps up. Display only.')
    show_power: bool = opt(True, 'Power', live=True,
                           tip='Battery charge and whether the laptop is plugged in.\n'
                               'Display only.')
    silent_warn_s: int = opt(10, 'Warn when the input is silent for', lo=0, hi=600, unit='s', live=True,
                             tip='Shows a warning when the input has been silent this long.\n'
                                 'Helps notice a muted or wrong device. 0 = never.')

    wave_s: float = opt(6.0, 'Waveform length', lo=1.0, hi=60.0, step=1.0, unit='s', decimals=0, live=True, advanced=True,
                        tip='Seconds of audio the waveform spans.\n'
                            'Longer shows more history in less detail.')
    fps: int = opt(25, 'Waveform frame rate', lo=5, hi=30, unit='fps', live=True, advanced=True,
                   tip='How many times per second the waveform is redrawn.\n'
                       'Higher is smoother but uses more CPU.')
    sample_s: float = opt(1.0, 'Resource sampling interval', lo=0.5, hi=10.0, step=0.5, unit='s', decimals=1, live=True, advanced=True,
                          tip='How often the readings are updated.\n'
                              'Shorter is more current but costs a little more.')
    cpu_per_core: bool = opt(False, 'CPU % per core (100 % = one core)', live=True, advanced=True,
                             tip='How CPU use is counted.\n'
                                 'Off: 100 % = all cores busy. On: 100 % = one core, so it can exceed 100 %.')


@dataclass
class GeneralCfg:
    ui_lang: str = opt('en', 'Interface language', choices=[('en', 'English'), ('zh_CN', '简体中文')], live=True,
                       tip='Language of menus and settings.\n'
                           'Does not change the recognition language (see Recognition).')
    start_minimized: bool = opt(False, 'Start minimised to the tray',
                                tip='Starts with only the tray icon.\n'
                                    'On: the main window stays hidden at startup.')
    low_priority: bool = opt(False, 'Run at low priority',
                             tip='Lets other programs use the processor first.\n'
                                 'On: the computer stays responsive but captions may lag under load. On macOS, restart to undo.')
    eco_qos: bool = opt(False, 'Windows efficiency mode (EcoQoS)',
                        tip='Windows 11 runs the app on efficient cores at low clock speed.\n'
                            'On: saves power but recognition is slower; check that captions keep up.')

    log_level: int = opt(3, 'Native log level', lo=1, hi=5, advanced=True,
                         tip='Detail of messages from the native library: 1 debug, 2 info, 3 warnings, 4 errors, 5 silent.\n'
                             'Lower prints more, useful for troubleshooting.')


@dataclass
class Config:
    version: int = CONFIG_VERSION
    audio: AudioCfg = field(default_factory=AudioCfg)
    model: ModelCfg = field(default_factory=ModelCfg)
    recog: RecogCfg = field(default_factory=RecogCfg)
    stream: StreamCfg = field(default_factory=StreamCfg)
    vad: VadCfg = field(default_factory=VadCfg)
    filters: FilterCfg = field(default_factory=FilterCfg)
    terms: TermsCfg = field(default_factory=TermsCfg)
    save: SaveCfg = field(default_factory=SaveCfg)
    caption: CaptionCfg = field(default_factory=CaptionCfg)
    translate: TranslateCfg = field(default_factory=TranslateCfg)
    share: ShareCfg = field(default_factory=ShareCfg)
    monitor: MonitorCfg = field(default_factory=MonitorCfg)
    general: GeneralCfg = field(default_factory=GeneralCfg)


SECTIONS = [f.name for f in fields(Config) if f.name != 'version']
