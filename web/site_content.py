"""官網文案與素材清單。

每一段字都照抄自 App 原始碼、現有官網或專案設定，註解寫明出處；不自己編寫。
App 原始碼位置：$CHORD_APP_DIR（預設 ~/Claude/和弦大師，只讀）。
找不到依據的字標【待站長確認】，App Store 連結還沒有就用【待補 App Store 連結】。
"""
import os
from pathlib import Path

CHORD_APP_DIR = Path(os.environ.get("CHORD_APP_DIR", str(Path.home() / "Claude" / "和弦大師")))

# 名稱：native/project.yml INFOPLIST_KEY_CFBundleDisplayName；Pro 名稱：PaywallView.swift
APP_NAME = "和弦備忘錄"
PRO_NAME = "和弦備忘錄 Pro"
# chord-memo-site/_config.yml 的 description
TAGLINE = "寫歌用的吉他和弦備忘錄"
# chord-memo-site/index.md 首段
# 站長 2026-11-12：App 裡的說明文字不適合當網站文案 → 以下標「站長 11-12 改寫」的句子是改寫版（事實照 App 與隱私政策）
HERO_EYEBROW = "寫歌的人，口袋裡的錄音室"  # 站長 11-12 改寫（首屏小標；TAGLINE 仍給網頁描述用）
INTRO = "用各種方式保存你的靈感，記下專屬這首歌的獨特和弦。"  # 站長 11-13 給的方向（上一版太長）

# App Store 連結：2026-12-17 上架（1.0）。不帶地區，Apple 會轉到訪客自己的商店。環境變數 CHORD_APP_STORE_URL 可以蓋過去。
APP_STORE_URL = os.environ.get("CHORD_APP_STORE_URL", "https://apps.apple.com/app/id6827580714")
# 連結是空字串時下載鈕顯示這句（上架前用的）
STORE_PLACEHOLDER = "即將在 App Store 推出"

# support.md、privacy.md、terms.md 的聯絡信箱
CONTACT_EMAIL = "tonyonier99@gmail.com"
# 網站正式網址的根（sitemap、robots、canonical 都用這個；換網域只改這一行）。
# App Info.plist 的 PrivacyPolicyURL 是 https://tonyonier99.github.io/chord-memo-site/privacy/
SITE_URL = "https://tonyonier99.github.io/chord-memo-site/"
SITE_BASE = "/" + SITE_URL.split("://", 1)[1].split("/", 1)[1]  # 網站絕對路徑（404 頁的連結用）＝ /chord-memo-site/

# 系統需求：native/project.yml（deploymentTarget iOS 18.0、TARGETED_DEVICE_FAMILY "1,2" = iPhone＋iPad）
REQUIREMENT = "iPhone、iPad（iOS 18.0 以上）"

APP_ICON = ("native/ChordMaster/Assets.xcassets/AppIcon.appiconset/AppIcon.png", "app-icon.png")
# 手機下方的標示（照初級大人手冊官網）
DEMO_NOTE = "功能示意・會自己播放・點一下就換你操作"

# 工作區四分頁：WorkspaceChrome.swift WorkspaceTab.label（顯示順序 靈感／錄音／編曲／和弦）
FEATURES = [
    {
        "anchor": "inspiration", "eyebrow": "靈感", "demo": "inspiration",
        "title": "加一則靈感",  # HomeCaptureChoice.swift buttonLabel
        "lead": "一句歌詞、一段哼唱、一張照片、一筆塗鴉，先丟進來，不用想怎麼整理。",  # 站長 11-12 改寫
        "points": [],  # 站長 11-12：說明已講四種靈感，不再重複條列（App 選項名稱見 HomeCaptureChoice.swift）
    },
    {
        "anchor": "record", "eyebrow": "錄音", "demo": "record",
        "title": "立刻錄音",  # AppShortcuts.swift shortTitle
        "lead": "按一下就開始錄。鎖住螢幕、切到別的 App，錄音都不會斷。",  # 站長 11-12 改寫（privacy.md 麥克風列）
        "points": ["錄音只存在你的手機和你自己的 iCloud"],  # 站長 11-12 改寫（麥克風權限說明、privacy.md）
    },
    {
        "anchor": "arrange", "eyebrow": "編曲", "demo": "arrange",
        "title": "多軌疊錄，一層一層編出來",  # 站長 2026-12-16 定案（跟 App Store 預覽影片同一句）
        "lead": "主錄音是編曲的第一軌。錄好之後回到這裡，就能一軌一軌疊上去。",  # ArrangeTabView.swift
        "points": [],  # 站長 11-13：不寫匯入電腦檔（跟「進錄音室前」的初衷打架）
    },
    {
        "anchor": "chart", "eyebrow": "和弦", "demo": "chart",
        "title": "和弦、歌詞，完整記在一起",  # 站長 2026-12-16 定案（跟 App Store 預覽影片同一句）
        # 站長 11-12 草稿：示範歌是純音樂 → 拿掉「點歌詞列寫詞」；和弦譜元件本身就是展示，不再條列
        "lead": "點小節填和弦，主歌副歌一段一段排好，整份譜一眼看完。",  # 站長 11-12 改寫（ChartTabView.swift 操作）
        "points": [],
    },
]

# 工具與匯出（各配一支示範手機）
TOOL_BANDS = [
    {"anchor": "export", "eyebrow": "分享", "demo": "export",  # OthersView.swift「分享」子選單
     "title": "分享整份譜",  # OthersView.swift（和弦分頁「⋯」）
     "lead": "整份譜存成一張圖片分享。",  # OthersView.swift「分享整份譜（圖片）」
     "points": ["分享整份譜（圖片）"]},  # 站長 11-13：ChordPro 拿掉（沒意義）
    {"anchor": "tuner", "eyebrow": "工具", "demo": "tuner", "title": "調音器",  # OthersView.swift 工具
     "lead": "彈一下就知道準不準。只聽、不錄、不上傳。",  # 站長 11-12 改寫（SettingsDetailViews.swift：不錄音、不上傳）
     "points": ["自動", "手動", "半音"]},  # TunerLogic.swift TunerMode
    {"anchor": "metronome", "eyebrow": "工具", "demo": "metronome", "title": "節拍器",  # OthersView.swift 工具
     "lead": "錄音時跟著歌的速度打拍子，先響 1 小節預備拍",  # RecordClickViews.swift
     "points": ["點拍子抓速度", "錄音前先數一小節"]},  # 站長 11-12 改寫（RhythmView.swift Tap、預備拍）
]

# 其他功能卡（功能頁「還有這些」）：(標題, 說明, 出處)
EXTRAS = [
    ("回來聽聽你的歌（Pro）", "每週挑一首還沒完成的歌，提醒你回來聽。", "PaywallView.swift smartRevisit；2026-12-06 對過 App"),
    ("最近刪除", "不小心刪掉作品怎麼辦？到首頁右上角的「…」選單 >「最近刪除」可以復原。", "support.md 常見問題"),
    ("iCloud 同步", "登入 iCloud 就會自動同步。你的作品只同步到你自己的 iCloud 私人空間，由 Apple 保管，開發者無法讀取。", "privacy.md；App 沒有同步開關（2026-12-06 對過）"),
    ("靈感匣", "靈感不限數量，想到就存，之後再挑來寫成歌。", "站長 11-12 改寫（PaywallView.swift）"),
]

# Pro：方案說明；terms.md 付費方案
# 方案名稱與價格：DemoPro.storekit displayName／displayPrice（= docs/60 第零節 2026-12-14 改價，站長本人定）；
# 第三欄是付費牆方案列下方那行（PlanSavings.swift yearlyNote／lifetimeNote）
STORE_PRICE_NOTE = "價格以 App Store 顯示的當地幣別為準。"  # 英文版用：各地幣別與金額不同，不寫台幣
PRO_PRICES = [("和弦備忘錄 Pro 月訂", "NT$150", ""), ("和弦備忘錄 Pro 年訂", "NT$1,290", "比月訂省 3 個月"),
              ("和弦備忘錄 Pro 永久版", "NT$2,490", "不到兩年的月費")]
PRO_PLANS = "和弦備忘錄 Pro 提供月訂閱、年訂閱與一次買斷三種方案。"  # terms.md；站長 11-13 拿掉「解鎖的功能相同」
FREE_TIER = "免費版可以完成一張 EP：建立並編輯 6 首作品。"  # terms.md（數字隨 FreeTier.demoLimit，改額度時要跟著改）
