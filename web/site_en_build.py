"""英文版各頁（/en/ 底下；網址規則與翻譯方式見 site_i18n.py，字在 site_en_text.py，法務三頁的原稿在 web版/en/*.md）。

首頁照中文首頁的段落（site_one.py），少了「藝人範本」那段（英文版沒有範本、創作者頁）。
"""
from pathlib import Path

from site_app_screens import pane_phone, stage
from site_bands import BANDS_CSS, app_scripts
from site_en_text import (
    CATALOG_HOME, CATALOG_PAGES, CATALOG_PHONE, EN_APP_JS, EN_DATA_NAMES, EN_HERO_JS, EN_NEXT_JS, EN_ONE_JS, EN_PAGES, EN_STEPS_JS, EN_TAGLINE,
    EN_TAKE, EN_TOOL_CARDS_JS,
)
import site_one
from site_home_pro import HOME_PRO_CSS
from site_home_steps import STEPS_CSS
from site_home_steps_js import STEPS_JS
from site_home_style import HOME_CSS, HOME_JS
from site_i18n import EN, EN_DIR, deepen_assets, leftover_cjk, replace_exact, translate_html
from site_legal import LEGAL_CSS, legal_body, read_markdown
from site_motion import MOTION_CSS, MOTION_JS
from site_pages import PAGES_CSS, PRICING_PATH, download_body, features_body, pricing_body
from site_showcase import SHOWCASE_CSS
from site_song import SONG
from site_store_home import WELCOME_CSS
from site_theme import page
from site_tool_cards import TOOL_CARDS_CSS, TOOL_CARDS_JS

COMMON_CSS = MOTION_CSS + SHOWCASE_CSS
LEGAL_SOURCES = [("privacy", "privacy.md"), ("terms", "terms.md"), ("support", "support.md")]
_PHONE_SLOT = "<!--en-phone-->"
_EN_ONE_CSS = """
/* 英文句子比中文長：首屏標題允許換行、字小一點 */
.oc-hero h1 { text-wrap:balance; white-space:normal; font-size:clamp(1.7rem,7vw,3rem); }
@media (min-width:900px) { .oc-hero h1 { font-size:min(2.6rem,3.3vw); } #stack h2 { font-size:min(2.1rem,2.7vw); } }
.mx li { grid-template-columns:3.8rem 38px 38px 1fr; }
@media (max-width:560px) { .mx li { grid-template-columns:3.7rem 34px 34px 1fr; } }
"""
_EN_BAR_CSS = "\n.pb-row { grid-template-columns:3.4rem 1fr 4.9rem; }\n"  # Unlimited 比「不限」長，數字那一欄加寬


def _translated(html: str, catalog: dict[str, str], where: str) -> str:
    out = translate_html(html, catalog)
    missing = leftover_cjk(out)
    if missing:
        raise ValueError(f"英文版{where}還有沒翻到的中文（補進 site_en_text.py）：" + "／".join(missing))
    return out


def home_body_en() -> str:
    """中文首頁的段落（少了藝人範本、不寫台幣價格）換成英文；示範手機另外翻好再放回。"""
    phone = stage(pane_phone(SONG, "錄音", "record", ""), note="")
    zh = site_one.body(templates=False, show_prices=False)
    if phone not in zh:
        raise ValueError("英文首頁：找不到錄音那支示範手機（site_one.record 改過？）")
    phone_en = _translated(stage(pane_phone({**SONG, "take": EN_TAKE}, "錄音", "record", ""), note=""), CATALOG_PHONE, "錄音那支手機")
    body = _translated(zh.replace(phone, _PHONE_SLOT, 1), CATALOG_HOME, "首頁").replace(_PHONE_SLOT, phone_en)
    body = body.replace('<br class="br-d">', ' <br class="br-d">')  # 手機上不換行時，英文兩段之間要有空格
    for name, name_en in EN_DATA_NAMES.items():
        body = body.replace(f'data-name="{name}"', f'data-name="{name_en}"')
    return deepen_assets(body)


def build_home_en(write) -> Path:
    title, desc = EN_PAGES["home"]
    tail = (MOTION_JS + replace_exact(app_scripts("../"), EN_APP_JS, "示範手機程式")
            + replace_exact(HOME_JS, EN_HERO_JS, "首屏和弦卡程式")
            + replace_exact(TOOL_CARDS_JS, EN_TOOL_CARDS_JS, "工具卡程式")
            + replace_exact(STEPS_JS, EN_STEPS_JS, "編曲與和弦譜程式")
            + deepen_assets(replace_exact(site_one.JS, EN_ONE_JS + EN_NEXT_JS, "首頁卡片程式")))
    css = COMMON_CSS + BANDS_CSS + HOME_CSS + WELCOME_CSS + TOOL_CARDS_CSS + STEPS_CSS + HOME_PRO_CSS + _EN_BAR_CSS + site_one.CSS + _EN_ONE_CSS
    html = page(title, desc, home_body_en(), root="../", path=EN_DIR, section="home", extra_css=css, tail=tail, lang=EN)
    return write(f"{EN_DIR}index.html", html)


def _simple(write, key: str, path: str, body: str, section: str) -> Path:
    title, desc = EN_PAGES[key]
    body_en = deepen_assets(_translated(body, CATALOG_PAGES, f"「{title}」頁"))
    html = page(title, desc, body_en, root="../../", path=EN_DIR + path, section=section,
                extra_css=COMMON_CSS + PAGES_CSS, tail=MOTION_JS, lang=EN)
    return write(f"{EN_DIR}{path}index.html", html)


def build_legal_en(write, en_dir: Path, slug: str, filename: str) -> Path:
    meta, body = read_markdown(en_dir / filename)
    html = page(meta.get("title", slug), EN_TAGLINE, _translated(legal_body(meta, body), {}, f"{filename}"), root="../../", path=f"{EN_DIR}{slug}/",
                section=slug, extra_css=COMMON_CSS + LEGAL_CSS, lang=EN)
    return write(f"{EN_DIR}{slug}/index.html", html)


def build_en_pages(write, en_dir: Path) -> list[Path]:
    """write(相對路徑, html) → 寫好的檔；en_dir＝英文法務原稿資料夾（web版/en/）。"""
    return [build_home_en(write),
            _simple(write, "features", "features/", features_body("../"), "features"),
            _simple(write, "pricing", PRICING_PATH, pricing_body("../", show_prices=False), "pricing"),
            _simple(write, "download", "download/", download_body("../", show_prices=False), "download"),
            *[build_legal_en(write, en_dir, slug, name) for slug, name in LEGAL_SOURCES]]
