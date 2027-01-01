"""功能頁（站長 2026-11-13 重做：嫌舊版「設定頁清單」醜，順序改照 App 定位）。

定位（站長 11-13）：任何形式的靈感先記下來 → 彈到奇怪的和弦能自訂按法、還會認出名字 → 錄成簡易 demo。
版面（2026-12-31 跟首頁一起改，使用者：「像原本那樣編排，電腦版比較不會佔位置」）：電腦左邊＝編號＋大標＋一句說明（捲動時停在原位），
右邊＝一格一格的功能；手機上下排。
隱私那句不放（站長 11-13：沒意義）；ChordPro、匯入電腦檔不寫（站長 11-13）。

文字出處：
- 靈感：site_content.FEATURES[0] 說明、InspirationView.swift seed_rows、EXTRAS（靈感匣、回來聽聽你的歌）
- 和弦：FretboardEditorView.swift（點格子設定按法、看起來像、猜不出名字也沒關係）、ChordsTabView.swift（存進這首歌）、
  FEATURES[3] 和弦譜說明、OthersView.swift 分享整份譜（圖片）
- Demo：FEATURES[1]、[2] 說明與要點、ArrangeTabView 靜音／S、TOOL_BANDS 調音器與節拍器
- 效果器、混音（2026-12-31 新增，1.1 版的功能）：標題＝宣傳片定過的字；功能照 docs/62 R380–R383 與 site_compare.py；說明是草稿、等使用者看
- 其他：EXTRAS（iCloud 同步、最近刪除）
「站長 11-13」標的是依站長定位新寫的組說明。
"""
from site_app_data import STRINGS
from site_content import EXTRAS, FEATURES, TAGLINE, TOOL_BANDS
from site_icons import ICON_CSS, icon
import site_next
from site_theme import esc

_EXTRA = {title: text for title, text, _ in EXTRAS}
_SEED_ICONS = {"聲音": "mic.fill", "文字": "text.quote", "照片": "photo", "塗鴉": "scribble"}


def _groups() -> list[dict]:
    ins, rec, arr, chart = FEATURES
    tools = {t["anchor"]: t for t in TOOL_BANDS}
    seeds = [(_SEED_ICONS[k], k, d) for k, d in STRINGS["seed_rows"]]
    return [
        {"anchor": "inspiration", "name": "靈感", "title": "任何靈感<br>都能記錄", "lead": ins["lead"], "items": seeds + [
            ("tray.full", "靈感匣", _EXTRA["靈感匣"]),
            ("repeat", "回來聽聽你的歌（Pro）", _EXTRA["回來聽聽你的歌（Pro）"])]},
        {"anchor": "chords", "name": "和弦", "title": "彈出獨特和弦<br>也存得起來",  # 站長 11-13
         "lead": "按出你自己的按法，它會幫你認出這是什麼和弦。",  # 站長 11-13 定位
         "items": [
            ("hand.point.up.left", "自訂按法", "點格子設定每條弦的按法，✕ = 悶弦、○ = 空弦"),
            ("waveform.badge.magnifyingglass", "看起來像", "按好之後，馬上告訴你這可能是什麼和弦"),
            ("music.quarternote.3", "存進這首歌", "彈到喜歡的聲音就存起來；猜不出名字也沒關係，一樣存得起來"),
            ("music.note.list", "和弦譜", chart["lead"]),
            ("square.and.arrow.up", tools["export"]["title"], tools["export"]["lead"])]},
        {"anchor": "demo", "name": "Demo", "title": "錄成一段<br>完整的 Demo",  # 站長 11-13
         "lead": "進錄音室之前，先把歌錄出個樣子。",  # 站長 11-13 定位
         "items": [
            ("mic.fill", rec["title"], rec["lead"]),
            ("lock.fill", "錄音留在你手上", rec["points"][0]),
            ("slider.vertical.3", arr["title"], arr["lead"]),
            ("speaker.wave.2.fill", "靜音與只聽這軌", "每一軌都能關掉，或只聽這一軌"),
            ("metronome", tools["metronome"]["title"], tools["metronome"]["lead"]),
            ("guitars", tools["tuner"]["title"], tools["tuner"]["lead"])]},
        {"anchor": "rig", "name": "效果器", "title": "五十二種踏板<br>要哪顆就踩哪顆",
         "lead": "接上錄音介面、戴好耳機，半夜也能把音箱開大。", "items": [
            ("gear:amp-tweed", "15 台音箱", "電吉他十台、貝斯五台，左右滑就換一台"),
            ("gear:drive-overdrive", "52 種踏板", "破音、合唱、延遲、殘響都有，旋鈕直接用手轉"),
            ("speaker.wave.2", "箱體和麥克風", "換一個箱體，再把麥克風拖到喜歡的位置"),
            ("star", "12 個現成音色", "挑一個就能彈，免費版也能用"),
            ("slider.vertical.3", "自己的音色（Pro）", "調好存起來，下一首歌也叫得出來"),
            ("waveform", "跟著音樂彈", "切到別的 App 放歌，耳機裡的吉他照樣有效果")]},
        {"anchor": "mix", "name": "混音", "title": "一鍵完成<br>混音與母帶", "lead": "專業成品只需要動動手指", "items": [
            ("mic.fill", "錄音室處理（Pro）", "冷氣聲、太刺的齒音、忽大忽小的音量，一起整理好"),
            ("slider.vertical.3", "一鍵混音（Pro）", "每一軌的大小聲和左右位置，一次擺好"),
            ("waveform", "母帶（Pro）", "分享之前，把整首歌的音量和音色收好"),
            ("lightbulb", "現成的效果風格", "每一軌選一個風格，再拉強度就好"),
            ("square.and.arrow.up", "把整首歌傳出去", "傳出去是一般音檔，對方不用裝 App 也能聽"),
            ("arrow.down.to.line", "分軌匯出（Pro）", "每軌一個 WAV，打包成 ZIP，帶回電腦接著做")]},
        {"anchor": "more", "name": "其他", "title": "其他", "lead": "", "items": [
            ("lock.fill", "iCloud 同步", _EXTRA["iCloud 同步"]),
            ("trash", "最近刪除", _EXTRA["最近刪除"])]},
    ]


def _mark(ic: str, root: str) -> str:
    """一格的圖：App 圖示，或 App 自己畫的器材（gear:檔名）。"""
    if ic.startswith("gear:"):
        return f'<img class="ft-pic" src="{root}assets/home/gear/{ic[5:]}.webp" alt="" loading="lazy">'
    return f'<span class="ft-ic">{icon(ic)}</span>'


def _tile(ic: str, name: str, text: str, root: str) -> str:
    return f'<li>{_mark(ic, root)}<strong>{esc(name)}</strong><span class="ft-tx">{esc(text)}</span></li>'


def _section(g: dict, index: int, total: int, root: str) -> str:
    num = f'<p class="ft-num">{index + 1:02d}</p>' if index < total - 1 else ""
    lead = f'<p class="ft-lead">{esc(g["lead"])}</p>' if g["lead"] else ""
    tiles = "".join(_tile(*it, root) for it in site_next.tiles(g["anchor"], g["items"]))
    small = " ft-small" if not g["lead"] else ""
    return (f'<section class="ft-sec{small}" id="{g["anchor"]}"><div class="sc-in"><div class="ft-head" data-reveal>{num}'
            f'<h2>{g["title"]}</h2>{lead}</div><ul class="ft-grid" data-reveal>{tiles}</ul></div></section>')


def feature_list(tail_html: str, jump_extra: str, root: str) -> str:
    groups = _groups()
    jump = "".join(f'<a href="#{g["anchor"]}">{esc(g["name"])}</a>' for g in groups) + jump_extra
    head = (f'<section class="pg-head"><div class="sc-in"><h1>功能</h1><p>{esc(TAGLINE)}</p>'
            f'<nav class="jump" aria-label="跳到功能">{jump}</nav></div></section>')
    body = "".join(_section(g, i, len(groups), root) for i, g in enumerate(groups))
    return head + f'<div class="ft-wrap">{body}</div>' + tail_html


FEATURES_CSS = ICON_CSS + """
.ft-sec { padding:clamp(2.6rem,6vw,4.2rem) 0 0; }
/* 最後一段跟 Pro 區之間留白（站長 11-13：其他那段貼著 Pro 區） */
.ft-wrap { padding-bottom:clamp(3.5rem,8vw,6rem); }
.ft-head { max-width:40rem; }
.ft-num { color:var(--sub); font-size:0.95rem; font-weight:600; font-variant-numeric:tabular-nums; }
.ft-head h2 { font-size:clamp(1.8rem,3.6vw,2.6rem); line-height:1.2; margin-top:0.2rem; }
.ft-lead { color:var(--sub); font-size:1.1rem; line-height:1.7; margin-top:0.6rem; }
.ft-small .ft-head h2 { font-size:clamp(1.4rem,2.6vw,1.8rem); }
.ft-grid { list-style:none; display:grid; grid-template-columns:minmax(0,1fr); gap:0.8rem; margin-top:1.6rem; }
@media (min-width:600px) { .ft-grid { grid-template-columns:repeat(2,minmax(0,1fr)); } .ft-grid li:last-child:nth-child(odd) { grid-column:1/-1; } }
@media (min-width:900px) {
  .ft-sec > .sc-in { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,2fr); gap:clamp(2rem,4vw,3.6rem); align-items:start; }
  .ft-head { position:sticky; top:6rem; } .ft-grid { margin-top:0; }
}
.ft-grid li { background:var(--card); border-radius:22px; padding:1.4rem 1.3rem; display:flex; flex-direction:column; gap:0.3rem; }
.ft-ic { color:var(--accent); font-size:1.7rem; line-height:1; margin-bottom:0.5rem; display:flex; }
.ft-pic { height:92px; width:auto; max-width:100%; object-fit:contain; align-self:flex-start; margin-bottom:0.6rem; }
.ft-grid strong { font-size:1.08rem; }
.ft-tx { color:var(--sub); font-size:0.94rem; line-height:1.65; }
"""
