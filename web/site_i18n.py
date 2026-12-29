"""中英雙語的共用規則（英文版 2026-12-21 加）。

網址：英文頁＝中文頁同一個路徑前面加 en/（/support/ → /en/support/），中文網址完全不變（App 1.0 的連結指向中文網址）。
只有 PAIRED 裡的頁有英文版；創作者、範本、404 只有中文，那幾頁不放語言切換、不放 hreflang。

英文頁的內文由中文頁的產生函式產出，再用 site_en_text 的對照表逐段換成英文：
- translate_html：只換「整段文字」與 aria-label／alt／title 這類屬性的整個值，對照表裡找不到的中文原樣留著；
- leftover_cjk：換完還看得到的中文（不含 style、script、data-* 屬性）→ 產生器停下並列出，英文頁不會漏翻。
"""
import re
from html import escape

EN = "en"
EN_DIR = "en/"
ZH_HTML_LANG = "zh-Hant"
# 有英文版的中文頁（站根下的路徑）
PAIRED = ["", "features/", "pricing/", "download/", "support/", "privacy/", "terms/"]

SWITCH_CSS = """
.lang-sw { color:var(--sub); font-weight:600; font-size:0.9rem; white-space:nowrap; }
.lang-sw:hover { color:var(--ink); text-decoration:none; }
/* 手機：語言切換跟選單同一列、靠右，第一列（名稱、喇叭、下載）不會被擠到換行 */
@media (max-width:700px) { .site-nav { width:auto; } .lang-sw { order:2; margin-left:auto; } }
"""

_CJK = re.compile(r"[　-〿㐀-鿿＀-￯]")
_TEXT = re.compile(r">([^<]+)<")
_ATTR = re.compile(r'\b(aria-label|alt|title|placeholder)="([^"]*)"')
_SKIP = re.compile(r"<(style|script)\b.*?</\1>", re.S)
_ASSET = re.compile(r"(?<![\w/.-])((?:\.\./)*)assets/")


def zh_path(path: str) -> str:
    """英文頁路徑 → 對應的中文頁路徑（"en/support/" → "support/"）。"""
    return path.removeprefix(EN_DIR)


def is_paired(path: str | None) -> bool:
    return path is not None and zh_path(path) in PAIRED


def hreflang_links(site_url: str, path: str) -> str:
    """兩種語言都列（含自己），x-default 指中文頁。"""
    zh = site_url + zh_path(path)
    en = site_url + EN_DIR + zh_path(path)
    return (f'<link rel="alternate" hreflang="{ZH_HTML_LANG}" href="{escape(zh)}">'
            f'<link rel="alternate" hreflang="en" href="{escape(en)}">'
            f'<link rel="alternate" hreflang="x-default" href="{escape(zh)}">')


def switch_link(root: str, path: str, lang: str) -> str:
    """root＝回到站根的前綴。中文頁放「English」連到英文頁；英文頁放「中文」連回中文頁。"""
    if lang == EN:
        return f'<a class="lang-sw" href="{root}{zh_path(path)}" hreflang="{ZH_HTML_LANG}" lang="{ZH_HTML_LANG}">中文</a>'
    return f'<a class="lang-sw" href="{root}{EN_DIR}{path}" hreflang="en" lang="en">English</a>'


def translate_html(html: str, catalog: dict[str, str]) -> str:
    """把整段文字、整個屬性值換成英文；style、script 裡面不動。對照表寫原文，這裡照 HTML 跳脫後比對與寫入。"""
    texts = {escape(k, quote=False): escape(v, quote=False) for k, v in catalog.items()}
    attrs = {escape(k): escape(v) for k, v in catalog.items()}

    def text(m: re.Match) -> str:
        raw = m.group(1)
        key = raw.strip()
        return ">" + raw.replace(key, texts[key]) + "<" if key in texts else m.group(0)

    def attr(m: re.Match) -> str:
        value = m.group(2)
        return f'{m.group(1)}="{attrs[value]}"' if value in attrs else m.group(0)

    parts, last = [], 0
    for block in _SKIP.finditer(html):
        parts += [_ATTR.sub(attr, _TEXT.sub(text, html[last:block.start()])), block.group(0)]
        last = block.end()
    parts.append(_ATTR.sub(attr, _TEXT.sub(text, html[last:])))
    return "".join(parts)


def leftover_cjk(html: str) -> list[str]:
    """看得到的中文：文字與 aria-label／alt／title（style、script、data-* 不算）。"""
    visible = _SKIP.sub("", html)
    found = [t.strip() for t in _TEXT.findall(visible) if _CJK.search(t)]
    found += [v for _, v in _ATTR.findall(visible) if _CJK.search(v)]
    return list(dict.fromkeys(found))


def replace_exact(source: str, pairs: list[tuple[str, str]], where: str) -> str:
    """程式碼片段（JS）裡的字：每一組都必須找得到，找不到就停下（中文版改了字、英文沒跟上）。"""
    out = source
    for zh, en in pairs:
        if zh not in out:
            raise ValueError(f"{where}：找不到要換成英文的「{zh}」（中文版改過字？請更新 site_en_text.py）")
        out = out.replace(zh, en)
    return out


def deepen_assets(html: str) -> str:
    """英文頁比中文頁深一層（多了 en/）：素材網址多加一個 ../，素材只放一份在站根的 assets/。"""
    return _ASSET.sub(lambda m: "../" + m.group(1) + "assets/", html)
