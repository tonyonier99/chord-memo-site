"""功能頁（清單在 site_features.py）、價格頁、下載頁、404。"""
from site_content import (
    APP_NAME, APP_STORE_URL, CONTACT_EMAIL, FREE_TIER,
    PRO_NAME, PRO_PLANS, PRO_PRICES, REQUIREMENT, STORE_PLACEHOLDER, STORE_PRICE_NOTE, TAGLINE,
)
from site_compare import COMPARE_CSS, compare_table
from site_features import FEATURES_CSS, feature_list
from site_theme import esc

PAGES_CSS = COMPARE_CSS + FEATURES_CSS + """
.pg-head { padding:3rem 0 1.4rem; text-align:center; background:var(--hero); }
.pg-head h1 { font-size:clamp(1.9rem,4.4vw,2.7rem); font-weight:800; line-height:1.3; }
.pg-head p { color:var(--sub); margin:0.6rem auto 0; max-width:38rem; font-size:1.05rem; }
/* 頁內跳轉（站長 11-13 嫌膠囊鈕醜）→ Apple 式的一排藍字連結，不加底色外框 */
.jump { display:flex; flex-wrap:wrap; justify-content:center; column-gap:1.6rem; row-gap:0.3rem; margin-top:1.1rem; }
.jump a { color:var(--accent-ink); font-size:1rem; font-weight:400; min-height:40px; display:inline-flex; align-items:center; }
.jump a:hover { text-decoration:underline; }
.points { list-style:none; margin-top:1.2rem; display:grid; gap:0.6rem; }
.points li { padding-left:1.5rem; position:relative; font-size:1.02rem; line-height:1.7; }
.points li::before { content:""; position:absolute; left:0.1rem; top:0.58em; width:0.62rem; height:0.62rem; border-radius:50%;
  background:var(--accent-soft); box-shadow:inset 0 0 0 3px var(--accent); }
section[id] { scroll-margin-top:84px; }
.pro-box { max-width:880px; margin:2rem auto 0; padding:1.6rem 1.5rem; }
.pro-box h3 { font-size:1.05rem; margin-top:1.2rem; }
.pro-box h3:first-child { margin-top:0; }
.pro-box p, .pro-box dd { color:var(--sub); }
.pro-box dl { display:grid; gap:0.8rem; margin-top:0.6rem; }
.pro-box dt { font-weight:700; }
.price-row { display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:0.7rem; margin-top:0.8rem; }
.price-row div { background:var(--bg); border:1px solid var(--line); border-radius:14px; padding:0.8rem 0.9rem; }
.price-row b { display:block; font-size:0.9rem; } .price-row strong { display:block; font-size:1.35rem; margin-top:0.2rem; }
.price-row small { color:var(--sub); font-size:0.82rem; }
.pro-link { justify-content:center; }
.pricing { padding-bottom:clamp(3.5rem,8vw,6rem); }
.dl-card { max-width:680px; margin:2rem auto 0; padding:2rem 1.5rem; text-align:center; }
.dl-card img { width:112px; height:112px; border-radius:26px; margin:0 auto 1rem; box-shadow:var(--shadow); }
.dl-card h2 { font-size:1.5rem; }
.dl-card .sc-actions { justify-content:center; }
.dl-meta { margin-top:1.4rem; display:grid; gap:0.35rem; color:var(--sub); font-size:0.94rem; text-wrap:balance; }
.nf { text-align:center; padding:5rem 16px 3rem; }
.nf h1 { font-size:clamp(1.8rem,4vw,2.4rem); }
.nf p { color:var(--sub); margin-top:0.6rem; }
.nf .sc-actions { justify-content:center; }
"""


def price_line() -> str:
    """下載頁一行版：月訂 NT$150・年訂 NT$1,290・永久版 NT$2,490。"""
    return "・".join(f"{name.removeprefix(PRO_NAME).strip()} {price}" for name, price, _ in PRO_PRICES)


def price_row() -> str:
    cells = "".join(f"<div><b>{esc(n)}</b><strong>{esc(p)}</strong><small>{esc(note)}</small></div>" for n, p, note in PRO_PRICES)
    return f'<div class="price-row">{cells}</div>'


PRICING_TITLE = "價格"  # 站長 2026-12-14：價格獨立一頁；選單、頁名、功能頁的連結都用這兩個字
PRICING_PATH = "pricing/"


def pro_link_band(root: str) -> str:
    """功能頁尾：Pro 一句話＋連到價格頁（對照表與價格搬到價格頁）。"""
    return (f'<section class="sc-band tint" id="pro"><div class="sc-in"><div class="sc-sec-head" data-reveal>'
            f'<h2>{esc(PRO_NAME)}</h2><p>{esc(PRO_PLANS)}</p></div>'
            f'<div class="sc-actions pro-link" data-reveal><a class="btn" href="{root}{PRICING_PATH}">{esc(PRICING_TITLE)}</a></div>'
            '</div></section>')


def features_body(root: str) -> str:
    """站長 2026-11-12：功能頁改成完整功能清單、不放手機（site_features.py）。"""
    return feature_list(pro_link_band(root), f'<a href="{root}{PRICING_PATH}">{esc(PRICING_TITLE)}</a>', root)


def pricing_body(root: str, show_prices: bool = True) -> str:
    """價格頁：免費版那句、免費版與 Pro 對照、三個方案的價格（文案都是原本功能頁尾的，沒有新寫）。"""
    return (f'<section class="pg-head"><div class="sc-in"><h1>{esc(PRICING_TITLE)}</h1><p>{esc(PRO_PLANS)}</p></div></section>'
            f'<div class="sc-in pricing"><div class="card pro-box" data-reveal><h3>{esc(PRICING_TITLE)}</h3>{price_row() if show_prices else f"<p>{esc(STORE_PRICE_NOTE)}</p>"}'
            f'<h3>免費版</h3><p>{esc(FREE_TIER)}</p>'
            f'<h3>免費版與 Pro 對照</h3>{compare_table(PRO_NAME)}</div></div>')


def store_button() -> str:
    if APP_STORE_URL:
        return f'<a class="btn" href="{esc(APP_STORE_URL)}" rel="noopener">在 App Store 下載</a>'
    return f'<span class="btn placeholder" aria-disabled="true">{esc(STORE_PLACEHOLDER)}</span>'


def download_body(root: str, show_prices: bool = True) -> str:
    return (
        f'<section class="pg-head"><div class="sc-in"><h1>下載 {esc(APP_NAME)}</h1><p>{esc(TAGLINE)}</p></div></section>'
        f'<div class="sc-in"><div class="card dl-card" data-reveal>'
        f'<img src="{root}assets/app-icon.png" alt="{esc(APP_NAME)} App 圖示" width="112" height="112">'
        f'<h2>{esc(APP_NAME)}</h2><div class="sc-actions">{store_button()}</div>'
        f'<div class="dl-meta"><span>支援裝置：{esc(REQUIREMENT)}</span>'
        f'<span>{esc(PRO_PLANS)}</span>'
        f'<span>{esc(price_line() if show_prices else STORE_PRICE_NOTE)}</span>'
        f'<span><a href="{root}support/">有問題或建議，歡迎聯絡我們。</a>'
        f' <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></span>'
        '</div></div></div>'
    )


def not_found_body(root: str) -> str:
    return ('<section class="nf"><h1>找不到這一頁</h1>'
            f'<div class="sc-actions"><a class="btn" href="{root}">回首頁</a>'
            f'<a class="btn ghost" href="{root}support/">支援</a></div></section>')
