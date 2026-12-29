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
]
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
    "寫歌的人，口袋裡的錄音室": "A recording studio in your pocket, for songwriters",
    "用各種方式保存你的靈感，記下專屬這首歌的獨特和弦。":
        "Save your ideas in any form, and note down the unique chords that belong to each song.",
    "看看怎麼用": "See How It Works",
    "試試你的按法": "Try Your Own Fingering",
    "點格子換按法，它會認出這是什麼和弦。": "Tap the grid to change the fingering, and it recognizes the chord.",
    "指板": "Fretboard",
    "試聽整個和弦": "Play Chord",  # App
    "一弦一弦彈": "Play String by String",  # App
    "靈感來了": "An Idea Hits",
    "錄一段": "Record a Take",
    "編曲": "Arrange",  # App
    "鼓": "Drums",
    "貝斯": "Bass",  # App
    "吉他": "Guitar",  # App
    "其他": "Other",  # App
    "關掉鼓": "Mute Drums", "只聽鼓": "Solo Drums",
    "關掉貝斯": "Mute Bass", "只聽貝斯": "Solo Bass",
    "關掉吉他": "Mute Guitar", "只聽吉他": "Solo Guitar",
    "關掉其他": "Mute Other", "只聽其他": "Solo Other",
    "播放": "Play",  # App
    "載入失敗，再按一次重試。": "Couldn’t load. Tap again to retry.",
    "E 小調 · 81 BPM · 4/4": "E minor · 81 BPM · 4/4",
    "點一個和弦，看按法、聽聲音": "Tap a chord to see the fingering and hear it",
    "寫歌時順手的工具": "Handy Tools for Songwriting",
    "點弦聽參考音（A4 = 440 Hz）": "Tap a string to hear a reference tone (A4 = 440 Hz)",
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
    "任何靈感，都能記錄": "Capture Any Idea",
    "回來聽聽你的歌（Pro）": "Smart Revisit (Pro)",
    "每週挑一首還沒完成的歌，提醒你回來聽。": "Each week, picks an unfinished song and reminds you to come back and listen.",
    "靈感不限數量，想到就存，之後再挑來寫成歌。": "No limit on ideas. Save them as they come, then pick some to turn into songs later.",
    "彈出獨特和弦，也存得起來": "Play Unique Chords, and Save Them",
    "按出你自己的按法，它會幫你認出這是什麼和弦。": "Play your own fingering, and it figures out which chord it is.",
    "自訂按法": "Custom Fingering",  # App
    "點格子設定每條弦的按法，✕ = 悶弦、○ = 空弦": "Tap the grid to set each string. ✕ = muted, ○ = open",
    "看起來像": "Looks Like",  # App
    "按好之後，馬上告訴你這可能是什麼和弦": "Once you’ve set it, it tells you right away which chord this might be",
    "存進這首歌": "Save to This Song",
    "彈到喜歡的聲音就存起來；猜不出名字也沒關係，一樣存得起來": "Save sounds you like. Even if it can’t name the chord, you can still save it",
    "錄成一段完整的 Demo": "Record a Complete Demo",
    "進錄音室之前，先把歌錄出個樣子。": "Before you go into the studio, get a rough version of your song recorded.",
    "錄音留在你手上": "Your Recordings Stay with You",
    "靜音與只聽這軌": "Mute and Solo",
    "每一軌都能關掉，或只聽這一軌": "Mute any track, or listen to just that one",
    "Demo": "Demo",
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
CATALOG_HOME = {**_CHROME_TEXT, **_SHARED, **_HOME, **_PRO}
CATALOG_PAGES = {**_CHROME_TEXT, **_SHARED, **_PRO, **_FEATURES, **_DOWNLOAD}
