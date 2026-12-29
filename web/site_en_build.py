"""英文版各頁（/en/ 底下；網址規則與翻譯方式見 site_i18n.py，字在 site_en_text.py，法務三頁的原稿在 web版/en/*.md）。

首頁照中文首頁的段落，少了「藝人範本」那張卡（英文版沒有範本、創作者頁）；
「錄一段」那支示範手機是 App 畫面的重畫，跟 App 截圖一樣先沿用中文，等英文截圖做好再換。
"""
from pathlib import Path

from site_app_screens import pane_phone, stage
from site_bands import BANDS_CSS, app_scripts
from site_en_text import (
    CATALOG_HOME, CATALOG_PAGES, EN_APP_JS, EN_HERO_JS, EN_PAGES, EN_STEPS_JS, EN_TAGLINE, EN_TOOL_CARDS_JS,
)
from site_home import hero, pro_section, steps, tools
from site_home_pro import HOME_PRO_CSS
from site_home_steps import STEPS_CSS
from site_home_steps_js import STEPS_JS
from site_home_style import HOME_CSS, HOME_JS
from site_i18n import EN, EN_DIR, deepen_assets, leftover_cjk, replace_exact, translate_html
from site_legal import LEGAL_CSS, legal_body, read_markdown
from site_motion import MOTION_CSS, MOTION_JS
from site_pages import PAGES_CSS, PRICING_PATH, download_body, features_body, pricing_body
from site_showcase import SHOWCASE_CSS, final_cta
from site_song import SONG
from site_store_home import WELCOME_CSS
from site_theme import page
from site_tool_cards import TOOL_CARDS_CSS, TOOL_CARDS_JS

COMMON_CSS = MOTION_CSS + SHOWCASE_CSS
LEGAL_SOURCES = [("privacy", "privacy.md"), ("terms", "terms.md"), ("support", "support.md")]
_PHONE_SLOT = "<!--en-phone-->"
_EN_BAR_CSS = "\n.pb-row { grid-template-columns:3.4rem 1fr 4.9rem; }\n"  # Unlimited 比「不限」長，數字那一欄加寬


def _translated(html: str, catalog: dict[str, str], where: str) -> str:
    out = translate_html(html, catalog)
    missing = leftover_cjk(out)
    if missing:
        raise ValueError(f"英文版{where}還有沒翻到的中文（補進 site_en_text.py）：" + "／".join(missing))
    return out


def home_body_en() -> str:
    """中文首頁的段落（hero、四步、工具、免費版與 Pro、收尾）換成英文；示範手機原樣放回。"""
    phone = stage(pane_phone(SONG, "錄音", "record", ""), note="")
    zh = hero() + steps() + tools() + pro_section(show_prices=False) + final_cta("")
    if phone not in zh:
        raise ValueError("英文首頁：找不到「錄一段」的示範手機（site_home._visual 改過？）")
    body = _translated(zh.replace(phone, _PHONE_SLOT, 1), CATALOG_HOME, "首頁").replace(_PHONE_SLOT, phone)
    return deepen_assets('<div class="studio">' + body + "</div>")


def build_home_en(write) -> Path:
    title, desc = EN_PAGES["home"]
    tail = (MOTION_JS + replace_exact(app_scripts("../"), EN_APP_JS, "示範手機程式")
            + replace_exact(HOME_JS, EN_HERO_JS, "首屏和弦卡程式")
            + replace_exact(TOOL_CARDS_JS, EN_TOOL_CARDS_JS, "工具卡程式")
            + replace_exact(STEPS_JS, EN_STEPS_JS, "編曲與和弦譜程式"))
    css = COMMON_CSS + BANDS_CSS + HOME_CSS + WELCOME_CSS + TOOL_CARDS_CSS + STEPS_CSS + HOME_PRO_CSS + _EN_BAR_CSS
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
