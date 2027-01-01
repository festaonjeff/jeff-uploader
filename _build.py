"""Zohobkmail 사이트 생성기 — 11-15 틱톡 심사 거절(아이콘 불일치 · 랜딩 페이지) 대응.
모든 페이지가 같은 머리(파비콘·OG)·메뉴·바닥글을 쓴다. 실행: python3 _build.py (이 폴더에서)."""
import re, pathlib
ROOT = pathlib.Path(__file__).parent
NAV = [("Features", "/features/"), ("How it works", "/how-it-works/"), ("Pricing", "/pricing/"),
       ("Docs", "/docs/"), ("FAQ", "/faq/"), ("Support", "/support/")]

def page(title, desc, body, path, lang="en", head=""):
    url = "https://zohobkmail.com" + path
    nav = "".join(f'<a href="{h}">{t}</a>' for t, h in NAV)
    html = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/icon-32.png"><link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/icon-180.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#7c3aed">
<meta property="og:site_name" content="Zohobkmail"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://zohobkmail.com/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">{head}</head><body>
<header class="top"><div class="wrap"><a class="brand" href="/"><img src="/icon-192.png" alt="Zohobkmail" width="36" height="36">Zohobkmail</a>
<nav>{nav}<a class="btn" href="/app/">Open app</a></nav></div></header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap"><div class="cols">
<div><a class="brand" href="/"><img src="/icon-192.png" alt="" width="28" height="28">Zohobkmail</a><p class="d">Upload and post your videos to TikTok from the web.</p></div>
<div><b>Product</b><a href="/features/">Features</a><a href="/how-it-works/">How it works</a><a href="/pricing/">Pricing</a><a href="/changelog/">Changelog</a></div>
<div><b>Resources</b><a href="/docs/">Documentation</a><a href="/faq/">FAQ</a><a href="/support/">Support</a><a href="/about/">About</a></div>
<div><b>Legal</b><a href="/privacy-policy/">Privacy Policy</a><a href="/terms-of-service/">Terms of Service</a></div>
</div><p class="d">© 2027 Zohobkmail · zohobkmail.com · <a href="mailto:contact@zohobkmail.com">contact@zohobkmail.com</a></p></div></footer>
</body></html>
"""
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")

def inner(old):
    """옛 약관·개인정보 페이지에서 <h1> 부터 </main> 앞까지 본문만 꺼낸다."""
    t = (ROOT / old).read_text(encoding="utf-8")
    t = t[t.index("<h1>"):]
    for cut in ("<footer>", "</main>"):
        if cut in t:
            t = t[:t.index(cut)]
    return t

# ── 홈  ★사이트 글은 웹 앱(zohobkmail-app)이 실제로 하는 것만 적는다(2027-01-01)
page("Zohobkmail — Post videos to TikTok from the web", "Zohobkmail is a web app for creators: connect your TikTok account, choose a video from your device, write the caption, choose who can see it, and post.", """
<section class="hero"><div>
<h1>Post your videos to TikTok from the web.</h1>
<p class="lead">Connect your TikTok account, choose a finished video from your device, write the caption, decide who can see it, and post. No file transfers to your phone.</p>
<p><a class="btn big" href="/app/">Open the app</a> <a class="btn ghost big" href="/how-it-works/">See how it works</a></p>
<p class="d">Runs in your browser. Uses TikTok Login Kit and the TikTok Content Posting API.</p>
</div><div class="shot"><div class="win"><div class="bar"><i></i><i></i><i></i></div>
<div class="row"><span class="chip ok">TikTok · @yourname</span></div>
<div class="row"><div class="thumb"></div><div><b>my-video.mp4</b><br><span class="d">0:58 · 1080×1920</span></div></div>
<div class="row"><label>Caption</label><div class="field">When the rain finally stopped… #story</div></div>
<div class="row"><label>Who can view</label><div class="field">Only me ▾</div></div>
<div class="row"><span class="btn">Post to TikTok</span></div>
</div></div></section>

<section class="grid3">
<div><h3>Official sign-in</h3><p>You sign in on TikTok's own page. We never see your password, and you can disconnect at any time.</p></div>
<div><h3>Post directly</h3><p>Set the caption, audience, comments, duet and stitch, and publish straight to your profile.</p></div>
<div><h3>Or send to drafts</h3><p>Send the video to your TikTok inbox and finish editing it in the TikTok app.</p></div>
<div><h3>Clear disclosure</h3><p>Label promotional, branded and AI-generated videos before you post.</p></div>
<div><h3>No media storage</h3><p>Your video passes through to TikTok. We do not keep a copy of it.</p></div>
<div><h3>Live status</h3><p>See the upload progress and whether TikTok accepted the video. If it fails, you see the reason.</p></div>
</section>

<section class="cta"><h2>Ready to post?</h2><p>Zohobkmail is free. <a href="/app/">Open the app</a>.</p></section>
""", "/")

# ── 기능
page("Features — Zohobkmail", "What Zohobkmail does: TikTok sign-in, direct posting, drafts, audience and interaction settings, content disclosure and live status.", """
<h1>Features</h1><p class="lead">Everything you need to get a finished video from your device onto TikTok.</p>
<h2>TikTok account</h2><ul>
<li>Connect with TikTok's official sign-in. The app shows the name and picture of the connected account.</li>
<li>Switch accounts or disconnect at any time. Disconnecting revokes the access we were given.</li></ul>
<h2>Post directly</h2><ul>
<li>Caption with hashtags and mentions, up to 2,200 characters.</li>
<li><b>Who can view this video</b>: the options TikTok allows for your account. Nothing is selected for you.</li>
<li><b>Comment, Duet, Stitch</b>: each one is off until you turn it on.</li>
<li><b>Content disclosure</b>: Your brand, Branded content, and AI-generated content.</li></ul>
<h2>Send to drafts</h2><ul><li>Send the video to your TikTok inbox, then edit and post it in the TikTok app.</li></ul>
<h2>Status</h2><ul><li>Upload progress and TikTok's processing result, with the reason if a post fails.</li></ul>
<h2>Requirements</h2><ul><li>A current version of Chrome, Edge, Safari or Firefox, and a TikTok account.</li><li>MP4, MOV or WebM video, up to 4 GB. The maximum length is set by TikTok for each account.</li></ul>
""", "/features/")

# ── 사용법
page("How it works — Zohobkmail", "Step by step: connect your TikTok account, choose a video, review the settings and post.", """
<h1>How it works</h1>
<h2>1. Connect your account</h2><p>Open the app and press <b>Connect TikTok account</b>. TikTok shows its own page listing the permissions Zohobkmail asks for. After you approve, you return to the app and see your name and picture.</p>
<h2>2. Choose a video</h2><p>Pick a video from your device and check the preview. The app tells you if it is longer than your account allows.</p>
<h2>3. Choose how to send it</h2><p><b>Post directly</b>: write the caption, choose who can view the video, decide on comments, duet and stitch, and disclose promotional or AI-generated content.</p><p><b>Send to drafts</b>: the video goes to your TikTok inbox and you finish it in the TikTok app.</p>
<h2>4. Post</h2><p>Nothing is sent until you press the button. The app then shows the upload progress and TikTok's result.</p>
<h2>Disconnecting</h2><p>Press <b>Disconnect</b> in the app, or remove Zohobkmail in TikTok under Settings and privacy → Security → Manage app permissions.</p>
<p><a class="btn" href="/app/">Open the app</a></p>
""", "/how-it-works/")

# ── 요금
page("Pricing — Zohobkmail", "Zohobkmail is free to use.", """
<h1>Pricing</h1><p class="lead">Zohobkmail is free.</p>
<section class="plans"><div class="hi"><h3>Free</h3><p class="price">$0</p><ul><li>Post directly to TikTok</li><li>Send videos to TikTok drafts</li><li>All audience and disclosure settings</li></ul><a class="btn" href="/app/">Open the app</a></div></section>
<p class="d">There are no paid plans. TikTok's own limits on daily posts and video length apply.</p>
""", "/pricing/")

# ── 문서
page("Documentation — Zohobkmail", "Permissions, posting options, video requirements, errors and data handling.", """
<h1>Documentation</h1>
<h2>Permissions</h2><p>When you connect, TikTok asks you to approve these permissions:</p>
<table><tr><th>Permission</th><th>What the app does with it</th></tr>
<tr><td><code>user.info.basic</code></td><td>Shows the name and picture of the connected account.</td></tr>
<tr><td><code>video.publish</code></td><td>Posts the video you chose to your profile (<b>Post directly</b>).</td></tr>
<tr><td><code>video.upload</code></td><td>Sends the video you chose to your TikTok inbox as a draft (<b>Send to drafts</b>).</td></tr></table>
<h2>Posting options</h2><table>
<tr><th>Option</th><th>Values</th></tr>
<tr><td>Caption</td><td>Text, #hashtags and @mentions, up to 2,200 characters</td></tr>
<tr><td>Who can view</td><td>The options TikTok allows for your account</td></tr>
<tr><td>Comment / Duet / Stitch</td><td>On or off. An option turned off in your TikTok settings is unavailable here.</td></tr>
<tr><td>Content disclosure</td><td>Off, Your brand, Branded content, or both. Branded content cannot be posted as "Only me".</td></tr>
<tr><td>AI-generated content</td><td>On or off</td></tr></table>
<h2>Video requirements</h2><ul><li>MP4, MOV or WebM, up to 4 GB.</li><li>The maximum length depends on your TikTok account. The app checks it before posting.</li></ul>
<h2>Errors</h2><p>If TikTok does not accept a post, the app shows the reason, such as a daily posting limit or an unsupported video format. Keep the page open until the upload reaches 100%.</p>
<h2>Disconnecting and data</h2><ul><li>Disconnect in the app removes the sign-in from your browser and revokes it at TikTok.</li><li>What we process and for how long: see the <a href="/privacy-policy/">Privacy Policy</a>.</li></ul>
""", "/docs/")

# ── FAQ
page("FAQ — Zohobkmail", "Frequently asked questions about Zohobkmail.", """
<h1>Frequently asked questions</h1>
<details open><summary>Is Zohobkmail an official TikTok product?</summary><p>No. It is an independent app that uses TikTok's official Login Kit and Content Posting API.</p></details>
<details><summary>Do you need my TikTok password?</summary><p>No. You sign in on TikTok's own page. Zohobkmail receives a token that you can revoke at any time.</p></details>
<details><summary>Where are my videos and tokens stored?</summary><p>Your video passes through our server to TikTok and is not saved. Your sign-in token is encrypted and kept in a cookie in your own browser.</p></details>
<details><summary>Can I choose who sees the video?</summary><p>Yes. You choose from the options TikTok allows for your account every time you post.</p></details>
<details><summary>Can I edit the video in TikTok before it goes live?</summary><p>Yes. Choose <b>Send to drafts</b>, then finish it in the TikTok app.</p></details>
<details><summary>Why did my post fail?</summary><p>The app shows TikTok's reason. The most common ones are video length, file format and daily posting limits.</p></details>
<details><summary>How do I contact you?</summary><p>E-mail <a href="mailto:contact@zohobkmail.com">contact@zohobkmail.com</a>.</p></details>
""", "/faq/")

# ── 지원
page("Support — Zohobkmail", "Get help with Zohobkmail by e-mail.", """
<h1>Support</h1>
<p class="lead">Questions or problems? Send us an e-mail.</p>
<p><a class="btn big" href="mailto:contact@zohobkmail.com?subject=Zohobkmail%20support">contact@zohobkmail.com</a></p>
<h2>What to include</h2><ul><li>Your browser and operating system.</li><li>What you tried to do and when.</li><li>The message shown in the app, if any.</li></ul>
<h2>Account and data requests</h2><p>To disconnect, use the app or remove Zohobkmail in TikTok's settings. For questions about your data, e-mail us. See the <a href="/privacy-policy/">Privacy Policy</a>.</p>
""", "/support/")

# ── 소개
page("About — Zohobkmail", "About Zohobkmail and how to reach us.", """
<h1>About Zohobkmail</h1>
<p class="lead">Zohobkmail is a small web app for creators who finish videos on a computer and want to post them to TikTok without moving files to a phone.</p>
<p>It began as an internal tool for a short-form video studio in Korea and is now a web app.</p>
<h2>Principles</h2><ul><li><b>Official sign-in only.</b> We never ask for passwords.</li><li><b>You decide.</b> Nothing is posted until you review it and press the button.</li><li><b>No media storage.</b> We do not keep your videos.</li></ul>
<h2>Contact</h2><p><a href="mailto:contact@zohobkmail.com">contact@zohobkmail.com</a></p>
""", "/about/")

# ── 변경 기록
page("Changelog — Zohobkmail", "Release notes for Zohobkmail.", """
<h1>Changelog</h1>
<h2>January 2027</h2><ul><li>Zohobkmail now runs in the browser at zohobkmail.com/app.</li><li>Added Send to drafts and the AI-generated content label.</li></ul>
<h2>October 2026</h2><ul><li>First version, as a desktop tool: TikTok sign-in and direct posting.</li></ul>
""", "/changelog/")

# ── 앱(서버는 ~/Documents/zohobkmail-app 의 Cloudflare Worker)
page("Post to TikTok — Zohobkmail", "Connect your TikTok account, choose a video and post it.", (ROOT/"_src/app.html").read_text(encoding="utf-8"), "/app/", head='<link rel="stylesheet" href="/app.css">')

# ── 약관·개인정보 (본문 유지 · 새 틀)
page("Privacy Policy — Zohobkmail", "How Zohobkmail handles your data.", (ROOT/"_src/privacy.html").read_text(encoding="utf-8"), "/privacy-policy/")
page("Terms of Service — Zohobkmail", "Terms for using Zohobkmail.", (ROOT/"_src/terms.html").read_text(encoding="utf-8"), "/terms-of-service/")

# ── 404
page("Page not found — Zohobkmail", "Page not found.", "<h1>Page not found</h1><p>The page you asked for does not exist. <a href='/'>Go to the home page</a>.</p>", "/404/")
(ROOT / "404.html").write_text((ROOT / "404/index.html").read_text(encoding="utf-8"), encoding="utf-8")

(ROOT / "site.webmanifest").write_text('{"name":"Zohobkmail","short_name":"Zohobkmail","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#7c3aed","background_color":"#ffffff","display":"standalone","start_url":"/"}', encoding="utf-8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://zohobkmail.com/sitemap.xml\n", encoding="utf-8")
urls = ["/", "/features/", "/how-it-works/", "/pricing/", "/docs/", "/faq/", "/support/", "/about/", "/changelog/", "/app/", "/privacy-policy/", "/terms-of-service/"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://zohobkmail.com{u}</loc></url>" for u in urls) + "</urlset>\n", encoding="utf-8")
print("built", len(urls), "pages")
