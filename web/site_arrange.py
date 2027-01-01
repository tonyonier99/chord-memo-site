"""首頁疊錄、伴奏、混音三張卡：照 App 編曲頁的排法重畫（2027-01-01 使用者：「官網的效果器跟其他功能也太難用，你看一下 app 裡面」）。

- 排法照編曲頁：回開頭、播放、時間 → 一張白卡：小節尺、一軌一列（名稱、喇叭、S、波形）、加入伴奏、總軌（混音、母帶、輸出電平）。
- 疊錄那張一打開四軌都在，自己按 S 聽（2027-01-02 使用者：「這裡應該要一開始就全都有 然後給他們自己 s 就好」）。
- 放著沒畫的：錄音、FX、⋯、放大縮小、加一軌、復原（網頁上按了沒有東西可以開，不放假按鈕）。
- 混音、母帶是示意：把四軌音量調好、整體壓過再放大，不是 App 的處理。
"""
import json
from pathlib import Path

from site_icons import icon
from site_theme import esc

HERE = Path(__file__).resolve().parent


def _transport() -> str:
    return (f'<div class="ar-top"><button type="button" class="ar-head" data-ar-zero aria-label="回到開頭">{icon("backward.end.fill")}</button>'
            f'<button type="button" class="ap-go" data-ar-go aria-label="播放" aria-pressed="false"><span class="p">{icon("play.fill")}</span><span class="s">{icon("stop.fill")}</span></button>'
            '<span class="ar-t"><b>0:00</b> / <span></span></span><p class="ar-note" aria-live="polite"></p></div>')


def _ruler(bars: int) -> str:
    ticks = "".join(f'<i style="left:{i / bars * 100:.3f}%">{i + 1}</i>' for i in range(bars))
    return f'<div class="ar-r"><div class="ar-h"></div><div class="ar-w">{ticks}</div></div>'


def _lane(name: str, peaks: list[int] | None, key: str, hidden: bool = False) -> str:
    wave = f'<canvas data-peaks="{esc(json.dumps(peaks))}" aria-hidden="true"></canvas>' if peaks else '<span class="ar-part">主歌</span><canvas aria-hidden="true"></canvas>'
    return (f'<div class="ar-l" data-lane="{key}" data-name="{name}"{" hidden" if hidden else ""}><div class="ar-h"><b>{name}</b><span>'
            f'<button type="button" class="ar-mute" data-mute aria-pressed="false" aria-label="{name}靜音"><span class="has">{icon("speaker.wave.2.fill")}</span><span class="no">{icon("speaker.slash.fill")}</span></button>'
            f'<button type="button" class="ar-s" data-solo aria-pressed="false" aria-label="只聽{name}">S</button></span></div><div class="ar-w">{wave}</div></div>')


def _master() -> str:
    return ('<div class="ar-l ar-m"><div class="ar-h"><b>總軌</b><span><button type="button" class="ar-k" data-ar-mix aria-pressed="false">混音</button>'
            '<button type="button" class="ar-k" data-ar-master aria-pressed="false">母帶</button></span></div>'
            '<div class="ar-w"><i class="ar-v"><u></u></i><i class="ar-v"><u></u></i><small>輸出</small></div></div>')


def _card(kind: str, loop: float, rows: str, bars: int, foot: str = "", after: str = "", extra: str = "") -> str:
    return (f'<div class="ar" data-ar="{kind}" data-loop="{loop}"{extra}>{_transport()}<div class="ar-c"><div class="ar-z">{_ruler(bars)}{rows}<div class="ar-p" aria-hidden="true"></div></div>{foot}</div>{after}</div>')


def stack(lanes: list[tuple[str, str, list[int]]], loop: float, bars: int) -> str:
    return _card("stack", loop, "".join(_lane(n, p, k) for k, n, p in lanes), bars)


def mix(lanes: list[tuple[str, str, list[int]]], loop: float, bars: int) -> str:
    return _card("mix", loop, "".join(_lane(n, p, k) for k, n, p in lanes), bars, foot=_master())


def backing(peaks: list[int], loop: float, bars: int, hits: dict, styles: list[tuple[str, str]]) -> str:
    add = f'<button type="button" class="ar-b" data-ar-band>{icon("plus.circle.fill")}加入伴奏</button>'
    picks = "".join(f'<button type="button" data-style="{k}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (k, n) in enumerate(styles))
    vols = "".join(f'<label><span>{n}</span><input type="range" min="0" max="100" value="100" data-vol="{i}" aria-label="{n}音量"></label>' for i, n in enumerate(("鼓", "貝斯")))
    panel = f'<div class="ar-panel"><div class="ar-row"><span>樣式</span><div class="ar-seg" role="group" aria-label="鼓的樣式">{picks}</div></div>{vols}</div>'
    return _card("backing", loop, _lane("吉他", peaks, "guitar") + _lane("伴奏", None, "band", hidden=True), bars, foot=add, after=panel, extra=f' data-hits="{esc(json.dumps(hits))}"')


CSS = (HERE / "site_arrange.css").read_text(encoding="utf-8")
JS = "<script>" + (HERE / "site_arrange.js").read_text(encoding="utf-8") + "</script>"
