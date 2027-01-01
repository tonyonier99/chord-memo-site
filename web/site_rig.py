"""首頁的效果器卡片：照 App 的「吉他／貝斯」效果器頁重畫（2027-01-01 使用者：「官網的效果器跟其他功能也太難用，你看一下 app 裡面」）。

- 排法照 RigPage 的 stacked：音色膠囊 → 整排器材 → 一次一顆大器材（左右滑） → 換型號 → 播放列與原音。
- 型號、旋鈕預設、顏色、現成音色：rig.json，由 App 的 RigCatalog／RigLooks／RigTones 匯出（web版/rig-engine/catalog）。
- 聲音：App 的效果器核心編成 wasm，在瀏覽器裡當場算（assets/rig/，web版/rig-engine/build.py）；每個音色一段樂器獨奏（rig_loops.json），檔案是還沒進效果器的琴，單聲道；素材出處見 credits()。
- 三種樂器各自的器材與彈法（2027-01-01 使用者：「不同樂器的效果器要聽到不一樣的吧，你應該分三個樂器去設計，彈奏方式也要變化」）；切換鈕照 App 音色清單上面那一排。
- 沒有放：監聽、錄音延遲（網頁上用不到）。
"""
import json
from pathlib import Path

from site_icons import icon
from site_theme import esc

HERE = Path(__file__).resolve().parent
LOOPS = json.loads((HERE / "rig_loops.json").read_text(encoding="utf-8"))   # assets/rig/<音色>.m4a
FILES = ("engine.wasm", "worklet.js", *(f"{n}.m4a" for n in LOOPS))


def _rig() -> dict:
    return json.loads((HERE / "rig.json").read_text(encoding="utf-8"))


def _data() -> str:
    full = _rig()
    heap = json.loads((HERE / "assets" / "rig" / "engine.json").read_text(encoding="utf-8"))["heap"]
    missing = [t["id"] for i in full["instruments"] for t in i["tones"] if t["id"] not in LOOPS]
    if missing:
        raise SystemExit(f"這些音色還沒有試聽的曲子：{missing}")
    return json.dumps({**full, "heap": heap, "loops": LOOPS}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def card() -> str:
    tabs = "".join(f'<button type="button" aria-pressed="{str(n == 0).lower()}">{esc(i["title"])}</button>' for n, i in enumerate(_rig()["instruments"]))
    return (f'<div class="rp" data-rp><script type="application/json">{_data()}</script><div class="ar-seg rp-ins" role="group" aria-label="樂器">{tabs}</div>'
            f'<div class="rp-bar"><button type="button" class="rp-tone" aria-haspopup="listbox" aria-expanded="false" aria-label="音色"><i hidden></i><b></b>{icon("chevron.down")}</button><div class="rp-menu" role="listbox" aria-label="音色" hidden></div></div>'
            '<div class="rp-chain" role="group" aria-label="整排器材"><div></div></div>'
            '<div class="rp-stage"><div class="rp-track"></div></div>'
            '<div class="rp-strip" role="group" aria-label="換型號"><div></div></div>'
            f'<div class="rp-dock"><button type="button" class="ap-go" data-rp-go aria-label="播放" aria-pressed="false"><span class="p">{icon("play.fill")}</span><span class="s">{icon("stop.fill")}</span></button>'
            '<span class="rp-t">0:00</span><input type="range" min="0" max="1000" value="0" aria-label="播放位置"><span class="rp-d"></span>'
            f'<button type="button" class="rp-raw" aria-pressed="false">{icon("circle.lefthalf.filled")}{esc("原音")}</button></div></div>')


# 素材出處：CC BY 4.0 要標名稱、作者、授權、有沒有改過；貝斯是 CC0，一起寫清楚
SOURCES = (("EGFxSet", "https://zenodo.org/records/7044411"), ("GuitarSet", "https://zenodo.org/records/3371780"),
           ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/"), ("Growlybass", "https://github.com/sfzinstruments/karoryfer.growlybass"))


def credits() -> str:
    eg, gs, by, gb = (f'<a href="{u}" rel="noopener">{n}</a>' for n, u in SOURCES)
    return (f'<p class="rp-src"><span>試聽的琴聲</span> {eg}<span>（電吉他，Hegel Pedroza 等）</span>{gs}<span>（木吉他，Qingyang Xi 等）</span>{by}<span>，剪接並加上效果</span>'
            f'<br>{gb}<span>（貝斯，Karoryfer，CC0）</span></p>')


CSS = (HERE / "site_rig.css").read_text(encoding="utf-8")
JS = "<script>" + (HERE / "site_rig_art.js").read_text(encoding="utf-8") + "</script><script>" + (HERE / "site_rig.js").read_text(encoding="utf-8") + "</script>"
