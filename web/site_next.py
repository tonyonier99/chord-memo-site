"""伴奏、彈唱兩段（功能在 App 1.2，docs/62 R388、R389）。1.2 還沒上架就先放上官網：使用者 2027-01-01 裁決（docs/65 第 34 項）。

- 伴奏的聲音是 App 自己算的：官網和弦譜那 8 小節，四種打法各一條（鼓＋貝斯），吉他是 App 內建的木吉他音色。assets/home/next/
- 鼓打在哪裡（畫面上的小直線）跟聲音同一份：assets/home/next/info.json
- 文字全部是草稿，等使用者看過。
"""
import json
from pathlib import Path

from site_icons import icon
from site_song import SONG, song_meta
from site_theme import esc

HERE = Path(__file__).resolve().parent
INFO = HERE / "assets" / "home" / "next" / "info.json"
STYLES = [("pop", "流行"), ("ballad", "抒情"), ("rock", "搖滾"), ("bossa", "Bossa")]
SPEEDS = [50, 75, 100]
PER_ROW = 4
# 對照表多一列、功能頁兩組各多一格
COMPARE_ROW = ("伴奏", "每首歌都能開、能對拍，打法固定", "換打法、換貝斯的彈法、調音量")
TILES = {"chords": [("music.note.list", "彈唱", "整頁大字譜跟著播放往下捲，按法圖就在下面，還能放慢來練")],
         "demo": [("slider.vertical.3", "伴奏", "按一下，鼓和貝斯照著和弦譜彈")]}


def rows(base: list[tuple]) -> list[tuple]:
    """對照表：伴奏接在「編曲軌數」後面。"""
    at = [r[0] for r in base].index("編曲軌數") + 1
    return base[:at] + [COMPARE_ROW] + base[at:]


def tiles(anchor: str, items: list[tuple]) -> list[tuple]:
    return items + TILES.get(anchor, [])


def backing(top, section) -> str:
    info = json.loads(INFO.read_text(encoding="utf-8"))
    bars = "".join(f"<li>{esc(c)}</li>" for c in SONG["bars"])
    styles = "".join(f'<button type="button" data-style="{k}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (k, n) in enumerate(STYLES))
    card = (f'<div data-backing data-loop="{info["loop"]}" data-hits="{esc(json.dumps({k: info["styles"][k]["hits"] for k, _ in STYLES}))}">'
            f'{top("data-bk-go", "只有一把吉他", "按下面那一列，加入伴奏")}'
            f'<ul class="bk-bars" aria-label="和弦譜">{bars}</ul>'
            f'<div class="lns"><div class="ln bk-gtr"><span class="ln-n">吉他</span><canvas data-peaks="{esc(json.dumps(info["guitar"]))}" aria-hidden="true"></canvas>'
            f'<span class="ln-i"><span class="has">{icon("speaker.wave.2.fill")}</span></span></div>'
            f'<button type="button" class="ln bk-band" data-bk-band aria-pressed="false" aria-label="伴奏"><span class="ln-n">伴奏</span>'
            f'<span class="bk-lane"><span class="bk-add">加入伴奏</span><canvas aria-hidden="true"></canvas></span>'
            f'<span class="ln-i"><span class="add">{icon("plus")}</span><span class="has">{icon("speaker.wave.2.fill")}</span></span></button></div>'
            f'<div class="bk-styles" role="group" aria-label="換一種打法">{styles}</div></div>')
    return section("backing", "按一下<br>鼓和貝斯就來了", "照著你寫的和弦譜彈。", card, flip=True,
                   extra='<p class="oc-fine">打開伴奏免費。換打法、換貝斯的彈法、調音量要 Pro。</p>')


def _rows(name: str, chords: list[str], start: int, lyric: bool) -> str:
    lines = [chords[i:i + PER_ROW] for i in range(0, len(chords), PER_ROW)]
    out = f'<h3>{name}</h3>'
    for n, line in enumerate(lines):
        cells = "".join(f'<button type="button" data-at="{start + n * PER_ROW + i}">{esc(c)}</button>' for i, c in enumerate(line))
        out += f'<div class="pa-row"><div class="pa-bars">{cells}</div>' + (f'<p data-lyric="{n}"></p>' if lyric else "") + "</div>"
    return out


def play_along(top, section) -> str:
    bars = SONG["bars"]; half = len(bars) // 2
    sheet = _rows("主歌", bars, 0, True) + _rows("副歌", bars[half:] + bars[:half], len(bars), False)
    speeds = "".join(f'<button type="button" data-speed="{s}" aria-pressed="{"true" if s == 100 else "false"}">{s}%</button>' for s in SPEEDS)
    card = (f'<div class="pa" data-along data-bpm="{SONG["bpm"]}">{top("data-pa-go", esc(song_meta()), "按播放，譜會自己往下捲")}'
            f'<div class="pa-body"><div class="pa-sheet" tabindex="0" aria-label="大字譜">{sheet}</div>'
            '<div class="pa-hand"><div class="pa-now"><b></b><svg viewBox="0 0 120 128" aria-hidden="true"></svg></div>'
            '<div class="pa-next"><small>下一個</small><b></b><svg viewBox="0 0 120 128" aria-hidden="true"></svg></div></div></div>'
            f'<div class="pa-speed" role="group" aria-label="播放速度">{speeds}</div></div>')
    return section("playalong", "大字譜<br>邊彈邊看", "手指按哪裡、下一個是什麼，都在同一頁。", card)


CSS = (HERE / "site_next.css").read_text(encoding="utf-8")
JS = "<script>" + (HERE / "site_next.js").read_text(encoding="utf-8") + "</script>"
