"""Simplified Chinese interface text (English source -> Chinese). Missing entries fall back to English."""
TABLE = {
    # Status and messages.
    'Ready.': '就绪。',
    'lc_native is missing: run python scripts/build_native.py': '缺少 lc_native：请运行 python scripts/build_native.py',
    'Choose or download a model first (Model page).': '请先选择或下载模型（“模型”页）。',
    'Stopping…': '正在停止…',
    'Model unloaded after being idle.': '空闲时间已到，模型已卸载。',
    'This change applies at the next Start.': '此更改在下次开始时生效。',
    'No sound from the input for': '输入已无声音',
    'Some hotkeys could not be registered (used by another app?):': '部分快捷键无法注册（可能被其他程序占用）：',
    'microphone': '麦克风',
    'system audio': '系统声音',
    'Loading the model…': '正在加载模型…',
    'Paused': '已暂停',
    'Listening to the': '正在收听',
    'The audio device changed; capture follows the new default device.': '音频设备已改变，采集已切换到新的默认设备。',
    'Listening': '正在收听',
    'Error:': '错误：',
    'Stopped.': '已停止。',
    'Saved in': '已保存到',
    'Still running. Use the tray icon to show the window or quit.': '仍在运行。可通过托盘图标显示窗口或退出。',
    'macOS: global hotkeys work only while a LiveCaptions window is active.': 'macOS：快捷键仅在 LiveCaptions 窗口处于活动状态时有效。',
    # Controls, tray and caption window.
    'Start': '开始',
    'Pause': '暂停',
    'Resume': '继续',
    'Stop': '停止',
    'Open folder': '打开文件夹',
    'Quit': '退出',
    'Captions': '字幕',
    'Always on top': '始终置顶',
    'Click-through': '点击穿透',
    'Show captions inside the main window': '在主窗口内显示字幕',
    'Copy all': '全部复制',
    'Clear': '清空',
    'Show / hide captions': '显示 / 隐藏字幕',
    'Show the main window': '显示主窗口',
    'Open the session folder': '打开会话文件夹',
    # Forms.
    'Choose a colour': '选择颜色',
    'Browse…': '浏览…',
    'Advanced options': '高级选项',
    'Choose a folder': '选择文件夹',
    'Choose a file': '选择文件',
    'Default': '默认',
    'Not used by this backend': '此后端不使用该选项',
    'Refresh': '刷新',
    'System default': '系统默认',
    '(default)': '（默认）',
    '(not found)': '（未找到）',
    'No GPU found: the CPU is used': '未找到 GPU：使用 CPU',
    'discrete': '独立显卡',
    'integrated': '集成显卡',
    # Models.
    'Download…': '下载…',
    'Delete': '删除',
    'Download models': '下载模型',
    'Download': '下载',
    'Cancel download': '取消下载',
    'Close': '关闭',
    'No model selected. Download one, or browse to a model file or folder.': '未选择模型。请下载一个，或浏览选择模型文件或文件夹。',
    'Choose a CTranslate2 model folder': '选择 CTranslate2 模型文件夹',
    'Choose a ggml model file': '选择 ggml 模型文件',
    'Only models in the models folder can be deleted here.': '这里只能删除模型文件夹中的模型。',
    'Delete this model from the disk? This cannot be undone.': '从磁盘删除此模型？此操作无法撤销。',
    'Model': '模型',
    'Memory (approx.)': '内存（约）',
    'Translate': '翻译',
    'Installed': '已安装',
    'Silero VAD model (speech detection)': 'Silero VAD 模型（语音检测）',
    'Choose a model in the list first.': '请先在列表中选择一个模型。',
    'Not enough free disk space.': '磁盘空间不足。',
    'Downloading': '正在下载',
    'Cancelled. The download resumes where it stopped next time.': '已取消。下次下载会从中断处继续。',
    'openai-whisper .pt models are not supported yet.': '暂不支持 openai-whisper 的 .pt 模型。',
    'yes': '是',
    'no': '否',
    'Not a model this app can read:': '无法读取的模型：',
    'Models go to:': '模型保存到：',
    'This model is for the other backend:': '此模型属于另一个后端：',
    'Download failed:': '下载失败：',
    'Installed:': '已安装：',
    # Monitor strip.
    'RAM': '内存',
    'CPU': 'CPU',
    'Inference': '推理',
    'Share of time spent in inference': '推理所占的时间比例',
    'GPU': 'GPU',
    # Terms and general page.
    'New…': '新建…',
    'Terms of this profile (separated by spaces or commas)': '此配置的术语（用空格、逗号或顿号分隔）',
    'e.g. hippocampus, dendrite, synapse': '例如：突触 递质 抑制',
    'New profile': '新建配置',
    'Profile name (e.g. the course):': '配置名称（例如课程名）：',
    'Delete the profile': '删除配置',
    'terms': '个术语',
    'tokens': 'token',
    'Tokens are counted once a model is loaded.': '加载模型后才能统计 token 数。',
    'Too long: the last terms are left out.': '太长：最后的术语将被忽略。',
    'Export settings…': '导出设置…',
    'Import settings…': '导入设置…',
    'Open the settings folder': '打开设置文件夹',
    'Reset to defaults': '恢复默认',
    'Export settings': '导出设置',
    'Import settings': '导入设置',
    'Reset all settings to their defaults?': '将所有设置恢复为默认值？',
    # Pages and groups.
    'Audio': '音频',
    'Recognition': '识别',
    'Streaming': '流式处理',
    'VAD & filters': 'VAD 与过滤',
    'Speech detection': '语音检测',
    'Hallucination filters': '幻觉过滤',
    'Terms': '术语',
    'Saving': '保存',
    'Monitor': '监控',
    'General': '通用',
    # Units.
    's': '秒',
    'min': '分钟',
    'runs': '次',
    'frames': '帧',
    'chars': '字符',
    # Audio.
    'Audio source': '音频源',
    'Microphone': '麦克风',
    'System audio (Speaker)': '系统声音（扬声器）',
    'Device': '设备',
    'Channels': '声道',
    'Mix to mono': '混合为单声道',
    'Left only': '仅左声道',
    'Right only': '仅右声道',
    'Input gain': '输入增益',
    'Device period': '设备周期',
    'Capture buffer': '采集缓冲区',
    'Resampler filter order': '重采样滤波器阶数',
    'Close the device while paused': '暂停时关闭设备',
    # Model.
    'Backend': '后端',
    'Models folder': '模型文件夹',
    'Download server': '下载服务器',
    'Download proxy': '下载代理',
    'Unload the model when idle for': '空闲多久后卸载模型',
    # Recognition.
    'Language': '语言',
    'Auto detect': '自动检测',
    'English': '英语',
    'Chinese': '中文',
    'German': '德语',
    'French': '法语',
    'Spanish': '西班牙语',
    'Italian': '意大利语',
    'Japanese': '日语',
    'Korean': '韩语',
    'Russian': '俄语',
    'Portuguese': '葡萄牙语',
    'Dutch': '荷兰语',
    'Lock the detected language after': '自动检测后锁定语言的次数',
    'Output English (Whisper translate)': '输出英文（Whisper 翻译）',
    'Chinese output in Simplified characters': '中文输出为简体字',
    'Compute device': '计算设备',
    'Flash attention': 'Flash attention',
    'CPU threads': 'CPU 线程数',
    'Compute type': '计算类型',
    'Model default': '模型默认',
    'Beam size': 'Beam 大小',
    'Best of (sampling)': '采样候选数（best of）',
    'Beam patience': 'Beam patience',
    'Temperature': '温度',
    'Temperature fallback step': '温度回退步长',
    'Entropy / compression ratio threshold': '熵 / 压缩比阈值',
    'Log probability threshold': '对数概率阈值',
    'No-speech threshold': '无语音阈值',
    'Length penalty': '长度惩罚',
    'Max initial timestamp': '最大起始时间戳',
    'Suppress blank output': '抑制空白输出',
    'Suppress non-speech tokens': '抑制非语音 token',
    'Encoder window': '编码器窗口',
    'Full 30 s': '完整 30 秒',
    'Fit to the audio': '适应音频长度',
    'Fixed size': '固定大小',
    'Encoder window size': '编码器窗口大小',
    'Token timestamps': 'Token 时间戳',
    'Timestamp probability threshold': '时间戳概率阈值',
    'Timestamp sum probability threshold': '时间戳概率和阈值',
    'Single segment per run': '每次运行只输出一个分段',
    'Max segment length': '最大分段长度',
    'Split segments on words': '按词分段',
    'Max tokens per segment': '每段最多 token 数',
    'Suppress tokens matching': '抑制匹配的 token',
    'Also pass the terms as hotwords': '同时把术语作为 hotwords 传入',
    # Streaming.
    'Streaming policy': '流式策略',
    'LocalAgreement-n (steady text, ~1–2 s)': 'LocalAgreement-n（文字稳定，约 1–2 秒）',
    'VAD-chunked (one run per sentence, cheapest)': '按 VAD 分段（每句只运行一次，最省）',
    'Sliding window (whisper.cpp stream style)': '滑动窗口（whisper.cpp stream 方式）',
    'Show a preview while speaking': '说话时显示预览',
    'Preview every': '预览间隔',
    'Window length': '窗口长度',
    'Overlap kept for the next window': '留给下一个窗口的重叠',
    'Not used by this streaming policy': '当前流式策略不使用该选项',
    'Runs that must agree (n)': '需要一致的运行次数（n）',
    'Run every': '运行间隔',
    'Pause that ends a sentence (T2)': '结束一句话的停顿（T2）',
    'Shorter pauses end long sentences': '长句用更短的停顿结束',
    'Shortest pause': '最短停顿',
    'Start shrinking at': '从此长度开始缩短',
    'Reach the minimum at': '在此长度达到最小值',
    'Discard unrecognised sound after (T1)': '丢弃未识别的声音（T1）',
    'Longest buffer (T3)': '最长缓冲（T3）',
    'Look for the quietest point within': '在最近多长时间内找最安静处',
    'Trim the buffer once longer than': '缓冲超过此长度时修剪',
    'Trim at': '修剪位置',
    'End of a final Whisper segment': '已定稿的 Whisper 分段结尾',
    'End of a final sentence': '已定稿的句子结尾',
    'Audio kept before speech starts': '语音开始前保留的音频',
    'End a sentence when the device sends nothing for': '设备无数据多久后结束一句话',
    'Pause makes all text final': '暂停时所有文字定稿',
    'Longest caption line': '字幕行最大长度',
    'New line after each sentence': '每句话后换行',
    # VAD.
    'Speech detection (VAD)': '语音检测（VAD）',
    'Silero VAD': 'Silero VAD',
    'Adaptive energy threshold': '自适应能量阈值',
    'Off (everything is speech)': '关闭（全部当作语音）',
    'Energy gate before the neural VAD': '神经网络 VAD 之前先用能量门限',
    'Speech threshold': '语音阈值',
    'Silence threshold': '静音阈值',
    'Shortest speech': '最短语音',
    'Silero model': 'Silero 模型',
    'Silero threads': 'Silero 线程数',
    'TEN VAD': 'TEN VAD',
    'TEN VAD library': 'TEN VAD 库文件',
    'TEN VAD frame': 'TEN VAD 帧长',
    '16 ms (256 samples)': '16 毫秒（256 个采样）',
    '10 ms (160 samples)': '10 毫秒（160 个采样）',
    'Automatic gain for speech detection': '语音检测自动增益',
    'TEN VAD library (speech detection; Apache 2.0 with Agora\'s conditions)': 'TEN VAD 库（语音检测；Apache 2.0 加 Agora 附加条款）',
    'Licence:': '许可证：',
    'Only these apps (macOS)': '只采集这些应用（macOS）',
    'System audio capture needs Windows, or macOS 14.2 or later.': '采集系统声音需要 Windows，或 macOS 14.2 及以上。',
    'macOS asks for permission the first time: allow it in System Settings > Privacy & Security (microphone, and '
    'screen & system audio recording).':
        'macOS 第一次使用时会请求权限：请在“系统设置 > 隐私与安全性”中允许（麦克风，以及屏幕与系统录音）。',
    'Most gain': '最大增益',
    'Noise floor window': '底噪统计窗口',
    'Noise floor percentile': '底噪百分位',
    'Speech above the noise floor by': '语音需高于底噪',
    'Ignore sound quieter than': '忽略低于此音量的声音',
    'Only speech frequencies (100 - 4000 Hz)': '只看语音频段（100 - 4000 Hz）',
    # Filters.
    'Drop known hallucinations': '丢弃已知的幻觉',
    'Phrases (one per line)': '短语（每行一个）',
    'Whole-text matches (one per line)': '整句匹配（每行一个）',
    'Phrases are regular expressions': '短语为正则表达式',
    'Drop segments that are probably not speech': '丢弃很可能不是语音的分段',
    'No-speech probability above': '无语音概率高于',
    'and average log probability below': '且平均对数概率低于',
    'Cut repeated words': '截断重复的词',
    'Repeats allowed': '允许重复次数',
    'Drop runs with too much text for the audio': '丢弃文字量与音频长度不符的结果',
    'Max words / characters per second': '每秒最多词数 / 字数',
    'Drop new lines made only of terms': '丢弃只由术语组成的新行',
    'Drop Japanese kana in Chinese': '中文中丢弃日文假名',
    # Terms.
    'Profile': '配置',
    'Give the terms to Whisper': '把术语交给 Whisper',
    'Give recent text to Whisper': '把最近的文字交给 Whisper',
    'Recent text': '最近的文字',
    'Prompt size': '提示词长度',
    'Terms may use': '术语最多占用',
    # Saving.
    'Save folder': '保存文件夹',
    'Save audio': '保存音频',
    'Audio format': '音频格式',
    'WAV (16-bit)': 'WAV（16 位）',
    'Opus (small)': 'Opus（体积小）',
    'Save transcript': '保存转写文本',
    'Transcript formats': '文本格式',
    'Text (.txt)': '文本（.txt）',
    'Subtitles (.srt)': '字幕（.srt）',
    'WebVTT (.vtt)': 'WebVTT（.vtt）',
    'JSON lines (.jsonl)': 'JSON lines（.jsonl）',
    'Markdown (.md)': 'Markdown（.md）',
    'Session folder name': '会话文件夹名',
    'Write to disk every': '写入磁盘间隔',
    # Caption window.
    'Colours': '颜色',
    'White on black': '黑底白字',
    'Black on white': '白底黑字',
    'Custom': '自定义',
    'Text colour': '文字颜色',
    'Background colour': '背景颜色',
    'Unfinished text colour': '未定稿文字颜色',
    'Background opacity': '背景不透明度',
    'Text opacity': '文字不透明度',
    'Font': '字体',
    'Font size': '字号',
    'Bold': '粗体',
    'Line spacing': '行距',
    'Visible lines': '显示行数',
    'Alignment': '对齐',
    'Left': '左对齐',
    'Centre': '居中',
    'Unfinished text in italics': '未定稿文字用斜体',
    'Clicks go to the windows below. Toggle back with the button in the main window or the tray menu.':
        '点击会穿透到下方窗口。用主窗口里的按钮或托盘菜单切换回来。',
    'Lines kept for scrolling back': '可回滚的行数',
    'Hotkey: start / pause': '快捷键：开始 / 暂停',
    'Hotkey: stop': '快捷键：停止',
    'Hotkey: click-through': '快捷键：点击穿透',
    'Hotkey: show / hide captions': '快捷键：显示 / 隐藏字幕',
    # Monitor.
    'Show the monitor strip': '显示监控条',
    'Waveform': '音波',
    'Memory': '内存',
    'Inference load': '推理负载',
    'GPU (Windows)': 'GPU（Windows）',
    'Waveform length': '音波长度',
    'Waveform frame rate': '音波帧率',
    'Resource sampling interval': '资源采样间隔',
    'CPU % per core (100 % = one core)': 'CPU 百分比按单核计（100% = 一个核心）',
    'Warn when the input is silent for': '输入静音多久后提醒',
    # General.
    'Interface language': '界面语言',
    'Start minimised to the tray': '启动时最小化到托盘',
    'Run at low priority': '以低优先级运行',
    'Windows efficiency mode (EcoQoS)': 'Windows 效率模式（EcoQoS）',
    'Native log level': '原生库日志级别',
    # Automatic adaptation.
    'Run less often when inference falls behind': '推理跟不上时降低运行频率',
    'Inference share that lengthens the step': '触发拉长间隔的推理占比',
    'Longest adapted step': '自动拉长的最长间隔',
    'run every': '运行间隔',
    'Runs are spaced out because inference fell behind.': '推理跟不上，已自动拉长运行间隔。',
    # First-run dialog.
    'Welcome to LiveCaptions': '欢迎使用 LiveCaptions',
    'GPU found:': '找到 GPU：',
    'No GPU found; the CPU will do the work.': '没有找到 GPU，将由 CPU 运算。',
    'Captions need a speech recognition model. It is not included: choose one to download '
    '(it stays on this computer), or use a model file you already have.':
        '生成字幕需要语音识别模型。程序不自带模型：请选择一个下载（模型只保存在这台电脑上），或使用你已有的模型文件。',
    'accurate; best with a GPU': '准确，最好配合 GPU',
    'lighter; fine on the CPU': '更轻，CPU 也能胜任',
    'fastest, less accurate': '最快，但准确度较低',
    'More models, also for faster-whisper, are on the Model page under Download….':
        '更多模型（包括 faster-whisper 的）在“模型”页的“下载…”里。',
    'Download through hf-mirror.com (faster in mainland China)': '通过 hf-mirror.com 下载（在中国大陆更快）',
    'Use a model file I have…': '使用已有的模型文件…',
    'Later': '以后再说',
    'Download and use': '下载并使用',
    'Cancel': '取消',
    'the speech detector': '语音检测模型',
    # Pages split from "VAD & filters".
    'VAD': '语音检测',
    'Filters': '幻觉过滤',
    # Monitor strip.
    'Load': '负载',
    'Power': '电量',
    '(AC)': '（接电）',
    'Plugged in': '已接电源',
    'On battery': '使用电池',
    'Real-time factor: seconds of inference per second of audio. Below 1 keeps up.':
        '实时率：每秒音频需要的推理秒数。低于 1 才跟得上。',
    'Speech detection under the waveform': '在音波下方显示语音检测',
    'Load (inference)': '负载（推理）',
    'Real-time factor (RTF)': '实时率（RTF）',
    # Sharing.
    'Sharing': '共享',
    'Share the captions in a web page': '用网页共享字幕',
    'Allow devices on the local network': '允许局域网里的设备访问',
    'Port': '端口',
    'Local network needs the access code': '局域网访问需要访问码',
    'Also send the grey unfinished text': '同时发送灰色的未定稿文字',
    'Send unfinished text at most every': '未定稿文字最快发送间隔',
    'Links': '链接',
    'New code': '更换访问码',
    'For programs, such as a chatbot: /events (live events), /transcript.txt and /transcript.json under the same address.':
        '供程序（例如 chatbot）使用：同一地址下的 /events（实时事件）、/transcript.txt 和 /transcript.json。',
    'Sharing is off.': '共享未开启。',
    'Copy': '复制',
    'Open': '打开',
    'Access code:': '访问码：',
    'This computer': '本机',
    'Local network': '局域网',
    'Could not start the page:': '网页无法启动：',
    'used by another program; choose another port.': '已被其他程序占用，请换一个端口。',
    'Connected:': '连接数：',
    'Other devices must be on the same network and use a link below.': '其他设备需要连在同一网络，并使用下面的链接。',
    'The page is running.': '网页正在运行。',
    # Translation.
    'Translation': '翻译',
    'Translation is on, but no translation model is chosen (Model page).': '翻译已开启，但还没有选择翻译模型（“模型”页）。',
    'Loading the translation model…': '正在加载翻译模型…',
    'Translating with': '翻译模型：',
    'Translation error:': '翻译出错：',
    'Not translated:': '未翻译：',
    'Translation model': '翻译模型',
    'No translation model selected. Download one, or browse to a GGUF file or a CTranslate2 folder.': '未选择翻译模型。请下载一个，或浏览选择 GGUF 文件或 CTranslate2 文件夹。',
    'Not a translation model this app can read:': '不是本程序能读取的翻译模型：',
    'Choose a GGUF model file (Cancel: a CTranslate2 folder)': '选择 GGUF 模型文件（取消则改选 CTranslate2 文件夹）',
    'Choose a CTranslate2 translation folder': '选择 CTranslate2 翻译模型文件夹',
    'Licence': '许可',
    'Translate the captions': '翻译字幕',
    'Translate into': '翻译成',
    'Also translate the unfinished text': '也翻译未定稿的文字',
    'Translate unfinished text at most every': '未定稿文字的翻译间隔至少',
    'Extra instructions': '附加提示词',
    'Give the terms to the model': '把术语交给模型',
    'Earlier lines as context': '作为上下文的前几行',
    'Beam size (CTranslate2)': '束搜索宽度（CTranslate2）',
    'Context size (llama.cpp)': '上下文长度（llama.cpp）',
    'Pause while recognition runs (llama.cpp)': '识别运行时暂停翻译（llama.cpp）',
    'Choose a translation model on the Model page (Download… lists TranslateGemma, Qwen3, NLLB-200 and Opus-MT).': '请在“模型”页选择翻译模型（“下载…”里有 TranslateGemma、Qwen3、NLLB-200 和 Opus-MT）。',
    'This build of lc_native has no llama.cpp: GGUF models cannot run. Rebuild it with scripts/build_native.py.': '这个 lc_native 没有编译进 llama.cpp，无法运行 GGUF 模型。请用 scripts/build_native.py 重新编译。',
    'Model:': '模型：',
    'CTranslate2 uses the GPU only with NVIDIA CUDA: here it runs on the CPU.': 'CTranslate2 只能用 NVIDIA CUDA 显卡，在这台电脑上用 CPU 运行。',
    'Opus-MT translates one language pair only, as in its name.': 'Opus-MT 只能翻译一个语言对，即名称中的那一对。',
    'Translation colour': '译文颜色',
    'With translation': '有翻译时的显示方式',
    'Translation text size': '译文字号',
    'Original and translation, line by line': '一行原文一行译文',
    'Original only': '只显示原文',
    'Translation only': '只显示译文',
    'Two columns: original left, translation right': '左右两栏：左边原文，右边译文',
    'Two panes: original above, translation below': '上下两栏：上面原文，下面译文',
    'Page layout with translation': '有翻译时网页的显示方式',
    'Simplified Chinese': '简体中文',
    'Traditional Chinese': '繁体中文',
    'Ukrainian': '乌克兰语',
    'Polish': '波兰语',
    'Czech': '捷克语',
    'Swedish': '瑞典语',
    'Danish': '丹麦语',
    'Finnish': '芬兰语',
    'Norwegian': '挪威语',
    'Greek': '希腊语',
    'Hungarian': '匈牙利语',
    'Romanian': '罗马尼亚语',
    'Turkish': '土耳其语',
    'Arabic': '阿拉伯语',
    'Hebrew': '希伯来语',
    'Persian': '波斯语',
    'Hindi': '印地语',
    'Vietnamese': '越南语',
    'Thai': '泰语',
    'Indonesian': '印尼语',
    'Malay': '马来语',
    'Cantonese': '粤语',
    # Tooltips of the settings: what the option is, then what changing it does.
    'Which sound is captioned: a microphone, or what this computer plays.\n'
    'System audio uses WASAPI loopback on Windows and a Core Audio process tap on macOS.':
        '字幕识别哪种声音：麦克风，或本机正在播放的声音。\n'
        '系统声音在 Windows 上使用 WASAPI loopback，在 macOS 上使用 Core Audio process tap。',
    'The audio device to capture from.\n'
    'System default follows device changes; a chosen device stays fixed.':
        '从哪个音频设备采集声音。\n'
        '选“系统默认”会随设备变化自动切换；选定某个设备则固定使用它。',
    'macOS system audio only: bundle IDs of the apps to capture.\n'
    'Other apps are ignored. Empty = all system audio. The apps must be running when captions start.':
        '仅限 macOS 系统声音：要采集的应用的 bundle ID。\n'
        '其他应用的声音会被忽略。留空 = 全部系统声音。开始字幕时这些应用必须已在运行。',
    'How a stereo input is turned into one channel.\n'
    'Mix uses both sides. Pick one side if only it carries the voice, which avoids adding noise from the other.':
        '立体声输入如何变成单声道。\n'
        '混合会同时使用两侧。如果只有一侧有人声，选那一侧可避免混入另一侧的噪声。',
    'Digital volume change applied to the captured audio.\n'
    'Higher helps quiet voices in recordings and speech detection; too high clips. 0 = no change.':
        '对采集到的音频做数字放大或缩小。\n'
        '调高有助于录音和语音检测听清小声说话；过高会削波失真。0 = 不改变。',
    'How often the audio device hands new sound to the app.\n'
    'Longer wakes the processor less, saving power, but adds a little delay.':
        '音频设备向程序交付新声音的间隔。\n'
        '越长唤醒处理器越少，更省电，但延迟略增。',
    'Room for audio that is captured but not yet processed.\n'
    'Larger survives longer slowdowns and uses more memory. When full, the oldest audio is dropped.':
        '存放已采集、尚未处理的音频的空间。\n'
        '越大越能扛住较长的卡顿，占用内存也更多。满了之后丢弃最早的音频。',
    'Strength of the low-pass filter used when converting the audio to 16 kHz.\n'
    'Higher gives cleaner sound and costs a little more CPU. 0 = no filter.':
        '把音频转换为 16 kHz 时所用低通滤波器的强度。\n'
        '越高声音越干净，CPU 开销略高。0 = 不滤波。',
    'Releases the audio device while captions are paused.\n'
    'On: saves a little power, and resuming takes a moment longer.':
        '暂停字幕时释放音频设备。\n'
        '开启：略微省电，继续时稍慢。',
    'The program library that runs the speech model.\n'
    'whisper.cpp: CPU, Vulkan (Windows) or Metal (macOS) GPU. faster-whisper: CPU or NVIDIA GPU.':
        '运行语音模型的程序库。\n'
        'whisper.cpp：CPU、Vulkan（Windows）或 Metal（macOS）GPU。faster-whisper：CPU 或 NVIDIA GPU。',
    'The speech recognition model: a ggml-*.bin file (whisper.cpp) or a CTranslate2 folder (faster-whisper).\n'
    'Larger models are more accurate but slower and use more memory.':
        '语音识别模型：ggml-*.bin 文件（whisper.cpp）或 CTranslate2 文件夹（faster-whisper）。\n'
        '模型越大越准，但更慢、占用内存更多。',
    'Folder where models are downloaded to and listed from.\n'
    'Changing it does not move existing files. Empty = default folder.':
        '下载模型和列出已安装模型所用的文件夹。\n'
        '更改后不会移动已有文件。留空 = 默认文件夹。',
    'Website that models are downloaded from.\n'
    'A mirror such as https://hf-mirror.com may be faster. Empty = https://huggingface.co.':
        '下载模型所用的网站。\n'
        '使用 https://hf-mirror.com 之类的镜像可能更快。留空 = https://huggingface.co。',
    'Proxy server for model downloads, e.g. http://127.0.0.1:7890.\n'
    'Only affects downloading. Empty = system settings.':
        '下载模型使用的代理服务器，例如 http://127.0.0.1:7890。\n'
        '只影响下载。留空 = 系统设置。',
    'Removes the model from memory after captions have been stopped this long.\n'
    'Frees memory, but the next Start takes a few seconds longer. 0 = keep it loaded.':
        '停止字幕这么久之后，把模型从内存中卸载。\n'
        '可释放内存，但下次开始要多等几秒。0 = 一直保持加载。',
    'The language being spoken. A language code can also be typed in.\n'
    'Setting it is faster and more reliable; Auto detect costs extra work until the language is locked.':
        '说话所用的语言，也可以直接输入语言代码。\n'
        '指定语言更快更稳；自动检测在语言锁定前会增加运算量。',
    'With Auto detect: after this many runs, the most frequent language is kept.\n'
    'Fewer saves work sooner but may lock the wrong one. 0 = detect every run (mixed languages, costs more).':
        '自动检测时：运行这么多次后固定为出现最多的语言。\n'
        '次数少能更早省下运算，但可能锁错。0 = 每次都检测（适合多语言混说，更耗电）。',
    'Writes English text whatever language is spoken.\n'
    'The original wording is not kept. Not supported by turbo, distil and .en models.':
        '无论说什么语言都输出英文。\n'
        '不保留原文。turbo、distil 和 .en 模型不支持。',
    'Converts Chinese text to Simplified characters.\n'
    'Fixes the Traditional characters Whisper sometimes writes, at negligible cost.':
        '把中文文字转换为简体字。\n'
        '纠正 Whisper 有时输出的繁体字，开销可忽略。',
    'The processor that runs the model.\n'
    'GPU is usually much faster. A discrete GPU can use more power than an integrated one or the CPU.':
        '运行模型的处理器。\n'
        'GPU 通常快得多。独立显卡可能比集成显卡或 CPU 更耗电。',
    'Which graphics card runs the model when the compute device is GPU.\n'
    'Discrete cards are usually faster; integrated ones usually use less power.':
        '计算设备选 GPU 时，用哪一块显卡运行模型。\n'
        '独立显卡通常更快；集成显卡通常更省电。',
    "A more efficient way to compute the model's attention.\n"
    'On: usually faster, with less GPU memory. Turn off only if the GPU gives errors or wrong text.':
        '一种更高效的注意力计算方法。\n'
        '开启：通常更快，占用显存更少。仅当 GPU 报错或输出异常时关闭。',
    'Number of CPU threads used for recognition.\n'
    'More finishes sooner but wakes more cores. Never more than the logical cores are used.':
        '识别使用的 CPU 线程数。\n'
        '越多算得越快，但会唤醒更多核心。实际不会超过逻辑核心数。',
    'Number format used for the model weights.\n'
    'int8: least memory, fast on CPUs. float16: for NVIDIA GPUs. Larger formats use more memory.':
        '模型权重使用的数值格式。\n'
        'int8：内存占用最小，在 CPU 上较快。float16：适合 NVIDIA GPU。位数越大占用内存越多。',
    'Number of candidate sentences the decoder keeps while writing.\n'
    '1 = fastest (greedy). Larger beams are slower and a little more accurate.':
        '解码时同时保留的候选句子数。\n'
        '1 = 最快（贪心解码）。越大越慢，准确率略有提高。',
    'Number of random candidates tried when decoding with a temperature above 0.\n'
    'More may recover better text from hard audio but makes those retries slower.':
        '温度高于 0 时尝试的随机候选数量。\n'
        '越多越可能从难辨的音频中得到更好结果，但这类重试会更慢。',
    'How long beam search keeps looking before it picks the result.\n'
    'Higher is slower and may be slightly more accurate. Only matters with a beam size above 1.':
        '束搜索在选定结果前继续寻找的程度。\n'
        '越高越慢，准确率可能略有提高。仅在 Beam 大小大于 1 时有效。',
    'Randomness of the first decoding attempt.\n'
    '0 = always the most likely text (recommended). Higher gives more varied and less reliable text.':
        '第一次解码的随机程度。\n'
        '0 = 总是选最可能的文字（推荐）。越高结果越多变、越不可靠。',
    'How much the temperature rises when a bad result is decoded again.\n'
    'Retries can rescue hard audio but cost time. Larger steps mean fewer retries. 0 = never retry.':
        '结果不好而重新解码时，温度每次提高多少。\n'
        '重试能挽救难辨的音频，但耗时。步长越大重试次数越少。0 = 从不重试。',
    'Limit for detecting repetitive output, which is then decoded again.\n'
    'whisper.cpp: higher retries more often. faster-whisper (compression ratio): lower retries more often.':
        '检测重复输出的阈值，超限的结果会重新解码。\n'
        'whisper.cpp：越高重试越多。faster-whisper（压缩比）：越低重试越多。',
    'Lowest confidence (average log probability) a result may have before it is decoded again.\n'
    'Closer to 0 is stricter: more retries, more time.':
        '结果可接受的最低置信度（平均对数概率），低于它会重新解码。\n'
        '越接近 0 越严格：重试更多，耗时更长。',
    'No-speech probability above which a low-confidence segment counts as silence.\n'
    'Lower discards more noise but may lose quiet speech.':
        '无语音概率超过此值且置信度低的分段按静音处理。\n'
        '调低能丢掉更多噪声，但可能丢失小声说话。',
    'How strongly longer or shorter results are preferred when candidates are compared.\n'
    'Higher values favour longer text. -1 = default.':
        '比较候选结果时对长短句的偏好程度。\n'
        '越高越偏向较长的文字。-1 = 默认。',
    'Latest time at which the first word of the audio may start.\n'
    'Too small can misplace speech after a silence.':
        '音频中第一个词最晚可以开始的时间。\n'
        '过小时，静音之后的语音位置可能出错。',
    'Stops the decoder from starting with a blank or ending at once.\n'
    'On (recommended): fewer empty results.':
        '禁止解码器以空白开头或一开始就结束。\n'
        '开启（推荐）：空结果更少。',
    'Blocks symbols that are not spoken words.\n'
    'On: no "*", music notes or brackets in the captions.':
        '屏蔽并非说话内容的符号。\n'
        '开启：字幕中不出现 “*”、音符或括号。',
    'How much audio the encoder, the heaviest part of the model, processes in each run.\n'
    'Smaller is cheaper but loses or invents words. "Fit to the audio" can be slower on GPUs.':
        '模型中最耗算力的编码器每次处理多长的音频。\n'
        '越小越省，但会漏词或编造词。“适应音频长度”在 GPU 上反而可能更慢。',
    'Encoder window length used with "Fixed size" (50 frames = 1 s).\n'
    'Smaller is faster and less accurate; it also caps the longest buffer.':
        '“固定大小”模式下的编码器窗口长度（50 帧 = 1 秒）。\n'
        '越小越快、越不准；最长缓冲也会随之受限。',
    'Estimates a time for every token (piece of a word).\n'
    'On: audio is trimmed next to the right words, at a small cost. Max segment length needs it.':
        '为每个 token（词的片段）估计时间。\n'
        '开启：能在正确的词旁边裁剪音频，开销很小。“最大分段长度”依赖此项。',
    'Minimum probability for a predicted token time to be used.\n'
    'Higher keeps only surer times, leaving more of them rough. Needs token timestamps.':
        '预测的 token 时间被采用所需的最低概率。\n'
        '越高只保留越可靠的时间，其余更粗略。需开启 Token 时间戳。',
    'Minimum summed probability of all time tokens for a predicted time to be used.\n'
    'Higher is stricter. Needs token timestamps.':
        '预测时间被采用所需的时间 token 概率总和下限。\n'
        '越高越严格。需开启 Token 时间戳。',
    'Forces each run to return one segment.\n'
    'On: the buffer has fewer places to be cut (see Streaming).':
        '强制每次运行只返回一个分段。\n'
        '开启：缓冲区可切分的位置变少（见“流式处理”）。',
    'Longest text of one segment, in characters.\n'
    'Shorter segments give more cut points. Needs token timestamps. 0 = no limit.':
        '单个分段最多包含的字符数。\n'
        '分段越短，可切分的位置越多。需开启 Token 时间戳。0 = 不限。',
    'Where segments are split when a max segment length is set.\n'
    'On: between words. Off: may split inside a word.':
        '设置了最大分段长度时，在哪里分段。\n'
        '开启：在词与词之间。关闭：可能从词中间分开。',
    'Most tokens one segment may contain.\n'
    'A low limit stops runaway output but may cut sentences. No effect with single segment. 0 = no limit.':
        '单个分段最多包含的 token 数。\n'
        '限制过低可阻止失控输出，但可能截断句子。开启单分段时无效。0 = 不限。',
    'A regular expression; matching tokens are never written.\n'
    'Useful to ban unwanted symbols. Empty = nothing banned.':
        '正则表达式；匹配到的 token 永远不会被输出。\n'
        '可用来禁止不想要的符号。留空 = 不禁止。',
    "Also passes your terms to faster-whisper's hotword input.\n"
    'May recognise the terms better but can insert them wrongly. Needs "Give the terms to Whisper".':
        '把术语同时传给 faster-whisper 的 hotwords 输入。\n'
        '术语可能认得更准，但也可能被错误插入。需开启“把术语交给 Whisper”。',
    'The method that decides when to run the model and when text becomes final.\n'
    'LocalAgreement: steady, runs often. VAD-chunked: cheapest, text after each sentence, needs a VAD. Sliding '
    'window: re-runs a window until it is full.':
        '决定何时运行模型、文字何时定稿的方法。\n'
        'LocalAgreement：稳定但运行频繁。按 VAD 分段：最省，每句说完才出字，需开启 VAD。滑动窗口：反复转写当前窗口直到装满。',
    'How many runs in a row must give the same text before it is final.\n'
    'Higher is steadier but final text comes later.':
        '连续多少次运行结果一致，文字才定稿。\n'
        '越大越稳定，定稿越晚。',
    'Amount of new speech collected before the model runs again.\n'
    'Shorter shows text sooner but uses more power.':
        '积累多少新语音后再次运行模型。\n'
        '越短出字越快，但更耗电。',
    'Shows the unfinished sentence in grey while it is being spoken.\n'
    'On: text appears earlier, at the cost of extra runs and power.':
        '说话过程中用灰色显示尚未说完的句子。\n'
        '开启：更早看到文字，但增加运行次数和耗电。',
    'Amount of new speech needed before the preview is refreshed.\n'
    'Shorter is more up to date but uses more power.':
        '积累多少新语音后刷新预览。\n'
        '越短越及时，但更耗电。',
    'Automatically waits longer between runs when the computer cannot keep up.\n'
    'On: text comes later, but the delay stops growing. VAD-chunked spaces out its previews.':
        '电脑跟不上时自动拉长两次运行的间隔。\n'
        '开启：出字变晚，但延迟不再越积越多。“按 VAD 分段”策略拉长的是预览间隔。',
    'How busy recognition may be before the step is lengthened: run time as a share of the step.\n'
    'Lower slows down earlier and saves power; higher keeps text quicker with less headroom.':
        '识别忙到什么程度才拉长间隔：单次耗时占运行间隔的比例。\n'
        '越低越早放慢、更省电；越高出字更快，但余量更小。',
    'Upper limit of the automatically lengthened step.\n'
    'Higher copes with slower computers but allows longer delays.':
        '自动拉长运行间隔的上限。\n'
        '越高越能适应慢速电脑，但延迟可能更长。',
    'Length of audio re-recognised by the sliding window before it becomes final.\n'
    'Longer gives more context and accuracy, but each run costs more and text is final later.':
        '滑动窗口定稿前反复识别的音频长度。\n'
        '越长上下文越多、越准，但每次运行更费时，定稿更晚。',
    'Audio carried from the end of one window into the next.\n'
    'Helps words at the edge be heard whole; their final text is not repeated.':
        '从上一个窗口末尾带到下一个窗口的音频。\n'
        '让边界上的词能被完整听到；已定稿的文字不会重复。',
    'Silence that marks the end of a sentence (T2).\n'
    'Shorter makes text final sooner but may split sentences.':
        '判定一句话结束的静音时长（T2）。\n'
        '越短定稿越快，但可能把句子切断。',
    'Lets long sentences end on shorter pauses.\n'
    'On: the required pause shrinks from T2 to the minimum as a sentence grows, avoiding very long ones.':
        '让长句用较短的停顿即可结束。\n'
        '开启：句子越长，所需停顿从 T2 缩短到最小值，避免句子过长。',
    'The shortest pause required, used for very long sentences.\n'
    'Lower breaks long speech sooner, possibly mid-sentence. Used with shorter pauses on.':
        '超长句子所需的最短停顿。\n'
        '越低越早断开长段讲话，但可能断在句中。需开启“长句用更短的停顿结束”。',
    'Sentence length at which the required pause starts to shrink.\n'
    'Lower splits sentences more readily. Used with shorter pauses on.':
        '句子达到多长时，所需停顿开始缩短。\n'
        '越低越容易分句。需开启“长句用更短的停顿结束”。',
    'Sentence length at which the shortest pause applies. Set it above the start value.\n'
    'Lower reaches the minimum sooner. Used with shorter pauses on.':
        '句子达到多长时使用最短停顿。应大于起始值。\n'
        '越低越早降到最小值。需开启“长句用更短的停顿结束”。',
    'Sound with no recognised words is discarded after this long (T1).\n'
    'Shorter wastes less work on noise but may drop slow or faint beginnings.':
        '识别不出任何文字的声音超过这么久就丢弃（T1）。\n'
        '越短在噪声上浪费的运算越少，但可能丢掉缓慢或微弱的开头。',
    'Most audio held before a forced cut (T3), made at a quiet point.\n'
    'Longer gives more context but slower runs.':
        '强制切分前最多积累的音频（T3），切点选在安静处。\n'
        '越长上下文越多，但单次运行越慢。',
    'How far back from the end to look for the quietest point at a forced cut.\n'
    'Longer finds better cut points but leaves more audio to recognise again.':
        '强制切分时，从末尾往回多长范围内寻找最安静处。\n'
        '越长越容易找到好切点，但需要重新识别的音频更多。',
    'Buffer length above which audio with final text is removed.\n'
    'Shorter keeps runs fast; longer keeps more context.':
        '缓冲超过此长度后，移除文字已定稿的音频。\n'
        '越短运行越快；越长保留的上下文越多。',
    'The kind of boundary where the buffer may be trimmed.\n'
    'Segment: trims more often, cheaper runs. Sentence: keeps more context.':
        '缓冲区可以在哪种边界处修剪。\n'
        '分段：修剪更频繁，运行更省。句子：保留更多上下文。',
    'Audio kept from just before speech is detected.\n'
    'Longer protects the first word but adds a little work.':
        '保留检测到语音之前的一小段音频。\n'
        '越长越能保住第一个词，但运算略增。',
    'Ends the sentence when the device sends no data for this long, as loopback does while nothing plays.\n'
    'Shorter makes text final sooner; too short may split speech.':
        '设备这么久没有数据时结束当前句子（无播放时 loopback 不送数据）。\n'
        '越短定稿越快；过短可能把讲话切断。',
    'What happens to unfinished text when you press Pause.\n'
    'On: it becomes final. Off: it is discarded.':
        '按下暂停时如何处理未定稿的文字。\n'
        '开启：直接定稿。关闭：丢弃。',
    'Characters after which a new caption line starts.\n'
    'Shorter gives more, shorter lines in captions and saved transcripts.':
        '字幕行达到多少个字符后换行。\n'
        '越短，字幕和保存的文稿中行越短、越多。',
    'Starts a new line after sentence-ending punctuation.\n'
    'Off: lines break only at pauses or the length limit.':
        '遇到句末标点后另起一行。\n'
        '关闭：只在停顿处或达到长度上限时换行。',
    'How speech is told apart from silence and noise. The model runs only when speech is heard.\n'
    'Silero and TEN are accurate; energy is nearly free but cruder; Off costs the most power.':
        '区分语音与静音、噪声的方法。只有听到语音时才运行识别模型。\n'
        'Silero 和 TEN 较准；能量法几乎零开销但较粗糙；关闭最耗电。',
    'A cheap loudness check that runs before Silero or TEN.\n'
    'On: saves power in quiet rooms but may miss very faint speech.':
        '在 Silero 或 TEN 之前先做一次廉价的音量检查。\n'
        '开启：安静环境下更省电，但可能漏掉很微弱的语音。',
    'Speech probability at which speech is taken to start.\n'
    'Higher ignores more noise but may miss quiet speech.':
        '语音概率达到多少时判定语音开始。\n'
        '越高越能忽略噪声，但可能漏掉小声说话。',
    'Speech probability below which it counts as silence; in between, the previous state holds.\n'
    'Higher ends speech sooner; lower rides over brief dips.':
        '语音概率低于此值判为静音；介于两个阈值之间时保持原状态。\n'
        '越高语音越早结束；越低越能跨过短暂的减弱。',
    'Shortest sound that can start a sentence.\n'
    'Higher ignores clicks and coughs but may miss very short words.':
        '能开启一个句子的最短声音时长。\n'
        '越高越能忽略咔哒声和咳嗽，但可能漏掉很短的词。',
    'The Silero speech detection model file (ggml-silero-*.bin).\n'
    'Empty = the one in the models folder.':
        'Silero 语音检测模型文件（ggml-silero-*.bin）。\n'
        '留空 = 使用模型文件夹中的文件。',
    'CPU threads used by Silero.\n'
    '1 is enough for this tiny model; more mostly wastes power.':
        'Silero 使用的 CPU 线程数。\n'
        '模型很小，1 个就够；更多基本只是费电。',
    'The TEN VAD library file: ten_vad.dll (Windows) or libten_vad.dylib (macOS).\n'
    'Empty = the one in the models folder.':
        'TEN VAD 库文件：ten_vad.dll（Windows）或 libten_vad.dylib（macOS）。\n'
        '留空 = 使用模型文件夹中的文件。',
    'Length of audio TEN VAD judges at a time.\n'
    '10 ms reacts more finely; 16 ms costs a little less.':
        'TEN VAD 每次判断的音频长度。\n'
        '10 毫秒反应更细；16 毫秒开销略低。',
    'Raises quiet audio for Silero or TEN only; recording and recognition are unaffected.\n'
    'On: catches distant or soft voices, which Silero otherwise misses below about -30 dBFS.':
        '仅为 Silero 或 TEN 放大小声音频；录音和识别不受影响。\n'
        '开启：能检测到较远或轻声的说话（否则低于约 -30 dBFS 时 Silero 会漏检）。',
    'Largest boost the automatic gain may apply.\n'
    'Higher catches quieter speech but also raises noise.':
        '自动增益最多可放大多少。\n'
        '越大越能听到小声语音，噪声也会被放大。',
    'Recent audio used by the energy detector to estimate background noise.\n'
    'Longer is steadier; shorter adapts faster to a changing room.':
        '能量检测用最近多长的音频估计背景噪声。\n'
        '越长越稳定；越短越快适应环境变化。',
    'Which percentile of recent loudness the energy detector takes as the noise floor.\n'
    'Higher assumes more noise, so detection is less sensitive.':
        '能量检测取最近音量的哪个百分位作为底噪。\n'
        '越高估计的噪声越大，检测越不灵敏。',
    'How far above the noise floor sound must be for the energy detector to call it speech.\n'
    'Higher ignores more noise but may miss soft speech.':
        '声音比底噪高出多少，能量检测才认为是语音。\n'
        '越大越能忽略噪声，但可能漏掉轻声说话。',
    'Absolute loudness below which the energy detector always reports silence.\n'
    'Higher (closer to 0) ignores more faint sound.':
        '低于此绝对音量时，能量检测一律判为静音。\n'
        '越高（越接近 0）忽略的微弱声音越多。',
    'The energy detector measures only 100-4000 Hz, where speech is.\n'
    'On: hum and hiss outside this range are ignored, at a little extra CPU.':
        '能量检测只测量语音所在的 100–4000 Hz。\n'
        '开启：忽略频段外的嗡嗡声和嘶嘶声，CPU 开销略增。',
    'Removes phrases Whisper tends to invent in silence or noise, such as "Thanks for watching".\n'
    'On: results matching the two lists below are dropped.':
        '清除 Whisper 在静音或噪声中常编造的话，例如“谢谢观看”。\n'
        '开启：丢弃与下面两个列表匹配的结果。',
    'Phrases that mark a result as invented, one per line.\n'
    'A whole run containing any of them is dropped, so avoid common words.':
        '标志着编造内容的短语，每行一个。\n'
        '包含任一短语的整段结果都会丢弃，请避免填常用词。',
    'Texts that are dropped only when they are the whole result, one per line.\n'
    'Safe for short phrases that may also occur inside real speech.':
        '仅当整段结果与之完全相同时才丢弃的文字，每行一个。\n'
        '适合那些也可能出现在正常讲话中的短语。',
    'How the phrase list is read.\n'
    'On: case-sensitive regular expressions. Off: plain text, any case.':
        '短语列表的匹配方式。\n'
        '开启：区分大小写的正则表达式。关闭：普通文本，不区分大小写。',
    'Removes segments that Whisper judges to be non-speech and is unsure about.\n'
    'On: less invented text; quiet speech may occasionally be lost.':
        '删除 Whisper 认为不是语音且没有把握的分段。\n'
        '开启：编造内容更少；偶尔可能丢失小声说话。',
    'No-speech probability a segment must exceed to be dropped.\n'
    'Higher drops fewer segments. The confidence limit below must also be met.':
        '分段被丢弃需超过的无语音概率。\n'
        '越高丢弃越少。还需同时满足下面的置信度条件。',
    'Confidence (average log probability) a segment must be under to be dropped.\n'
    'Closer to 0 drops more segments.':
        '分段被丢弃需低于的置信度（平均对数概率）。\n'
        '越接近 0 丢弃越多。',
    'Cuts loops where Whisper repeats a word or short phrase over and over.\n'
    'On: removes the runaway repeats and what follows them in that result.':
        '截掉 Whisper 把词或短语不断重复的循环。\n'
        '开启：删除失控的重复及该结果中其后的内容。',
    'Back-to-back repeats allowed before cutting.\n'
    'Lower cuts loops earlier but may trim deliberate repetition.':
        '截断前允许的连续重复次数。\n'
        '越小越早截断循环，但可能误删有意的重复。',
    'Drops results with more text than anyone could say in that time.\n'
    'On: removes a typical kind of invented text.':
        '丢弃在这段时间内根本说不完那么多文字的结果。\n'
        '开启：清除一类典型的编造内容。',
    'Speech rate limit; an English word or a Chinese character counts as one.\n'
    'Lower is stricter and may drop fast speakers.':
        '语速上限；一个英文单词或一个汉字算 1。\n'
        '越低越严格，可能误删语速快的讲话。',
    'Drops a new line consisting only of your terms.\n'
    'On: avoids terms "heard" in noise; a term said completely alone is also dropped.':
        '丢弃只由术语组成的新行。\n'
        '开启：避免在噪声中“听出”术语；单独说出的术语也会被丢弃。',
    'Removes Japanese kana from Chinese transcripts.\n'
    'On: hides a common noise error; turn off if Japanese words matter.':
        '从中文转写中删除日文假名。\n'
        '开启：去掉常见的噪声误识别；如需保留日语词请关闭。',
    'A named list of terms, e.g. one per course. Edit the terms below.\n'
    'Switching changes which words Whisper is primed with.':
        '一组有名字的术语列表，例如每门课一个。在下方编辑术语。\n'
        '切换后，提示给 Whisper 的词随之改变。',
    'Adds your terms to the prompt, the text Whisper reads before listening.\n'
    'On: terms are spelled correctly more often. Not used when translating.':
        '把术语加入提示词（Whisper 识别前先读到的文字）。\n'
        '开启：术语更容易写对。翻译时不使用。',
    'Adds recent captions to the prompt.\n'
    'On: more consistent wording and punctuation, but mistakes may repeat. Costs a little time.':
        '把最近的字幕加入提示词。\n'
        '开启：用词和标点更一致，但错误可能延续。略增耗时。',
    'Amount of recent text offered to the prompt.\n'
    'More gives more context, limited by the prompt size.':
        '提供给提示词的最近文字量。\n'
        '越多上下文越充分，受提示词长度限制。',
    'Longest prompt (terms plus recent text); Whisper reads at most 224 tokens.\n'
    'Larger gives more context but slightly slower runs. 0 = no prompt.':
        '提示词（术语加最近文字）的最大长度；Whisper 最多读取 224 个 token。\n'
        '越长上下文越多，运行略慢。0 = 不使用提示词。',
    'Share of the prompt that terms may fill.\n'
    'More fits more terms but leaves less for recent text. Terms at the end are left out first.':
        '术语在提示词中最多占用的长度。\n'
        '越大容纳术语越多，留给最近文字的越少。放不下时先舍弃末尾的术语。',
    'Folder where each session is saved in its own subfolder.\n'
    'Empty = Documents/LiveCaptions.':
        '保存会话的文件夹，每次会话单独建一个子文件夹。\n'
        '留空 = 文档/LiveCaptions。',
    'Records the captured audio (16 kHz mono).\n'
    'On: you can replay it later; uses disk space.':
        '录下采集到的音频（16 kHz 单声道）。\n'
        '开启：之后可以回听；会占用磁盘空间。',
    'File format of the recording.\n'
    'WAV is largest; FLAC is lossless and smaller; Opus is smallest. FLAC and Opus need the soundfile package.':
        '录音的文件格式。\n'
        'WAV 最大；FLAC 无损且较小；Opus 最小。FLAC 和 Opus 需要安装 soundfile。',
    'Saves the final captions as text files.\n'
    'Off: no transcript is kept on disk.':
        '把定稿的字幕保存为文本文件。\n'
        '关闭：磁盘上不保留文稿。',
    'Which transcript files are written; one per checked format.\n'
    'SRT and WebVTT are subtitles with times; text and Markdown are for reading; JSON lines is for programs.':
        '生成哪些文稿文件，每勾选一种生成一个。\n'
        'SRT 和 WebVTT 是带时间的字幕；文本和 Markdown 便于阅读；JSON lines 供程序读取。',
    'Name of each session folder: strftime date codes, plus {profile} for the terms profile.\n'
    'Only affects new sessions.':
        '会话文件夹的命名规则：strftime 时间代码，{profile} 表示术语配置名。\n'
        '只影响新的会话。',
    'How often recordings and transcripts are written to disk.\n'
    'Shorter loses less in a crash but wakes the disk more often.':
        '录音和文稿写入磁盘的间隔。\n'
        '越短崩溃时丢失越少，但磁盘唤醒更频繁。',
    'Where the captions are shown.\n'
    'On: at the bottom of this window. Off: in a separate floating window.':
        '字幕显示在哪里。\n'
        '开启：显示在本窗口下方。关闭：显示在单独的悬浮窗中。',
    'Colour set of the captions.\n'
    'Custom enables the four colour settings below.':
        '字幕的配色方案。\n'
        '选“自定义”后可设置下面四种颜色。',
    'Colour of final text.\n'
    'Used with custom colours only.':
        '定稿文字的颜色。\n'
        '仅在自定义配色时生效。',
    'Colour behind the captions.\n'
    'Used with custom colours only.':
        '字幕背景颜色。\n'
        '仅在自定义配色时生效。',
    'Colour of text that may still change.\n'
    'Used with custom colours only.':
        '仍可能变化的文字的颜色。\n'
        '仅在自定义配色时生效。',
    'How solid the caption background is.\n'
    '0 = fully transparent, 1 = solid.':
        '字幕背景的不透明程度。\n'
        '0 = 完全透明，1 = 不透明。',
    'How solid the caption text is.\n'
    'Lower lets what is behind show through but is harder to read.':
        '字幕文字的不透明程度。\n'
        '越低越能透出后面的内容，但更难阅读。',
    'Typeface of the captions.\n'
    'Empty = the system font.':
        '字幕使用的字体。\n'
        '留空 = 系统字体。',
    'Size of the caption text.\n'
    'Larger is easier to read but fits less text.':
        '字幕文字大小。\n'
        '越大越易读，但能显示的内容越少。',
    'Uses thicker letters.\n'
    'On: easier to read over busy backgrounds.':
        '使用粗体字。\n'
        '开启：在杂乱背景上更易读。',
    'Distance between lines, as a multiple of normal height.\n'
    'Larger is airier and shows less text in the same space.':
        '行间距，为正常行高的倍数。\n'
        '越大越疏朗，同样空间显示的内容越少。',
    'Number of lines the floating caption window is sized for.\n'
    'More shows more history but covers more of the screen.':
        '悬浮字幕窗按多少行来设定高度。\n'
        '越多能看到的历史越多，遮挡屏幕也越多。',
    'Horizontal position of the text.\n'
    'Left or centred.':
        '文字的水平对齐方式。\n'
        '左对齐或居中。',
    'Slants text that may still change.\n'
    'On: easier to tell unfinished from final text.':
        '把仍可能变化的文字显示为斜体。\n'
        '开启：更容易区分未定稿和已定稿文字。',
    'Keeps the floating caption window above other windows.\n'
    'Off: other windows can cover the captions.':
        '让悬浮字幕窗保持在其他窗口之上。\n'
        '关闭：其他窗口可能挡住字幕。',
    'Lets mouse clicks pass through the caption window to what is below.\n'
    'On: it cannot be dragged or resized. Turn off with the main window button, tray menu or hotkey.':
        '让鼠标点击穿过字幕窗，作用到下方内容上。\n'
        '开启：字幕窗无法拖动和缩放。用主窗口按钮、托盘菜单或快捷键关闭。',
    'Lines kept in the caption view for scrolling back with the mouse wheel.\n'
    'More uses a little more memory. Saved files always keep everything.':
        '字幕视图中保留、可用滚轮回看的行数。\n'
        '越多占用内存略多。保存的文件始终包含全部内容。',
    'Key combination that starts, pauses and resumes captions.\n'
    'Click the box and press the keys; clear it to disable.':
        '开始、暂停和继续字幕的组合键。\n'
        '点击输入框后按下组合键；清空即停用。',
    'Key combination that stops captions.\n'
    'Click the box and press the keys; clear it to disable.':
        '停止字幕的组合键。\n'
        '点击输入框后按下组合键；清空即停用。',
    'Key combination that turns click-through on or off.\n'
    'Click the box and press the keys; clear it to disable.':
        '开启或关闭点击穿透的组合键。\n'
        '点击输入框后按下组合键；清空即停用。',
    'Key combination that shows or hides the floating caption window.\n'
    'Click the box and press the keys; clear it to disable.':
        '显示或隐藏悬浮字幕窗的组合键。\n'
        '点击输入框后按下组合键；清空即停用。',
    'Serves the live captions as a read-only web page; programs can read /events and /transcript.txt.\n'
    'On: browsers on this computer can watch, and other devices if allowed below.':
        '把实时字幕发布为只读网页；其他程序可读取 /events 和 /transcript.txt。\n'
        '开启：本机浏览器可以查看；按下面设置允许后，其他设备也可以。',
    'Lets phones and computers on the same network open the page.\n'
    'On: others nearby can read your captions. Windows asks once for firewall permission.':
        '允许同一网络下的手机和电脑打开网页。\n'
        '开启：附近的人可能看到你的字幕。Windows 首次会请求防火墙权限。',
    'The number after the colon in the page address.\n'
    'Change it if another program already uses it.':
        '网页地址中冒号后面的端口号。\n'
        '如果已被其他程序占用，请更换。',
    'Requires an access code from other devices; the links below include it.\n'
    'Off: anyone on the network can read the captions. This computer never needs it.':
        '其他设备访问需要访问码；下面的链接已包含它。\n'
        '关闭：网络内任何人都能看到字幕。本机访问从不需要。',
    'Also shows the grey unfinished text on the page.\n'
    'Off: only final text, which updates later but never changes.':
        '网页上同时显示灰色的未定稿文字。\n'
        '关闭：只显示定稿文字，更新较晚但不会再变。',
    'Shortest time between updates of the grey text on the page.\n'
    'Longer sends less data but the page lags more.':
        '网页上灰色文字两次更新的最短间隔。\n'
        '越长传输数据越少，网页显示越滞后。',
    'The strip with the waveform and resource readings above the buttons.\n'
    'Off: hides it and also disables the silent-input warning.':
        '按钮上方显示音波和资源读数的监控条。\n'
        '关闭：隐藏监控条，同时停用输入静音提醒。',
    'A moving graph of the captured audio: grey before inference has covered it, then blue.\n'
    'Off: saves a little drawing work.':
        '采集音频的动态波形：推理处理前为灰色，处理后变蓝。\n'
        '关闭：略微减少绘图开销。',
    'A green line under the waveform where speech was detected.\n'
    'Useful for tuning the speech detection settings.':
        '在波形下方用绿线标出检测到语音的位置。\n'
        '调整语音检测设置时很有用。',
    'Memory used by this app.\n'
    'Display only.':
        '本程序占用的内存。\n'
        '仅影响显示。',
    'Processor use of this app.\n'
    'Display only.':
        '本程序的 CPU 占用。\n'
        '仅影响显示。',
    'GPU use of this app (Windows only).\n'
    'Off: also skips reading it.':
        '本程序的 GPU 占用（仅 Windows）。\n'
        '关闭：同时不再读取该数据。',
    'Share of time spent recognising speech.\n'
    'Near 100 % means the computer is barely keeping up. Display only.':
        '花在语音识别上的时间比例。\n'
        '接近 100% 表示电脑快跟不上了。仅影响显示。',
    'Real-time factor: seconds of processing per second of audio.\n'
    'Below 1 keeps up. Display only.':
        '实时率：处理每秒音频所需的秒数。\n'
        '低于 1 才跟得上。仅影响显示。',
    'Battery charge and whether the laptop is plugged in.\n'
    'Display only.':
        '电池电量以及是否接通电源。\n'
        '仅影响显示。',
    'Seconds of audio the waveform spans.\n'
    'Longer shows more history in less detail.':
        '波形显示多少秒的音频。\n'
        '越长看到的历史越多，细节越少。',
    'How many times per second the waveform is redrawn.\n'
    'Higher is smoother but uses more CPU.':
        '波形每秒重绘次数。\n'
        '越高越流畅，CPU 开销越大。',
    'How often the readings are updated.\n'
    'Shorter is more current but costs a little more.':
        '读数更新的间隔。\n'
        '越短越及时，开销略增。',
    'How CPU use is counted.\n'
    'Off: 100 % = all cores busy. On: 100 % = one core, so it can exceed 100 %.':
        'CPU 占用的计算方式。\n'
        '关闭：100% = 所有核心满载。开启：100% = 一个核心，因此可超过 100%。',
    'Shows a warning when the input has been silent this long.\n'
    'Helps notice a muted or wrong device. 0 = never.':
        '输入持续静音这么久时给出提醒。\n'
        '便于发现静音或选错的设备。0 = 从不。',
    'Language of menus and settings.\n'
    'Does not change the recognition language (see Recognition).':
        '菜单和设置的显示语言。\n'
        '不影响识别语言（见“识别”页）。',
    'Starts with only the tray icon.\n'
    'On: the main window stays hidden at startup.':
        '启动时只显示托盘图标。\n'
        '开启：启动时不弹出主窗口。',
    'Lets other programs use the processor first.\n'
    'On: the computer stays responsive but captions may lag under load. On macOS, restart to undo.':
        '让其他程序优先使用处理器。\n'
        '开启：电脑保持流畅，但负载高时字幕可能延迟。macOS 上需重启程序才能恢复。',
    'Windows 11 runs the app on efficient cores at low clock speed.\n'
    'On: saves power but recognition is slower; check that captions keep up.':
        '让 Windows 11 在能效核心上以低频运行本程序。\n'
        '开启：省电，但识别变慢；请确认字幕能跟上。',
    'Detail of messages from the native library: 1 debug, 2 info, 3 warnings, 4 errors, 5 silent.\n'
    'Lower prints more, useful for troubleshooting.':
        '原生库输出信息的详细程度：1 调试，2 信息，3 警告，4 错误，5 静默。\n'
        '数值越小输出越多，便于排查问题。',
    # Tooltips of the translation settings.
    'The translation model: a GGUF file (llama.cpp: TranslateGemma, Qwen3) or a CTranslate2 folder (NLLB-200, Opus-MT).\n'
    'Larger models translate better but are slower and use more memory. Translation is turned on in the Translation page.':
        '翻译模型：GGUF 文件（llama.cpp：TranslateGemma、Qwen3）或 CTranslate2 文件夹（NLLB-200、Opus-MT）。\n'
        '模型越大翻译越好，但越慢、占用内存越多。翻译在“翻译”页开启。',
    'Colour of the translated lines.\n'
    'Used with custom colours only.':
        '译文行的颜色。\n'
        '仅在自定义配色时生效。',
    'How the captions show the translation while it is on (Translation page).\n'
    'Line by line keeps each translation under its original; two columns or panes keep them apart.':
        '开启翻译（“翻译”页）时字幕如何显示译文。\n'
        '逐行显示时译文紧跟在原文下方；左右两栏或上下两栏则把两者分开。',
    'Size of the translated text, relative to the font size.\n'
    'Smaller keeps the original in front; larger makes the translation easier to read.':
        '译文的字号，相对于字幕字号。\n'
        '越小越突出原文；越大译文越容易阅读。',
    'What the page shows first while translation is on.\n'
    'Each viewer can still switch the layout on the page.':
        '开启翻译时网页默认的显示方式。\n'
        '观看者仍可在网页上自己切换。',
    'Translates each finished line after recognition; the captions never wait for it.\n'
    'On: needs a translation model (Model page) and costs extra power and memory.':
        '识别完成后逐行翻译已定稿的字幕；字幕本身不会等待翻译。\n'
        '开启：需要翻译模型（“模型”页），并额外耗电、占用内存。',
    'The language of the translation.\n'
    'Lines already in this language stay as they are.':
        '译文的语言。\n'
        '本来就是这种语言的行保持原样。',
    'The processor that runs the translation model.\n'
    'GPU is usually faster. CTranslate2 models (NLLB, Opus-MT) use only NVIDIA GPUs, otherwise the CPU.':
        '运行翻译模型的处理器。\n'
        'GPU 通常更快。CTranslate2 模型（NLLB、Opus-MT）只能用 NVIDIA GPU，否则用 CPU。',
    'Which graphics card runs the translation model when the device is GPU.\n'
    'Discrete cards are usually faster; integrated ones usually use less power.':
        '设备选 GPU 时，用哪一块显卡运行翻译模型。\n'
        '独立显卡通常更快；集成显卡通常更省电。',
    'Number of CPU threads used for translation.\n'
    'More finishes sooner but wakes more cores. Never more than the logical cores are used.':
        '翻译使用的 CPU 线程数。\n'
        '越多算得越快，但会唤醒更多核心。实际不会超过逻辑核心数。',
    'Shows a grey preview translation of the line being spoken, replaced when the line is finished.\n'
    'On: the translation appears earlier, at the cost of one more translation per interval.':
        '正在说的这一行先显示灰色的预览译文，这一行结束后被正式译文替换。\n'
        '开启：译文出现得更早，代价是每个间隔多翻译一次。',
    'Extra instructions for chat models such as Qwen3, e.g. "Use a formal style."\n'
    'TranslateGemma, NLLB and Opus-MT take none.':
        '给 Qwen3 等对话模型的附加提示词，例如“使用正式的语气”。\n'
        'TranslateGemma、NLLB 和 Opus-MT 不接受提示词。',
    'Gives the terms of the Terms page to chat models such as Qwen3.\n'
    'On: terms are translated more consistently; a long list makes each line a little slower.':
        '把“术语”页的术语交给 Qwen3 等对话模型。\n'
        '开启：术语翻译更一致；术语很多时每行会稍慢。',
    'Shortest time between preview translations of the unfinished line.\n'
    'Shorter is more up to date but uses more power.':
        '未定稿的行两次预览翻译之间的最短间隔。\n'
        '越短越及时，但更耗电。',
    'Earlier lines, with their translations, that chat models see as context.\n'
    'More keeps names and terms consistent but makes each line slower.':
        '对话模型作为上下文看到的前几行及其译文。\n'
        '越多人名和术语越前后一致，但每行越慢。',
    'Number of candidate translations a CTranslate2 model keeps while writing.\n'
    '1 = fastest (greedy). Larger beams are slower and a little more accurate.':
        'CTranslate2 模型翻译时同时保留的候选译文数。\n'
        '1 = 最快（贪心解码）。越大越慢，准确率略有提高。',
    'Most tokens a llama.cpp model holds at once: instructions, earlier lines and the translation.\n'
    'Larger fits more context but uses more memory.':
        'llama.cpp 模型一次最多容纳的 token 数：提示词、前几行和译文。\n'
        '越大能放下越多上下文，但占用内存越多。',
    'Makes a llama.cpp translation wait between tokens while Whisper runs.\n'
    'On: translation never delays the captions themselves. Off: translations may come sooner.':
        'Whisper 运行时，让 llama.cpp 翻译在两个 token 之间等待。\n'
        '开启：翻译不会拖慢字幕本身。关闭：译文可能出现得更早。',
}
