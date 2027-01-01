"""伴奏、彈唱兩段（功能在 App 1.2，docs/62 R388、R389）。1.2 還沒上架就先放上官網：使用者 2027-01-01 裁決（docs/65 第 34 項）。

- 伴奏的聲音是 App 自己算的：官網和弦譜那 8 小節，四種打法各一條（鼓＋貝斯），吉他是 App 內建的木吉他音色。assets/home/next/
- 鼓打在哪裡（畫面上的小直線）跟聲音同一份：assets/home/next/info.json
- 文字全部是草稿，等使用者看過。
"""
import json
from pathlib import Path

import site_arrange as arrange
from site_song import SONG
from site_theme import esc

HERE = Path(__file__).resolve().parent
INFO = HERE / "assets" / "home" / "next" / "info.json"
STYLES = [("pop", "流行"), ("ballad", "抒情"), ("rock", "搖滾"), ("bossa", "Bossa")]
SPEEDS = [50, 75, 100]
PER_ROW = 4
# 對照表多一列、功能頁兩組各多一格
COMPARE_ROW = ("伴奏", "每首歌都能開，鼓和貝斯的音量、對拍都能調", "換打法、換貝斯的彈法")
TILES = {"chords": [("music.note.list", "彈唱", "和弦譜放大，跟著播放往下捲，按法圖就在下面，還能放慢來練")],
         "demo": [("slider.vertical.3", "伴奏", "按一下，鼓和貝斯照著和弦譜彈")]}


def rows(base: list[tuple]) -> list[tuple]:
    """對照表：伴奏接在「編曲軌數」後面。"""
    at = [r[0] for r in base].index("編曲軌數") + 1
    return base[:at] + [COMPARE_ROW] + base[at:]


def tiles(anchor: str, items: list[tuple]) -> list[tuple]:
    return items + TILES.get(anchor, [])


def backing(section) -> str:
    info = json.loads(INFO.read_text(encoding="utf-8"))
    card = arrange.backing(info["guitar"], info["loop"], len(SONG["bars"]), {k: info["styles"][k]["hits"] for k, _ in STYLES}, STYLES)
    return section("backing", "按一下<br>鼓和貝斯就來了", "照著你寫的和弦譜彈。", card, flip=True,
                   extra='<p class="oc-fine">伴奏和音量免費。換打法、換貝斯的彈法要 Pro。</p>')


def _rows(name: str, chords: list[str], start: int, lyric: bool) -> str:
    lines = [chords[i:i + PER_ROW] for i in range(0, len(chords), PER_ROW)]
    out = f'<h3>{name}</h3>'
    for n, line in enumerate(lines):
        cells = "".join(f'<button type="button" data-at="{start + n * PER_ROW + i}">{esc(c)}</button>' for i, c in enumerate(line))
        out += f'<div class="pa-row"><div class="pa-bars">{cells}</div>' + (f'<p data-lyric="{n}"></p>' if lyric else "") + "</div>"
    return out


def play_along(playbar, section) -> str:
    bars = SONG["bars"]; half = len(bars) // 2
    sheet = _rows("主歌", bars, 0, True) + _rows("副歌", bars[half:] + bars[:half], len(bars), False)
    speeds = "".join(f'<button type="button" data-speed="{s}" aria-pressed="{"true" if s == 100 else "false"}">{s}%</button>' for s in SPEEDS)
    card = (f'<div class="pa" data-along data-bpm="{SONG["bpm"]}"><div class="pa-body"><div class="pa-sheet" tabindex="0" aria-label="和弦譜">{sheet}</div>'
            '<div class="pa-hand"><div class="pa-now"><b></b><svg viewBox="0 0 120 128" aria-hidden="true"></svg></div>'
            '<div class="pa-next"><small>下一個</small><b></b><svg viewBox="0 0 120 128" aria-hidden="true"></svg></div></div></div>'
            + playbar("data-along-bar", f'<div class="pa-speed" role="group" aria-label="播放速度">{speeds}</div>') + "</div>")
    return section("playalong", "看著譜彈唱<br>手不用離開琴", "和弦譜自己往下捲，下一個怎麼按也先給你看。", card)


CSS = (HERE / "site_next.css").read_text(encoding="utf-8")
JS = "<script>" + (HERE / "site_next.js").read_text(encoding="utf-8") + "</script>"
