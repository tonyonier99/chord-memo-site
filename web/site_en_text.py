"""英文版的字（2026-12-21 草稿，等站長定）。

用詞照 docs/69 用語表；跟 App 同一句的英文從 native/ChordMaster/Localizable.xcstrings 抄（標「App」），
其餘是網站自己的句子，照中文站逐句翻（標「網站」）。價格與數字照中文站，不改。
CATALOG 的左邊是中文頁上「整段」的字，中文站改字後這裡沒跟上，產生器會停下並列出沒翻到的那句。
"""

EN_APP_NAME = "Hum & Chords"  # docs/69 用語表
EN_PRO_NAME = "Hum & Chords Pro"  # App
EN_TAGLINE = "A guitar chord memo for writing songs"  # 網站（中文 TAGLINE）

# 頁首頁尾：(key, 字, 連結)；英文版沒有範本、創作者頁（見 docs/68 第 8 節末）
EN_CHROME = {
    "nav": [("features", "Features", "features/"), ("pricing", "Pricing", "pricing/"), ("support", "Support", "support/")],
    "foot": [("Privacy Policy", "privacy/"), ("Terms of Use", "terms/"), ("Support", "support/")],  # App 付費頁三個連結
    "menu": "Main menu",
    "footer": "Footer",
    "cta": "Download",
}

EN_SOUND_TOGGLE = [('aria-label="聲音"', 'aria-label="Sound"'), ('title="聲音開關"', 'title="Sound on/off"')]
EN_SOUND_JS = [("'聲音：開'", "'Sound: On'"), ("'聲音：關'", "'Sound: Off'")]

# 首屏「試試你的按法」（site_home_style.HOME_JS）
EN_HERO_JS = [
    ("'也像 ' + names.slice(1).map(A.esc).join('、')", "'Also like ' + names.slice(1).map(A.esc).join(', ')"),
    ("'認不出名字，換個按法試試'", "'Can’t name this one. Try another fingering.'"),
    ("'<small>看起來像</small>", "'<small>Looks Like</small>"),  # App
    ("'自訂「' + c + '」的按法'", "'Custom Fingering for “' + c + '”'"),  # App
]
# 指板格子的讀屏文字（site_app_js.A.fretLabel，首屏指板也用）
EN_APP_JS = [
    ("label + ' 弦 ' + (f === -1 ? '悶弦' : f === 0 ? '空弦' : '第 ' + f + ' 品')",
     "label + ' string, ' + (f === -1 ? 'muted' : f === 0 ? 'open' : 'fret ' + f)"),
    ("'全部 ' + takes.length", "'All ' + takes.length"), ("'最愛 ' + favs", "'Favorites ' + favs"),  # App
    ("'這裡的錄音（' + takes.length + '）'", "'Recordings (' + takes.length + ')'"),  # App
    ("(on ? '停止 ' : '播放 ')", "(on ? 'Stop ' : 'Play ')"), ('aria-label="繼續編曲"', 'aria-label="Continue Arranging"'),  # App
    ('aria-label="最愛">', 'aria-label="Favorites">'), ("· 預備拍 1 小節'", "· One-Bar Count-In'"),
    ("'點麥克風開始錄'", "'Tap the mic to start'"), ("status.textContent = '錄音中…自彈自唱或哼旋律'", "status.textContent = 'Recording… play, sing, or hum'"),
    ("'音檔載入失敗，請重新整理'", "'Couldn’t load the audio. Please refresh.'"),
]
# 首頁每張卡（site_one.js）
EN_ONE_JS = [
    ("on ? '停止' : '播放'", "on ? 'Stop' : 'Play'"), ("m.textContent.trim() === '停止'", "m.textContent.trim() === 'Stop'"),
    ("'載入中…'", "'Loading…'"), ("'四軌都關掉了'", "'All four tracks are off'"), ("'四軌疊在一起了'", "'All four tracks, stacked'"), ("names.join('＋')", "names.join(' + ')"),
    ("'按一軌打開'", "'Tap a track to turn it on'"), ("'還有 ' + left + ' 軌可以疊上去'", "left + (left === 1 ? ' more track to add' : ' more tracks to add')"),
    ("'再按一次可以關掉那一軌'", "'Tap a track again to turn it off'"), ("'聲音沒載到，再按一次試試'", "'Couldn’t load the sound. Tap again.'"),
    ("done ? '復原' : '一鍵混音'", "done ? 'Undo' : 'Mix in One Tap'"), ("done ? '四軌都調好了' : '剛錄完的音量'", "done ? 'All four tracks are set' : 'Just recorded'"),
    ("done ? '推桿還是可以自己拉' : '按右邊那顆，一次調好'", "done ? 'You can still move the faders yourself' : 'Tap once to set every track'"),
    ("name + ' 音箱'", "name + ' amp'"), ("on ? '換一顆踏板，或左右換音箱' : '按播放，或直接踩一顆'", "on ? 'Try another pedal, or switch amps' : 'Press play, or step on a pedal'"),
    ("'也像 ' + got.slice(1).join('、')", "'Also like ' + got.slice(1).join(', ')"), ("'六條弦都悶住了，點一格試試'", "'All six strings are muted. Tap a fret.'"),
    ("'認不出名字，照樣能存進這首歌'", "'Can’t name this one, but you can still save it'"),
    ("LABEL[s] + ' 弦：' + (f < 0 ? '悶弦' : f === 0 ? '空弦' : '按第 ' + f + ' 格')", "LABEL[s] + ' string: ' + (f < 0 ? 'muted' : f === 0 ? 'open' : 'fret ' + f)"),
    ("base + '–' + (base + WINDOW - 1) + ' 格'", "'Frets ' + base + '–' + (base + WINDOW - 1)"), ("chordNames(f)[0] || '自訂'", "chordNames(f)[0] || 'Custom'"),
]
# 伴奏、彈唱兩段（site_next.js）；草稿
EN_NEXT_JS = [
    ("on ? '吉他＋' + style().textContent + '伴奏' : '只有一把吉他'", "on ? 'Guitar + ' + style().textContent + ' backing' : 'Just a guitar'"),
    ("on ? '換一種打法聽聽看' : '按下面那一列，加入伴奏'", "on ? 'Try another beat' : 'Tap the row below to add the backing'"),
]
EN_TAKE = "Preview"  # 錄音那支手機的錄音名（中文：試聽片段）
EN_DATA_NAMES = {"吉他": "Guitar", "貝斯": "Bass", "鼓": "Drums", "其他": "Other"}
# 編曲四軌、和弦譜（site_home_steps_js.STEPS_JS）
EN_STEPS_JS = [
    ("'播放'", "'Play'"), ("'載入中…'", "'Loading…'"), ("'載入中，再按取消'", "'Loading. Tap again to cancel.'"),
    ("'停止'", "'Stop'"), ("' 的按法（低音弦 → 高音弦）</p>", "' fingering (low string → high string)</p>"),
]
# 節拍器卡（site_tool_cards.TOOL_CARDS_JS）
EN_TOOL_CARDS_JS = [("'播放'", "'Play'"), ("'停止'", "'Stop'")]

# 頁面標題與描述（<title>、<meta description>）
EN_PAGES = {
    "home": ("Hum & Chords", "Save your ideas in any form, and note down the unique chords that belong to each song."),
    "features": ("Features", "A guitar chord memo for writing songs: ideas, recording, arranging, chords, and Hum & Chords Pro."),
    "pricing": ("Pricing", "Hum & Chords Pro comes in three plans: monthly subscription, yearly subscription, and one-time purchase."),
    "download": ("Download", EN_TAGLINE),
}

_CHROME_TEXT = {
    "和弦備忘錄": EN_APP_NAME,
    "和弦備忘錄 Pro": EN_PRO_NAME,
    "寫歌用的吉他和弦備忘錄": EN_TAGLINE,
    "下載 App": "Download",
    "看功能": "See Features",
    "價格": "Pricing",  # App 沒有這一句；網站
    "功能": "Features",
}

_SHARED = {
    "加一則靈感": "Add an Idea",  # App
    "一句歌詞、一段哼唱、一張照片、一筆塗鴉，先丟進來，不用想怎麼整理。":
        "A lyric, a hum, a photo, a sketch. Drop it in first and sort it out later.",
    "立刻錄音": "Record Now",  # App
    "按一下就開始錄。鎖住螢幕、切到別的 App，錄音都不會斷。":
        "Tap once to start recording. Lock the screen or switch to another app, and the recording keeps going.",
    "錄音只存在你的手機和你自己的 iCloud": "Recordings are stored only on your phone and in your own iCloud",
    "多軌疊錄，一層一層編出來": "Multitrack Overdubs, Built Up Layer by Layer",
    "主錄音是編曲的第一軌。錄好之後回到這裡，就能一軌一軌疊上去。":
        "The Main Recording is the first track of your arrangement. Come back here after recording to add tracks one by one.",
    "和弦、歌詞，完整記在一起": "Chords and Lyrics, All in One Place",
    "點小節填和弦，主歌副歌一段一段排好，整份譜一眼看完。":
        "Tap a bar to add a chord, lay out the verses and choruses section by section, and see the whole chart at a glance.",
    "聲音": "Voice",  # App
    "哼一段或加一段聲音": "Hum something or add a sound",
    "文字": "Text",  # App
    "寫一句話": "Write a Line",  # App
    "照片": "Photo",  # App
    "拍一張畫面": "Snap a photo",
    "塗鴉": "Sketch",  # App
    "畫一筆": "Draw a few lines",
    "和弦": "Chords",  # App 分頁名
    "分享整份譜": "Share Full Chart",
    "整份譜存成一張圖片分享。": "Save the whole chart as one image to share.",
    "調音器": "Tuner",  # App
    "彈一下就知道準不準。只聽、不錄、不上傳。": "Play a note to see if you’re in tune. It only listens. Nothing is recorded or uploaded.",
    "節拍器": "Metronome",  # App
    "錄音時跟著歌的速度打拍子，先響 1 小節預備拍": "Clicks at the song’s tempo while you record, with a one-bar count-in first",  # App
    "和弦譜": "Chord Chart",  # 用語表
}

_HOME = {
    # 首屏
    "用各種方式保存你的靈感": "Save your ideas in any form",
    "記下專屬這首歌的獨特和弦": "and keep the chords unique to each song",
    "想到就先錄，再一軌一軌疊成一首歌。": "Record it the moment it comes to you, then stack it track by track into a song.",
    "彈一下": "Play Chord", "試試這幾個按法": "Try these fingerings",
    "點弦換按法，馬上看到這是什麼和弦。": "Tap the strings to change the fingering and see the chord name right away.",
    "指板": "Fretboard", "往低把位": "Lower Position", "往高把位": "Higher Position",  # App
    "播放": "Play", "看起來像": "Looks Like",  # App
    # 疊錄
    "多軌疊錄": "Multitrack Overdubs,", "一層一層編出來": "Built Up Layer by Layer",
    "先錄好一軌，貝斯和鼓再慢慢疊上去。": "Record one track first, then add bass and drums when you’re ready.",
    "還有 3 軌可以疊上去": "3 more tracks to add",
    "示範歌是在電腦上完成的，拆成四軌給你試聽。": "The demo song was produced on a computer and split into four tracks for you to try.",
    "吉他": "Guitar", "貝斯": "Bass", "鼓": "Drums", "其他": "Other",  # App
    # 靈感
    "隨時捕捉靈感": "Capture Ideas Anytime", "文字、聲音、塗鴉、相片，": "Text, voice, sketches, and photos,", "都收在同一首歌裡。": "all kept in the same song.",
    "相片": "Photo", "畫一筆": "Draw something", "清除": "Clear", "想到哪一句，先打在這裡": "Type the line before it slips away", "塗鴉板": "Sketch pad", "地上的兩顆效果器踏板": "Two effects pedals on the floor",
    # 和弦譜
    "和弦、歌詞": "Chords and Lyrics,", "完整記在一起": "All in One Place", "找到好聽的按法，也能寫進譜裡。": "Found a fingering you like? Put it right on the chart.",
    "E 小調 · 81 BPM · 4/4": "E minor · 81 BPM · 4/4", "點一格看怎麼按": "Tap a bar to see the fingering",
    "第 1 行歌詞": "Lyrics, line 1", "第 2 行歌詞": "Lyrics, line 2", "在這裡寫下第一句歌詞": "Write your first line here", "歌詞": "Lyrics", "試聽這個按法": "Play this fingering",
    # 錄音
    "錄下來馬上聽": "Record It, Hear It Right Away", "按一下就開始錄": "One tap and you’re recording",
    "鎖住螢幕也不會斷": "Keeps going with the screen locked", "切到別的 App，錄音照樣繼續": "Switch to another app and it’s still recording",
    "節拍器先數一小節": "One bar of count-in", "準備好再開始彈": "Time to get your hands ready",
    "錄音室處理": "Studio Processing", "冷氣聲、太刺的齒音、忽大忽小的音量，一起整理好": "Cleans up room noise, harsh sibilance, and uneven volume together",
    "只存在你這裡": "Stays with you", "你的手機，和你自己的 iCloud": "On your phone and in your own iCloud",
    # 混音
    "一鍵完成": "Mix and Master", "混音與母帶": "in One Tap", "專業成品只需要動動手指": "A polished track without leaving your phone",
    "剛錄完的音量": "Just recorded", "按右邊那顆，一次調好": "Tap once to set every track", "一鍵混音": "Mix in One Tap",
    "關掉鼓": "Mute Drums", "只聽鼓": "Solo Drums", "關掉貝斯": "Mute Bass", "只聽貝斯": "Solo Bass", "關掉吉他": "Mute Guitar", "只聽吉他": "Solo Guitar",
    "關掉其他": "Mute Other", "只聽其他": "Solo Other", "吉他的音量": "Guitar volume", "貝斯的音量": "Bass volume", "鼓的音量": "Drums volume", "其他的音量": "Other volume",
    # 踏板與音箱
    "五十二種踏板": "52 Pedals.", "要哪顆就踩哪顆": "Step on Any of Them.", "接上錄音介面、戴好耳機，半夜也能把音箱開大。": "Plug in an audio interface, put on headphones, and turn the amp up at midnight.",
    "踩一顆踏板": "Step on a pedal", "上一台音箱": "Previous amp", "下一台音箱": "Next amp", "踏板種類": "Pedal types",
    "15 台音箱": "15 amps", "電吉他十台，貝斯五台": "Ten for electric guitar, five for bass", "52 種踏板": "52 pedals", "電吉他、貝斯和木吉他加起來": "Across electric, bass, and acoustic",
    "12 個音色免費": "12 tones free", "自己換器材、轉旋鈕要 Pro": "Swapping gear and turning knobs is Pro",
    # 工具
    "寫歌時": "Handy Tools", "順手的工具": "for Songwriting", "調音器和節拍器都在裡面": "The tuner and metronome are built in",
    "錄音時跟著歌的速度打拍子，先響 1\xa0小節預備拍": "Clicks at the song’s tempo while you record, with a one-bar count-in first",  # App
    "點弦聽參考音（A4 = 440 Hz）": "Tap a string to hear a reference tone (A4 = 440 Hz)",
    # 免費版與 Pro
    "先免費寫 6 首，不夠用再買 Pro": "Write 6 songs for free. Get Pro when you need more.",
    "寫 6 首歌": "Write 6 songs", "錄音和靈感不限": "Unlimited recordings and ideas", "每首歌疊 2 軌": "2 tracks per song", "和弦譜、調音器、節拍器": "Chord charts, tuner, and metronome",
    "12 個吉他和貝斯音色": "12 guitar and bass tones", "把整首歌傳給別人聽": "Share the whole song with anyone",
    "歌不限首數": "Unlimited songs", "每首歌疊 6 軌": "6 tracks per song", "一鍵混音和母帶": "One-tap mixing and mastering", "錄音室處理，把手機錄音整理乾淨": "Studio Processing to clean up phone recordings",
    "自己換音箱、轉旋鈕、踩踏板": "Swap amps, turn knobs, and step on pedals", "每一軌分開匯出，帶回電腦做": "Export every track separately to finish on a computer",
    "看完整對照表": "See the full comparison",
    # 常見問題
    "常見問題": "Questions",
    "團員也要裝 App 嗎？": "Do my bandmates need the app?", "不用，傳出去的是一般音檔跟和弦譜圖片，在 LINE 點開就能聽、能看。": "No. You send a regular audio file and an image of the chart, so they can open both right in the chat.",
    "手機裡一堆語音備忘錄，搬得過來嗎？": "Can I bring over my voice memos?", "搬得過來。先在語音備忘錄把錄音存到「檔案」，再從和弦備忘錄匯入就好。": "Yes. Save the recording to Files from Voice Memos, then import it in Hum & Chords.",
    "我不彈吉他，用得到嗎？": "What if I don’t play guitar?", "錄音、疊軌、寫歌詞跟和弦都不需要吉他，和弦譜也能用鋼琴的聲音彈給你聽。": "Recording, stacking tracks, and writing lyrics and chords all work without a guitar, and the chart can play back with a piano sound.",
    "鼓從哪裡來？": "Where do the drums come from?", "節拍器裡有鼓可以跟著彈，要放進歌裡的話，現在得自己錄或匯入音檔。": "The metronome has drum grooves to play along with. To put drums in a song, you record them yourself or import an audio file for now.",
    "電吉他怎麼接手機？": "How do I connect an electric guitar?",
    "吉他插進錄音介面，再用 USB-C 線接到 iPhone 15 以後的機型，比較舊的 iPhone 要多一個 Lightning 轉接頭。彈的時候記得戴耳機。":
        "Plug the guitar into an audio interface, then connect it with a USB-C cable to iPhone 15 or later. Older iPhones need a Lightning adapter. Wear headphones while you play.",
    "Pro 到期之後，歌會不見嗎？": "Do I lose my songs when Pro expires?",
    "歌都還在，也都能播。最近動過的 6 首可以繼續改，其他的要等續訂才能再改。": "No. Every song stays and still plays. You can keep editing the 6 you worked on most recently, and the rest unlock again when you renew.",
    "下一段旋律，先錄下來": "Record the Next Melody First", "在 App Store 下載": "Download on the App Store",
}
# 首頁錄音那支手機（App 畫面的重畫）
CATALOG_PHONE = {
    "點麥克風開始錄": "Tap the mic to start", "還沒有最愛的錄音，點星星加入。": "No favorite recordings yet. Tap a star to add one.",  # App
    "關": "Off", "3 秒": "3 sec", "5 秒": "5 sec", "10 秒": "10 sec", "靈感": "Ideas", "錄音": "Recording", "編曲": "Arrange", "和弦": "Chords", "更多": "More",  # App
    "開錄倒數": "Recording Countdown", "節拍器": "Metronome",  # App
}

_PRO = {
    "免費版與 和弦備忘錄 Pro": "Free vs. Hum & Chords Pro",
    "和弦備忘錄 Pro 提供月訂閱、年訂閱與一次買斷三種方案。":
        "Hum & Chords Pro comes in three plans: monthly subscription, yearly subscription, and one-time purchase.",
    "編曲軌數": "Tracks",
    "歌曲": "Songs",
    "每首歌的編曲": "Arrangements per Song",
    "免費版": "Free",  # App
    "Pro": "Pro",
    "2 軌": "2", "6 軌": "6", "6 首": "6", "不限": "Unlimited", "1 份": "1", "多份": "Multiple",
    "月訂": "Monthly", "年訂": "Yearly", "永久版": "Lifetime",  # App
    "價格以 App Store 顯示的當地幣別為準。": "Prices are shown in your local currency on the App Store.",
    "和弦備忘錄 Pro 月訂": "Hum & Chords Pro Monthly",  # App 商品名
    "和弦備忘錄 Pro 年訂": "Hum & Chords Pro Yearly",
    "和弦備忘錄 Pro 永久版": "Hum & Chords Pro Lifetime",
    "比月訂省 3 個月": "Save 3 months vs. Monthly",  # App
    "不到兩年的月費": "Less than two years of Monthly",  # App
    "免費版可以完成一張 EP：建立並編輯 6 首作品。": "Free lets you finish an EP: create and edit 6 songs.",
    "免費版與 Pro 對照": "Free vs. Pro",
    # 對照表（site_compare.COMPARE）
    "6 首（沒改過的範例歌不算）": "6 songs (untouched sample songs don’t count)",
    "靈感匣": "Idea Inbox",  # App
    "2 軌（原始錄音＋1 軌）": "2 tracks (Original + 1 track)",
    "6 軌（原始錄音＋5 軌）": "6 tracks (Original + 5 tracks)",
    "保留 1 份": "Keep 1",
    "可保留不同錄音的編曲": "Keep arrangements for different recordings",
    "效果器": "Effects",  # 用語表
    "所有預設風格、效果強度、音量、Pan": "All preset styles, effect amount, volume, pan",
    "再加上單獨調整 Noise Gate、EQ、Compressor、Overdrive、Delay、Reverb 與專業模式，整首 Limiter 自己決定":
        "Plus individual control of Noise Gate, EQ, Compressor, Overdrive, Delay, Reverb, and Pro Mode, "
        "and you decide on the Limiter for the whole song",
    "吉他／貝斯": "Guitar/Bass",  # App
    "十二個現成音色、監聽、錄音延遲": "Twelve tones, monitoring, and recording latency",
    "再加上換音箱、轉旋鈕、移動麥克風、存自己的音色": "Plus changing amps, turning the knobs, moving the mic, and saving your own tones",
    "錄音室處理": "Studio Processing",  # App
    "音量對齊": "Loudness matching",
    "再加上降噪、音色修正、去齒音": "Plus noise reduction, tone correction, and de-essing",
    "智慧混音": "Smart Mix",  # 用語表
    "一鍵擺好整首混音": "Set up the whole mix in one tap",
    "母帶": "Mastering",  # 用語表
    "母帶處理、整體音色、黏合壓縮": "Mastering, Tone, glue compression",
    "分享混音": "Share Mix",  # App
    "可以（m4a）": "Yes (m4a)",
    "m4a 或 WAV": "m4a or WAV",
    "和弦譜圖片": "Chord Chart Image",
    "可以": "Yes",
    "匯出分軌": "Export Stems",  # App
    "每軌一個 WAV，打包成 ZIP": "One WAV per track, packaged as a ZIP",  # App
    "整首歌的副本": "Copy of a Whole Song",
    "可以收、可以匯入（算進 6 首）": "Receive and import (counts toward the 6 songs)",
    "也能傳送給別人": "Also send to others",
    "循環播放一段": "Loop a Section",
    "智慧回訪": "Smart Revisit",  # 用語表
    "每週挑一首還沒完成的歌，提醒你回來聽": "Each week, picks an unfinished song and reminds you to come back and listen",
}

_FEATURES = {
    "跳到功能": "Jump to section",
    "靈感": "Ideas",  # App 分頁名
    "任何靈感": "Capture", "都能記錄": "Any Idea",
    "回來聽聽你的歌（Pro）": "Smart Revisit (Pro)",
    "每週挑一首還沒完成的歌，提醒你回來聽。": "Each week, picks an unfinished song and reminds you to come back and listen.",
    "靈感不限數量，想到就存，之後再挑來寫成歌。": "No limit on ideas. Save them as they come, then pick some to turn into songs later.",
    "彈出獨特和弦": "Play Unique Chords,", "也存得起來": "and Save Them",
    "按出你自己的按法，它會幫你認出這是什麼和弦。": "Play your own fingering, and it figures out which chord it is.",
    "自訂按法": "Custom Fingering",  # App
    "點格子設定每條弦的按法，✕ = 悶弦、○ = 空弦": "Tap the grid to set each string. ✕ = muted, ○ = open",
    "看起來像": "Looks Like",  # App
    "按好之後，馬上告訴你這可能是什麼和弦": "Once you’ve set it, it tells you right away which chord this might be",
    "存進這首歌": "Save to This Song",
    "彈到喜歡的聲音就存起來；猜不出名字也沒關係，一樣存得起來": "Save sounds you like. Even if it can’t name the chord, you can still save it",
    "錄成一段": "Record", "完整的 Demo": "a Complete Demo",
    "進錄音室之前，先把歌錄出個樣子。": "Before you go into the studio, get a rough version of your song recorded.",
    "錄音留在你手上": "Your Recordings Stay with You",
    "靜音與只聽這軌": "Mute and Solo",
    "每一軌都能關掉，或只聽這一軌": "Mute any track, or listen to just that one",
    "Demo": "Demo",
    # 效果器、混音（英文草稿）
    "效果器": "Effects", "混音": "Mix",  # App
    "五十二種踏板": "52 Pedals.", "要哪顆就踩哪顆": "Step on Any of Them.", "接上錄音介面、戴好耳機，半夜也能把音箱開大。": "Plug in an audio interface, put on headphones, and turn the amp up at midnight.",
    "15 台音箱": "15 Amps", "電吉他十台、貝斯五台，左右滑就換一台": "Ten for electric guitar and five for bass. Swipe to switch.",
    "52 種踏板": "52 Pedals", "破音、合唱、延遲、殘響都有，旋鈕直接用手轉": "Drive, chorus, delay, reverb, and more, with knobs you turn by hand",
    "箱體和麥克風": "Cabinets and Mics", "換一個箱體，再把麥克風拖到喜歡的位置": "Swap the cabinet, then drag the mic to where it sounds right",
    "12 個現成音色": "12 Ready-Made Tones", "挑一個就能彈，免費版也能用": "Pick one and play. They’re free.",
    "自己的音色（Pro）": "Your Own Tones (Pro)", "調好存起來，下一首歌也叫得出來": "Save a setup and bring it back in your next song",
    "跟著音樂彈": "Play Along", "切到別的 App 放歌，耳機裡的吉他照樣有效果": "Start a song in another app, and your guitar keeps its effects in your headphones",
    "一鍵完成": "Mix and Master", "混音與母帶": "in One Tap", "專業成品只需要動動手指": "A polished track without leaving your phone",
    "錄音室處理（Pro）": "Studio Processing (Pro)", "冷氣聲、太刺的齒音、忽大忽小的音量，一起整理好": "Cleans up room noise, harsh sibilance, and uneven volume together",
    "一鍵混音（Pro）": "One-Tap Mix (Pro)", "每一軌的大小聲和左右位置，一次擺好": "Sets the level and position of every track at once",
    "母帶（Pro）": "Mastering (Pro)", "分享之前，把整首歌的音量和音色收好": "Finishes the loudness and tone of the whole song before you share it",
    "現成的效果風格": "Effect Styles", "每一軌選一個風格，再拉強度就好": "Pick a style for each track, then set how strong it is",
    "把整首歌傳出去": "Send the Whole Song", "傳出去是一般音檔，對方不用裝 App 也能聽": "It’s a regular audio file, so nobody needs the app to listen",
    "分軌匯出（Pro）": "Export Tracks (Pro)", "每軌一個 WAV，打包成 ZIP，帶回電腦接著做": "One WAV per track in a ZIP, ready to finish on a computer",
    "其他": "More",
    "iCloud 同步": "iCloud Sync",
    "登入 iCloud 就會自動同步。你的作品只同步到你自己的 iCloud 私人空間，由 Apple 保管，開發者無法讀取。":
        "Sign in to iCloud and your work syncs automatically, only to your own private iCloud storage. "
        "Apple keeps it, and the developer can’t read it.",
    "最近刪除": "Recently Deleted",  # App
    "不小心刪掉作品怎麼辦？到首頁右上角的「…」選單 >「最近刪除」可以復原。":
        "Deleted something by accident? Restore it from the “…” menu at the top right of Home > Recently Deleted.",
}

_DOWNLOAD = {
    "下載 和弦備忘錄": "Download Hum & Chords",
    "和弦備忘錄 App 圖示": "Hum & Chords app icon",
    "在 App Store 下載": "Download on the App Store",
    "支援裝置：iPhone、iPad（iOS 18.0 以上）": "Works on: iPhone and iPad (iOS 18.0 or later)",
    "有問題或建議，歡迎聯絡我們。": "Questions or suggestions? We’d love to hear from you.",
}

# 中文頁上整段的字 → 英文。「其他」在首頁是軌名（Other）、在功能頁是段名（More）→ 分兩份
# 伴奏、彈唱兩段（site_next.py）；草稿
_NEXT = {
    "按一下": "One Tap Adds", "鼓和貝斯就來了": "Drums and Bass", "照著你寫的和弦譜彈。": "They follow the chord sheet you wrote.",
    "只有一把吉他": "Just a guitar", "按下面那一列，加入伴奏": "Tap the row below to add the backing", "加入伴奏": "Add Backing", "伴奏": "Backing",
    "換一種打法": "Choose a beat", "流行": "Pop", "抒情": "Ballad", "搖滾": "Rock",
    "打開伴奏免費。換打法、換貝斯的彈法、調音量要 Pro。": "Turning the backing on is free. Changing the beat, the bass part, or the levels needs Pro.",
    "大字譜": "Big Chords,", "邊彈邊看": "Easy to Follow", "手指按哪裡、下一個是什麼，都在同一頁。": "See where your fingers go and what comes next, all on one page.",
    "按播放，譜會自己往下捲": "Press play and the page scrolls for you", "主歌": "Verse", "副歌": "Chorus", "下一個": "Next", "播放速度": "Playback speed",
    "每首歌都能開、能對拍，打法固定": "Available on every song, timing included, with a fixed beat", "換打法、換貝斯的彈法、調音量": "Change the beat, bass part, and levels",
    "彈唱": "Play Along", "整頁大字譜跟著播放往下捲，按法圖就在下面，還能放慢來練": "A full page of big chords that scrolls as you play, with fingerings below. Slow it down to practice.",
    "按一下，鼓和貝斯照著和弦譜彈": "One tap adds drums and bass that follow your chord sheet",
}
CATALOG_HOME = {**_NEXT, **_CHROME_TEXT, **_SHARED, **_HOME, **_PRO}
CATALOG_PAGES = {**_NEXT, **_CHROME_TEXT, **_SHARED, **_PRO, **_FEATURES, **_DOWNLOAD}
