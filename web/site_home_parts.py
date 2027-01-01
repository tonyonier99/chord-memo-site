"""首頁下半段：藝人範本、免費版與 Pro、常見問題（2026-12-31 改版）。"""
from site_compare import compare_table
from site_content import PRO_NAME, STORE_PRICE_NOTE
from site_theme import esc

FAQ = [
    ("團員也要裝 App 嗎？", "不用，傳出去的是一般音檔跟和弦譜圖片，在 LINE 點開就能聽、能看。"),
    ("手機裡一堆語音備忘錄，搬得過來嗎？", "搬得過來。先在語音備忘錄把錄音存到「檔案」，再從和弦備忘錄匯入就好。"),
    ("我不彈吉他，用得到嗎？", "錄音、疊軌、寫歌詞跟和弦都不需要吉他，和弦譜也能用鋼琴的聲音彈給你聽。"),
    ("鼓從哪裡來？", "按一下「加入伴奏」，鼓和貝斯就照著和弦譜彈。想用自己的鼓，也可以錄一軌，或匯入音檔。"),
    ("電吉他怎麼接手機？", "吉他插進錄音介面，再用 USB-C 線接到 iPhone 15 以後的機型，比較舊的 iPhone 要多一個 Lightning 轉接頭。彈的時候記得戴耳機。"),
    ("Pro 到期之後，歌會不見嗎？", "歌都還在，也都能播。最近動過的 6 首可以繼續改，其他的要等續訂才能再改。"),
]
FREE = ["寫 6 首歌", "錄音和靈感不限", "每首歌疊 2 軌", "和弦譜、調音器、節拍器", "12 個吉他和貝斯音色", "把整首歌傳給別人聽"]
PRO = ["歌不限首數", "每首歌疊 6 軌", "一鍵混音和母帶", "錄音室處理，把手機錄音整理乾淨", "自己換音箱、轉旋鈕、踩踏板", "每一軌分開匯出，帶回電腦做"]
PLANS = [("買斷", "NT$2,490", "付一次，一直能用", 1), ("年訂", "NT$1,290", "比月訂省 3 個月", 0), ("月訂", "NT$150", "", 0)]


def template_band() -> str:
    return ('<section class="st-band"><div class="sc-in"><div class="tp" data-reveal><img src="assets/templates/theres-nothing.jpg" alt="there\'s nothing… 封面">'
            '<div><h2>沒想法？先看看合作藝人怎麼寫歌</h2><p class="st-lead">下載藝人用和弦備忘錄做的歌，從靈感、錄音到編曲一步步拆開看。</p>'
            '<a class="btn ghost" href="templates/">看看藝人範本</a></div></div></div></section>')


def pro(show_prices: bool = True) -> str:
    li = lambda xs: "".join(f"<li>{esc(x)}</li>" for x in xs)
    plans = "".join(f'<div class="pl{" top" if t else ""}"><span>{n}</span><strong>{p}</strong><small>{s}</small></div>' for n, p, s, t in PLANS)
    price = f'<div class="pr-pl">{plans}</div>' if show_prices else f'<p class="pr-note">{esc(STORE_PRICE_NOTE)}</p>'
    return ('<section class="st-band"><div class="sc-in"><div class="st-head" data-reveal><h2>先免費寫 6 首，不夠用再買 Pro</h2></div>'
            f'<div class="pr-two"><div class="pr-c"><h3>免費版</h3><ul>{li(FREE)}</ul></div><div class="pr-c pro"><h3>{PRO_NAME}</h3><ul>{li(PRO)}</ul></div></div>'
            f'{price}<details class="pr-all"><summary>看完整對照表</summary><div class="pb-table">{compare_table(PRO_NAME)}</div></details></div></section>')


def faq() -> str:
    rows = "".join(f'<details{" open" if i == 0 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(FAQ))
    return f'<section class="st-band"><div class="sc-in fq"><h2>常見問題</h2>{rows}</div></section>'


CSS = """
.tp { background:var(--card); border-radius:28px; padding:1.5rem; display:grid; gap:1.4rem; align-items:center; } .tp img { width:100%; max-width:240px; border-radius:16px; } .tp h2 { font-size:clamp(1.4rem,3vw,1.9rem); font-weight:800; line-height:1.35; } .tp .btn { margin-top:1.2rem; }
@media (min-width:760px) { .tp { grid-template-columns:240px 1fr; gap:2.4rem; padding:2rem 2.4rem; } }
.pr-two { display:grid; gap:1rem; margin-top:2rem; } .pr-c { background:var(--card); border-radius:28px; padding:1.6rem 1.5rem; } .pr-c h3 { font-size:1.2rem; font-weight:800; } .pr-c ul { list-style:none; display:grid; gap:0.55rem; margin-top:0.9rem; } .pr-c li { padding-left:1.5rem; position:relative; line-height:1.6; }
.pr-c li::before { content:""; position:absolute; left:2px; top:.42em; width:10px; height:6px; border-left:2.5px solid #8E8E93; border-bottom:2.5px solid #8E8E93; transform:rotate(-45deg); } .pr-c.pro { background:var(--accent); color:#fff; } .pr-c.pro li::before { border-color:#fff; }
.pr-pl { display:grid; gap:0.8rem; margin-top:1rem; } .pl { background:var(--card); border-radius:22px; padding:1.1rem 1.3rem; display:grid; grid-template-columns:auto 1fr; align-items:baseline; gap:0 1rem; } .pl span { font-weight:700; } .pl strong { text-align:right; font-size:1.5rem; font-variant-numeric:tabular-nums; } .pl small { grid-column:1/-1; color:var(--sub); font-size:0.9rem; min-height:1.3em; } .pl.top { box-shadow:inset 0 0 0 2px var(--accent); }
@media (min-width:760px) { .pr-two { grid-template-columns:1fr 1fr; } .pr-pl { grid-template-columns:1.2fr 1fr 1fr; } }
.pr-all { margin-top:1rem; } .pr-all summary, .fq summary { cursor:pointer; font-weight:700; } .pr-all summary { text-align:center; color:var(--accent-ink); padding:0.8rem; }
.fq { max-width:760px; } .fq h2 { font-size:clamp(1.6rem,3.6vw,2.3rem); font-weight:800; text-align:center; margin-bottom:1.4rem; } .fq details { border-bottom:1px solid var(--line); padding:1rem 0.2rem; } .fq summary { font-size:1.08rem; } .fq p { color:var(--sub); margin-top:0.5rem; line-height:1.8; }
.pr-note { color:var(--sub); text-align:center; margin-top:1.2rem; }
"""
