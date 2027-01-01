"""首頁的效果器卡片：照 App 的「吉他／貝斯」效果器頁重畫（2027-01-01 使用者：「官網的效果器跟其他功能也太難用，你看一下 app 裡面」）。

- 排法照 RigPage 的 stacked：音色膠囊 → 整排器材 → 一次一顆大器材（左右滑） → 換型號 → 播放列與原音。
- 型號、旋鈕預設、顏色、現成音色：rig.json，由 App 的 RigCatalog／RigLooks／RigTones 匯出（web版/rig-engine/catalog）。
- 聲音：App 的效果器核心編成 wasm，在瀏覽器裡當場算（assets/rig/，web版/rig-engine/build.py）；底檔左聲道是還沒進效果器的琴、右聲道是其他樂器。
- 沒有放：監聽、錄音延遲（網頁上用不到）、木吉他（沒有合適的底檔）。
"""
import json
from pathlib import Path

from site_icons import icon
from site_theme import esc

HERE = Path(__file__).resolve().parent
INSTRUMENTS = ("electric", "bass")
LOOPS = {"electric": "guitar", "bass": "bass"}   # assets/rig/<名稱>.m4a
BPM, BEATS = 110, 16
FILES = ("engine.wasm", "worklet.js", *(f"{n}.m4a" for n in LOOPS.values()))


def _data() -> str:
    full = json.loads((HERE / "rig.json").read_text(encoding="utf-8"))
    heap = json.loads((HERE / "assets" / "rig" / "engine.json").read_text(encoding="utf-8"))["heap"]
    mine = [{**i, "loop": LOOPS[i["id"]]} for i in full["instruments"] if i["id"] in INSTRUMENTS]
    return json.dumps({**full, "instruments": mine, "heap": heap, "bpm": BPM, "beats": BEATS}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def card() -> str:
    return (f'<div class="rp" data-rp><script type="application/json">{_data()}</script>'
            f'<div class="rp-bar"><button type="button" class="rp-tone" aria-haspopup="listbox" aria-expanded="false" aria-label="音色"><i hidden></i><b></b>{icon("chevron.down")}</button><div class="rp-menu" role="listbox" aria-label="音色" hidden></div></div>'
            '<div class="rp-chain" role="group" aria-label="整排器材"><div></div></div>'
            '<div class="rp-stage"><div class="rp-track"></div></div>'
            '<div class="rp-strip" role="group" aria-label="換型號"><div></div></div>'
            f'<div class="rp-dock"><button type="button" class="ap-go" data-rp-go aria-label="播放" aria-pressed="false"><span class="p">{icon("play.fill")}</span><span class="s">{icon("stop.fill")}</span></button>'
            '<span class="rp-t">0:00</span><input type="range" min="0" max="1000" value="0" aria-label="播放位置"><span class="rp-d"></span>'
            f'<button type="button" class="rp-raw" aria-pressed="false">{icon("circle.lefthalf.filled")}{esc("原音")}</button></div></div>')


CSS = (HERE / "site_rig.css").read_text(encoding="utf-8")
JS = "<script>" + (HERE / "site_rig_art.js").read_text(encoding="utf-8") + "</script><script>" + (HERE / "site_rig.js").read_text(encoding="utf-8") + "</script>"
