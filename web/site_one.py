"""首頁（2026-12-31 改版）：每一段都是一邊文字、一邊可以操作的卡片，左右交替；同一首示範歌從頭用到尾。
沒有自動播放的影片、沒有深色段落（站長 2026-11-12：網站一律淺色、底色要白）。"""
import json, subprocess
from pathlib import Path

import numpy as np

import site_arrange as arrange
import site_home_parts as parts
import site_next as upcoming
import site_rig
from site_app_screens import pane_phone, song_json, stage
from site_content import APP_STORE_URL, TOOL_BANDS
from site_icons import icon
from site_song import SONG, STEM_DIR, song_meta
from site_theme import esc
from site_tool_cards import _metronome_card, _tuner_card

HERE = Path(__file__).resolve().parent
LOOP = 24.0            # 80 BPM × 8 小節；示範歌四軌都從小節頭開始
PEAKS = 200
PER_ROW = 4
LANES = [("guitar", "吉他"), ("bass", "貝斯"), ("drums", "鼓"), ("other", "其他")]
ODD = [("Cmaj9", [-1, 3, 2, 4, 3, 0]), ("Amadd9/C", [-1, 3, 2, 2, 0, 0]), ("E7#9", [0, 2, 0, 1, 0, 3]), ("Am9", [-1, 0, 5, 5, 0, 0])]   # 按法與名字都過 App 的 detectChordFromFrets
BARS = 8


def peaks(stem: str) -> list[int]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(STEM_DIR / f"{stem}.m4a"), "-t", str(LOOP), "-f", "f32le", "-ac", "1", "-ar", "8000", "-"],
                         check=True, capture_output=True).stdout
    x = np.abs(np.frombuffer(raw, np.float32)); n = len(x) // PEAKS
    p = np.sqrt((x[:n * PEAKS].reshape(PEAKS, n) ** 2).mean(axis=1)); p = (p / p.max()) ** 0.7
    return [int(round(v * 100)) for v in p]


def head(title: str, sub: str) -> str:
    return f'<div class="oc-head" data-reveal><h2>{title}</h2><p>{sub}</p></div>'


def section(anchor: str, title: str, sub: str, card: str, cls: str = "", view: str = "", extra: str = "", flip: bool = False) -> str:
    """電腦：一邊文字、一邊卡片，左右交替（站長 2026-12-31：「像原本那樣編排，電腦版比較不會佔位置」）。手機：標題、卡片、補充，上下排。"""
    more = f'<div class="oc-more" data-reveal>{extra}</div>' if extra else ""
    return (f'<section class="oc oc-side{" flip" if flip else ""}" id="{anchor}"><div class="sc-in">{head(title, sub)}'
            f'<div class="oc-card {cls}"{f' data-view="{view}"' if view else ""} data-reveal>{card}</div>{more}</div></section>')


def board() -> str:
    """按法：照 App 的「編輯按法」（FretboardEditorView），一條弦一列、每格一顆；內容由 site_one.js 畫。"""
    return (f'<div class="bd" data-board><div class="bd-h"><button type="button" data-shift="-1" aria-label="往低把位">{icon("chevron.left")}</button><p><b></b><small></small></p>'
            f'<button type="button" data-shift="1" aria-label="往高把位">{icon("chevron.right")}</button></div><div class="bd-g" role="group" aria-label="指板"></div>'
            '<div class="bd-o"><p aria-live="polite"><small>看起來像</small><b></b><span></span></p><div class="bd-p">'
            f'<button type="button" data-hit="all">{icon("play.circle.fill")}<span>試聽整個和弦</span></button><button type="button" data-hit="each">{icon("arrow.down.to.line")}<span>一弦一弦彈</span></button></div></div></div>')


def hero() -> str:
    """首屏＝獨特和弦（站長 2026-11-12：「應該叫人試試看和弦的各種按法，然後也會跳出建議的和弦名稱」）；大標題＝站長 11-12 定的那一句。
    指板用一格一格的按鈕（使用者 2027-01-01：「原本官網的和弦自定義比較好吧，現在太大不好按」）。"""
    odd = "".join(f'<button type="button" data-odd="{esc(json.dumps(f))}">{esc(n)}</button>' for n, f in ODD)
    return ('<section class="oc-hero"><div class="sc-in"><div class="oc-hi"><h1>用各種方式保存你的靈感<br>記下專屬這首歌的獨特和弦</h1>'
            '<p class="oc-lead">想到就先錄，再一軌一軌疊成一首歌。</p>'
            f'<div class="sc-actions"><a class="btn" href="{APP_STORE_URL}">在 App Store 下載</a></div></div>'
            f'<div class="oc-card tr" data-try><div class="tr-odd" role="group" aria-label="試試這幾個按法">{odd}</div>{board()}'
            '<p class="oc-fine">點格子換按法，它會認出這是什麼和弦。</p></div></div></section>')


def lanes() -> list[tuple[str, str, list[int]]]:
    return [(key, name, peaks(key)) for key, name in LANES]


def stack() -> str:
    return section("stack", "多軌疊錄<br>一層一層編出來", "先錄好一軌，貝斯和鼓再慢慢疊上去。", arrange.stack(lanes(), LOOP, BARS),
                   extra='<p class="oc-fine">示範歌是在電腦上完成的，拆成四軌給你試聽。<br class="br-d">按 S 只聽那一軌。</p>')


def ideas(flip: bool = True) -> str:
    """靈感頁：聲音、文字、相片、塗鴉各一張白卡。"""
    card = ('<div class="id-grid">'
            f'<div class="id id-voice"><div class="id-v"><button type="button" class="id-go" data-idea-go aria-label="播放" aria-pressed="false"><span class="p">{icon("play.fill")}</span><span class="s">{icon("stop.fill")}</span></button>'
            f'<div><h3>聲音</h3><p data-idea-t>0:08</p></div><canvas data-peaks="{esc(json.dumps(peaks("guitar")[:70]))}" aria-hidden="true"></canvas></div></div>'
            '<label class="id id-text"><h3>文字</h3><textarea rows="3" maxlength="60" placeholder="想到哪一句，先打在這裡"></textarea></label>'
            '<div class="id id-photo"><h3>相片</h3><img src="assets/home/one/photo.jpg" alt="地上的兩顆效果器踏板" loading="lazy"></div>'
            '<div class="id id-draw"><h3>塗鴉</h3><canvas data-draw aria-label="塗鴉板"></canvas><span class="id-hint">畫一筆</span>'
            '<button type="button" class="id-clear" data-draw-clear hidden>清除</button></div></div>')
    return section("ideas", "隨時捕捉靈感", '文字、聲音、塗鴉、相片，<br class="br-d">都收在同一首歌裡。', card, flip=flip)


def record() -> str:
    pts = "".join(f"<li><strong>{a}</strong><span>{b}</span></li>" for a, b in (
        ("鎖住螢幕也不會斷", "切到別的 App，錄音照樣繼續"), ("節拍器先數一小節", "準備好再開始彈"),
        ("錄音室處理", "冷氣聲、太刺的齒音、忽大忽小的音量，一起整理好"), ("只存在你這裡", "你的手機，和你自己的 iCloud")))
    return section("record", "錄下來馬上聽", "按一下就開始錄", f'<div class="rc-ph">{stage(pane_phone(SONG, "錄音", "record", ""), note="")}</div>', extra=f'<ul class="rc-pts">{pts}</ul>', flip=True)


def rig() -> str:
    facts = ('<ul class="oc-facts"><li><strong>15 台音箱</strong>電吉他十台，貝斯五台</li><li><strong>52 種踏板</strong>電吉他、貝斯和木吉他加起來</li>'
             '<li><strong>12 個音色免費</strong>自己換器材、轉旋鈕要 Pro</li></ul>')
    return section("rig", "五十二種踏板<br>要哪顆就踩哪顆", "接上錄音介面、戴好耳機，半夜也能把音箱開大。", site_rig.card(), "rig-card", extra=facts, flip=True)


def mix() -> str:
    return section("mix", '一鍵完成<br class="br-d">混音與母帶', "專業成品只需要動動手指", arrange.mix(lanes(), LOOP, BARS))


def playbar(attr: str, extra: str = "") -> str:
    """和弦譜、彈唱底下那一列：播放、從頭播、現在在做什麼（照 App 的 ChartPlayBar）。"""
    return (f'<div class="pb" {attr}><button type="button" class="ap-go" data-go aria-label="播放" aria-pressed="false"><span class="p">{icon("play.fill")}</span><span class="s">{icon("stop.fill")}</span></button>'
            f'<button type="button" class="pb-zero" data-zero aria-label="回到開頭">{icon("backward.end.fill")}</button><p aria-live="polite"></p>{extra}</div>')


def chords(flip: bool = False) -> str:
    # 歌詞一行跟著一排小節（同 App 的和弦譜）；第一行的提示字＝SampleSong.lyricPlaceholder、其他行＝App 欄位的「歌詞」
    rows = ""
    for n in range(0, len(SONG["bars"]), PER_ROW):
        cells = "".join(f'<button type="button" data-bar="{n + i}" aria-pressed="false">{esc(c)}</button>' for i, c in enumerate(SONG["bars"][n:n + PER_ROW]))
        rows += (f'<div class="ch-row"><small>{n + 1}</small><div class="ch-bars">{cells}</div>'
                 f'<input type="text" maxlength="40" autocomplete="off" aria-label="第 {n // PER_ROW + 1} 行歌詞" placeholder="{"歌詞" if n else "在這裡寫下第一句歌詞"}"></div>')
    card = (f'<div class="cd" data-chart data-song="{song_json(SONG)}"><div class="cd-l"><p class="ch-meta">{esc(song_meta())}</p><p class="ch-name">主歌</p>{rows}{playbar("data-chart-bar")}</div>'
            f'<div class="cd-r"><h3></h3>{board()}</div></div>')
    return section("chords", "和弦、歌詞<br>完整記在一起", "找到好聽的按法，也能寫進譜裡。", card, flip=flip)


def tools() -> str:
    by = {b["anchor"]: b for b in TOOL_BANDS}
    cards = f'<div class="tc-grid">{_tuner_card(by["tuner"])}{_metronome_card(by["metronome"], SONG["bpm"])}</div>'.replace(" 1 小節", " 1\u00a0小節")
    return section("tools", '寫歌時<br class="br-d">順手的工具', "調音器和節拍器都在裡面", cards, "bare")


def body(templates: bool = True, show_prices: bool = True) -> str:
    """templates＝藝人範本那段（英文版沒有範本頁）；show_prices＝台幣價格（英文版不寫）。"""
    end = ('<section class="oc oc-end" data-reveal><img src="assets/app-icon.png" alt="" width="84" height="84"><h2>下一段旋律，先錄下來</h2>'
           f'<div class="sc-actions"><a class="btn" href="{APP_STORE_URL}">在 App Store 下載</a></div></section>')
    band = parts.template_band().replace("沒想法？先看看", '沒想法？<br class="br-m">先看看') if templates else ""
    middle = upcoming.backing(section) + ideas(flip=False) + chords(flip=True) + upcoming.play_along(playbar, section)
    return ('<div class="studio one">' + hero() + stack() + middle + record() + mix() + rig() + tools()
            + band + parts.pro(show_prices) + parts.faq() + end + site_rig.credits() + "</div>")


CSS = parts.CSS + (HERE / "site_one.css").read_text(encoding="utf-8") + site_rig.CSS + arrange.CSS + upcoming.CSS
JS = "<script>" + (HERE / "site_one.js").read_text(encoding="utf-8") + "</script>" + site_rig.JS + arrange.JS + upcoming.JS
