#!/usr/bin/env python3
"""紹介サイトとプライバシーポリシー・利用規約・特商法・資金決済法のページを全言語まとめて作り直す。

  使い方（monster_soccer フォルダで）: python misc/monster_soccer_main/tools/build_privacy.py

元の文章:
  docs/PRIVACY_POLICY.md          プライバシーポリシー（日本語・正）
  docs/privacy/<言語>.md           その翻訳（参考訳。日本語版を直したら翻訳も直す）
  docs/TERMS_OF_SERVICE.md        利用規約（日本語・正）
  docs/terms/<言語>.md             その翻訳（参考訳。日本語版を直したら翻訳も直す）
  docs/COMMERCE.md                特定商取引法に基づく表記（日本語だけ）
  docs/FUND_SETTLEMENT.md         資金決済法に基づく表示（日本語だけ）
  docs/FAQ.md                     よくある質問（日本語・正）と docs/faq/<言語>.md（翻訳）
  docs/CHANGELOG.md               変更履歴（日本語・正）と docs/changelog/<言語>.md（翻訳。ない言語は英語のページへ）
  docs/GUIDE.md                   遊び方ガイド（日本語・正）と docs/guide/<言語>.md（翻訳。ない言語は英語のページへ）
  tools/site_text.py              トップページの文章（言語ごと）
作るもの:
  misc/monster_soccer_main/index.html, <言語>.html                  トップ
  misc/monster_soccer_main/privacy.html, privacy-<言語>.html        プライバシーポリシー（Play Console には privacy.html）
  server/src/main/resources/legal/privacy.txt                       サーバーの /legal/privacy（日本語）
  app/src/main/assets/legal/privacy.txt, privacy_<言語>.txt          アプリの「サポート」→「プライバシーポリシー」
  misc/monster_soccer_main/terms.html, terms-<言語>.html            利用規約
  misc/monster_soccer_main/commerce.html, fund.html                 特商法・資金決済法（日本語だけ）
  misc/monster_soccer_main/faq.html, faq-<言語>.html                よくある質問（質問を押すと答えが開く）
  misc/monster_soccer_main/changelog.html, changelog-<言語>.html    変更履歴（サイトだけ。<!-- --> の中の「次の更新」は出ない）
  misc/monster_soccer_main/guide.html, guide-<言語>.html            遊び方ガイド（画面の画像は assets/guide/<言語>/）
  server/src/main/resources/legal/terms.txt, commerce.txt, fund.txt サーバーの /legal/terms など（日本語）
  app/src/main/assets/legal/terms.txt, terms_<言語>.txt, commerce.txt, fund.txt  アプリの「サポート」→「規約と表示」
"""
import html, re, sys
from pathlib import Path

site = Path(__file__).resolve().parents[1]
root = site.parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_text import LANGS, DEFAULT, T, FAQ, CHANGELOG, GUIDE

# クリエイター登録を受け付けているか。False = トップページの「クリエイター」の節を出さない（アプリの gradle.properties creatorRegistration と合わせる）。
CREATOR = False

# 日本語だけのページ（日本の法律の表示）。ほかの言語のページからも日本語版にリンクします。
JA_ONLY = ("commerce", "fund")

def changelog_src(code):
    return root / "docs/CHANGELOG.md" if code == "ja" else root / f"docs/changelog/{code}.md"

# 変更履歴の訳がある言語。ほかの言語からは DEFAULT（英語）のページにリンクします。
LOG_LANGS = [l for l in LANGS if changelog_src(l[0]).exists()]

def guide_src(code):
    return root / "docs/GUIDE.md" if code == "ja" else root / f"docs/guide/{code}.md"

# 遊び方ガイドの訳がある言語。画面の画像も言語ごとに要るので、ほかの言語からは DEFAULT（英語）へ。
GUIDE_LANGS = [l for l in LANGS if guide_src(l[0]).exists()]

def page_langs(kind):
    return {"changelog": LOG_LANGS, "guide": GUIDE_LANGS}.get(kind, LANGS)

def page_name(kind, suffix):
    if suffix not in [l[1] for l in page_langs(kind)]: suffix = next(l[1] for l in LANGS if l[0] == DEFAULT)
    if kind == "index": return f"{suffix}.html" if suffix else "index.html"
    if kind in JA_ONLY: return f"{kind}.html"
    return f"{kind}-{suffix}.html" if suffix else f"{kind}.html"

def link(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"(https://[^\s）)]+)", r'<a href="\1">\1</a>', s)
    return re.sub(r"([\w.]+@[\w.]+\.\w+)", r'<a href="mailto:\1">\1</a>', s)

GLOBE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>'

def head(lang, kind, title, desc=""):
    alts = ""
    if kind not in JA_ONLY:
        alts = "\n".join(f'<link rel="alternate" hreflang="{l[3]}" href="{page_name(kind, l[1])}">' for l in page_langs(kind))
        d = next(l for l in LANGS if l[0] == DEFAULT)
        alts += f'\n<link rel="alternate" hreflang="x-default" href="{page_name(kind, d[1])}">'
    meta = ""
    if desc:
        t = T[lang[0]]
        meta = (f'<meta name="description" content="{html.escape(desc)}">\n<meta property="og:title" content="{html.escape(t["name"])}">\n'
                f'<meta property="og:description" content="{html.escape(desc)}">\n<meta property="og:image" content="assets/img/banner-ja.webp">\n<meta property="og:type" content="website">\n')
    return f"""<!doctype html>
<html lang="{lang[3]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
{meta}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;800&family=Noto+Sans+KR:wght@400;700&family=Noto+Sans+SC:wght@400;700&family=Noto+Sans+TC:wght@400;700&family=Noto+Sans+Thai:wght@400;700&display=swap" rel="stylesheet">
{alts}
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
"""

def lang_menu(cur, kind):
    if kind in JA_ONLY: kind = "index"  # 日本語だけのページは、各言語のトップへ
    current = ' aria-current="page"'
    items = "\n".join(
        f'        <li><a href="{page_name(kind if l in page_langs(kind) else 'index', l[1])}" lang="{l[3]}" hreflang="{l[3]}"{current if l == cur else ""}>{l[2]}</a></li>'
        for l in LANGS)
    return f"""    <details class="lang-menu">
      <summary>{GLOBE} {cur[2]}</summary>
      <ul>
{items}
      </ul>
    </details>"""

def header(cur, kind, nav):
    t = T[cur[0]]
    home = page_name("index", cur[1])
    return f"""<header class="site-header">
  <div class="inner">
    <a class="brand" href="{home if kind != 'index' else '#top'}"><span class="brand-mark">⚽</span>{html.escape(t['name'])}</a>
    <nav class="site-nav">
{nav}
    </nav>
{lang_menu(cur, kind)}
  </div>
</header>
"""

def footer(cur):
    t = T[cur[0]]
    return f"""<footer class="site-footer">
  <p style="margin:0"><a href="{page_name('index', cur[1])}">{html.escape(t['top'])}</a><a href="{page_name('guide', cur[1])}">{html.escape(GUIDE[cur[0]])}</a><a href="{page_name('faq', cur[1])}">{html.escape(FAQ[cur[0]][0])}</a><a href="{page_name('changelog', cur[1])}">{html.escape(CHANGELOG[cur[0]])}</a>{'<a href="cards.html">カード図鑑</a>' if cur[0] == 'ja' else ''}<a href="{page_name('terms', cur[1])}">{html.escape(t['terms'])}</a><a href="{page_name('privacy', cur[1])}">{html.escape(t['privacy'])}</a><a href="commerce.html" lang="ja">特定商取引法に基づく表記</a><a href="fund.html" lang="ja">資金決済法に基づく表示</a></p>
  <div class="footer-langs">{''.join(f'<a href="{page_name("index", l[1])}" lang="{l[3]}">{l[2]}</a>' for l in LANGS)}</div>
  <p style="margin:8px 0 0">© 2026 {html.escape(t['name'])}</p>
</footer>
</body>
</html>
"""

def card(title, body):
    b = ("<ul>" + "".join(f"<li>{html.escape(x)}</li>" for x in body) + "</ul>") if isinstance(body, list) else f"<p>{html.escape(body)}</p>"
    return f'      <div class="card"><h3>{html.escape(title)}</h3>{b}</div>'

# トップページにのせる画面（遊び方ガイドの画像から）
STRIP = ("team", "match-skill", "grow-stack", "story-talk")

def guide_shots(code):
    """遊び方ガイドの画面の画像: [(説明, 画像の名前)]。"""
    return re.findall(r"^!\[(.+?)\]\(([\w-]+)\)$", guide_src(code).read_text(encoding="utf-8"), flags=re.M)

def guide_strip(cur):
    lang = cur if cur in GUIDE_LANGS else next(l for l in LANGS if l[0] == DEFAULT)
    page, alt = page_name("guide", cur[1]), {n: a for a, n in guide_shots(lang[0])}
    # 説明文が英語のままになる言語では、読み上げ用に lang を付ける
    attr = "" if lang == cur else f' lang="{lang[3]}"'
    pics = "\n".join(f'      <a href="{page}"{attr}><img src="assets/guide/{lang[0]}/{n}.webp" width="640" height="1344" loading="lazy" alt="{html.escape(alt[n])}"></a>' for n in STRIP)
    return f"""    <div class="shot-strip">
{pics}
    </div>
    <p class="more"><a class="button" href="{page}">{html.escape(GUIDE[cur[0]])}</a></p>"""

def index_page(cur):
    t = T[cur[0]]; e = lambda s: html.escape(s)
    colon = "：" if cur[0] in ("ja", "zh-Hans", "zh-Hant") else ": "
    priv = page_name("privacy", cur[1])
    # features（遊び方）は、下の「遊び方ガイド」のリンクと重なるので、ヘッダーには出さない
    ids = ["about", "features", "purchase", "creator", "support"]
    nav = "\n".join(f'      <a href="#{i}">{e(n)}</a>' for i, n in zip(ids, t["nav"]) if i != "features" and (CREATOR or i != "creator")) + f'\n      <a class="keep" href="{page_name("guide", cur[1])}">{e(GUIDE[cur[0]])}</a>' + f'\n      <a class="keep" href="{page_name("faq", cur[1])}">{e(FAQ[cur[0]][0])}</a>' + f'\n      <a class="keep" href="{page_name("changelog", cur[1])}">{e(CHANGELOG[cur[0]])}</a>' + f'\n      <a class="keep" href="{priv}">{e(t["nav"][5])}</a>'
    creator2 = e(t["creator"][1]).replace("{privacy}", f'<a href="{priv}">{e(t["privacy"])}</a>')
    creator_sec = f"""  <section id="creator">
    <span class="eyebrow">CREATOR</span>
    <h2>{e(t['creator_h'])}</h2>
    <div class="lead">
      <p>{e(t['creator'][0])}</p>
      <p style="margin:0">{creator2}</p>
    </div>
  </section>

""" if CREATOR else ""
    return head(cur, "index", f'{t["name"]} | {t["tagline"]}', t["desc"]) + header(cur, "index", nav) + f"""
<div class="hero" id="top">
  <img src="assets/img/banner-ja.webp" width="1024" height="338" alt="{e(t['alt'])}">
</div>

<main>
  <section id="about">
    <span class="eyebrow">ABOUT</span>
    <h2>{e(t['about_h'])}</h2>
    <div class="lead">
      <p><strong>{e(t['about'][0])}</strong></p>
      <p style="margin:0">{e(t['about'][1])}</p>
    </div>
  </section>

  <section id="features">
    <span class="eyebrow">FEATURES</span>
    <h2>{e(t['features_h'])}</h2>
    <div class="cards">
{chr(10).join(card(a, b) for a, b in t['features'])}
    </div>
{guide_strip(cur)}
  </section>

  <section id="purchase">
    <span class="eyebrow">PURCHASE</span>
    <h2>{e(t['purchase_h'])}</h2>
    <div class="cards">
{chr(10).join(card(a, b) for a, b in t['purchase'])}
    </div>
    <p class="note">{e(t['purchase_note'])}</p>
  </section>

{creator_sec}  <section id="support">
    <span class="eyebrow">SUPPORT</span>
    <h2>{e(t['support_h'])}</h2>
    <div class="lead">
      <p>{e(t['support'])}</p>
      <p><a href="{page_name('faq', cur[1])}">{e(FAQ[cur[0]][1])}</a></p>
      <p style="margin:0">{e(t['dev'])}{colon}@さん<br>{e(t['mail'])}{colon}<a href="mailto:escargot.san@gmail.com">escargot.san@gmail.com</a></p>
    </div>
  </section>
</main>

""" + footer(cur)

def read_policy(path):
    # <!-- ... --> は書き出さない（クリエイター登録の項目など、準備中の文をコメントにしてある）
    lines = re.sub(r"<!--.*?-->\n?", "", path.read_text(encoding="utf-8"), flags=re.S).splitlines()
    title = next(l[2:] for l in lines if l.startswith("# "))
    updated = [l for l in lines if l.strip()][-1]
    out, txt, in_list = [], [], False
    for line in lines:
        if not line.startswith("- ") and in_list: out.append("</ul>"); in_list = False
        if line.startswith("# ") or line == updated: continue
        if line.startswith("## "):
            out.append(f"<h2>{html.escape(line[3:])}</h2>"); txt += ["", line[3:]]
        elif line.startswith("### "):
            out.append(f"<h3>{html.escape(line[4:])}</h3>"); txt.append(f"【{line[4:]}】")
        elif line.startswith("- "):
            if not in_list: out.append("<ul>"); in_list = True
            out.append(f"  <li>{link(line[2:])}</li>"); txt.append("・" + line[2:])
        elif line.strip():
            out.append(f"<p>{link(line)}</p>"); txt.append(line)
    if in_list: out.append("</ul>")
    txt += ["", updated]
    return title, updated, "\n".join(out), "\n".join(txt).strip() + "\n"

def privacy_page(cur, title, updated, body, kind="privacy", src="docs/PRIVACY_POLICY.md と docs/privacy/"):
    t = T[cur[0]]
    nav = f'      <a class="keep" href="{page_name("index", cur[1])}">{html.escape(t["back"])}</a>'
    return head(cur, kind, f'{title} | {t["name"]}') + header(cur, kind, nav) + f"""<main>
<article class="doc">
<h1>{html.escape(title)}</h1>
<p class="updated">{html.escape(updated)}</p>
<!-- tools/build_privacy.py が {src} から作っています。直接書きかえないでください。 -->
{body}
</article>
</main>
""" + footer(cur)

def guide_page(cur):
    """遊び方ガイド: ## は見出し（上の目次にも出る）、「![説明](画像の名前)」は画面の画像で、続けて書くと横に並ぶ。"""
    t = T[cur[0]]; e = lambda s: html.escape(s, quote=False)
    title, updated, body, _ = read_policy(guide_src(cur[0]))
    heads = re.findall(r"<h2>(.+?)</h2>", body)
    for i, h in enumerate(heads): body = body.replace(f"<h2>{h}</h2>", f'<h2 id="s{i}">{h}</h2>', 1)
    toc = "".join(f'<a href="#s{i}">{h}</a>' for i, h in enumerate(heads))
    first = body.index("<h2 ")
    body = body[:first] + f'<nav class="toc">{toc}</nav>\n' + body[first:]
    def figure(m):
        src = f"assets/guide/{cur[0]}/{m[2]}.webp"
        if not (site / src).exists(): raise SystemExit(f"画像がありません: {src}")
        return f'<figure><a href="{src}"><img src="{src}" width="640" height="1344" loading="lazy" alt="{html.escape(html.unescape(m[1]))}"></a><figcaption>{m[1]}</figcaption></figure>'
    body = re.sub(r"<p>!\[(.+?)\]\(([\w-]+)\)</p>", figure, body)
    body = re.sub(r"<figure>.*?</figure>(?:\n<figure>.*?</figure>)*", lambda m: f'<div class="shots">\n{m[0]}\n</div>', body)
    nav = f'      <a class="keep" href="{page_name("index", cur[1])}">{e(t["back"])}</a>\n      <a class="keep" href="{page_name("faq", cur[1])}">{e(FAQ[cur[0]][0])}</a>'
    return head(cur, "guide", f'{title} | {t["name"]}', re.search(r"<p>(.+?)</p>", body)[1]) + header(cur, "guide", nav) + f"""<main>
<article class="doc guide">
<h1>{e(title)}</h1>
<p class="updated">{e(updated)}</p>
<!-- tools/build_privacy.py が docs/GUIDE.md と docs/guide/ から作っています。直接書きかえないでください。 -->
{body}
</article>
</main>
""" + footer(cur)

def faq_page(cur, path):
    """よくある質問: ## は見出し、### は質問（押すと開く）、その下の文と「- 」の箇条書きが答え。"""
    t = T[cur[0]]; e = lambda s: html.escape(s, quote=False)
    lines = path.read_text(encoding="utf-8").splitlines()
    title = next(l[2:] for l in lines if l.startswith("# "))
    updated = [l for l in lines if l.strip()][-1]
    out, qa, q, ans, in_list = [], [], None, [], False
    def close():
        nonlocal q, ans, in_list
        if q is None: return
        if in_list: ans.append("</ul>"); in_list = False
        out.append(f'<details class="faq"><summary>{e(q)}</summary>\n<div class="faq-a">\n' + "\n".join(ans) + "\n</div></details>")
        qa.append((q, " ".join(re.sub(r"<[^>]+>", "", a) for a in ans).strip()))
        q, ans = None, []
    for line in lines:
        if line.startswith("# ") or line == updated or not line.strip(): continue
        if line.startswith("## "):
            close(); out.append(f"<h2>{e(line[3:])}</h2>")
        elif line.startswith("### "):
            close(); q = line[4:]
        elif line.startswith("- "):
            if not in_list: ans.append("<ul>"); in_list = True
            ans.append(f"  <li>{link(line[2:])}</li>")
        else:
            if in_list: ans.append("</ul>"); in_list = False
            ans.append(f"<p>{link(line)}</p>")
    close()
    import json
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in qa]}, ensure_ascii=False)
    nav = f'      <a class="keep" href="{page_name("index", cur[1])}">{e(t["back"])}</a>'
    return head(cur, "faq", f'{title} | {t["name"]}') + header(cur, "faq", nav) + f"""<main>
<article class="doc">
<h1>{e(title)}</h1>
<p class="updated">{e(updated)}</p>
<!-- tools/build_privacy.py が docs/FAQ.md と docs/faq/ から作っています。直接書きかえないでください。 -->
{chr(10).join(out)}
</article>
</main>
<script type="application/ld+json">{ld}</script>
""" + footer(cur)

for cur in LANGS:
    code = cur[0]
    src = root / "docs/FAQ.md" if code == "ja" else root / f"docs/faq/{code}.md"
    (site / page_name("faq", cur[1])).write_text(faq_page(cur, src), encoding="utf-8")

for cur in LANGS:
    code = cur[0]
    src = root / "docs/PRIVACY_POLICY.md" if code == "ja" else root / f"docs/privacy/{code}.md"
    title, updated, body, plain = read_policy(src)
    (site / page_name("privacy", cur[1])).write_text(privacy_page(cur, title, updated, body), encoding="utf-8")
    (site / page_name("index", cur[1])).write_text(index_page(cur), encoding="utf-8")
    app = root / "app/src/main/assets/legal" / ("privacy.txt" if code == "ja" else f"privacy_{code}.txt")
    app.parent.mkdir(parents=True, exist_ok=True); app.write_text(plain, encoding="utf-8")
    if code == "ja":
        p = root / "server/src/main/resources/legal/privacy.txt"; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(plain, encoding="utf-8")
def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True); path.write_text(text, encoding="utf-8")

# 利用規約（13言語）
for cur in LANGS:
    code = cur[0]
    src = root / "docs/TERMS_OF_SERVICE.md" if code == "ja" else root / f"docs/terms/{code}.md"
    title, updated, body, plain = read_policy(src)
    write(site / page_name("terms", cur[1]), privacy_page(cur, title, updated, body, "terms", "docs/TERMS_OF_SERVICE.md と docs/terms/"))
    write(root / "app/src/main/assets/legal" / ("terms.txt" if code == "ja" else f"terms_{code}.txt"), plain)
    if code == "ja": write(root / "server/src/main/resources/legal/terms.txt", plain)

# 変更履歴（訳のある言語だけ。アプリとサーバーには入れません）
for cur in LOG_LANGS:
    title, updated, body, _ = read_policy(changelog_src(cur[0]))
    write(site / page_name("changelog", cur[1]), privacy_page(cur, title, updated, body, "changelog", "docs/CHANGELOG.md と docs/changelog/"))

# 遊び方ガイド（訳のある言語だけ）
for cur in GUIDE_LANGS: write(site / page_name("guide", cur[1]), guide_page(cur))

# 特商法・資金決済法（日本語だけ）
ja = LANGS[0]
for kind, name in (("commerce", "COMMERCE.md"), ("fund", "FUND_SETTLEMENT.md")):
    title, updated, body, plain = read_policy(root / "docs" / name)
    write(site / page_name(kind, ""), privacy_page(ja, title, updated, body, kind, f"docs/{name}"))
    write(root / f"app/src/main/assets/legal/{kind}.txt", plain)
    write(root / f"server/src/main/resources/legal/{kind}.txt", plain)
print("ok", len(LANGS))
