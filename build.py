#!/usr/bin/env python3
"""Builds the GeoRoam site (static HTML, no external requests).

    python3 -I build.py --app-repo <path to the app repository>

--app-repo  the app repository: the Privacy Policy is taken from its built
            English copy (GeoRoam/Resources/Legal/PrivacyPolicy-en.md, made by
            tools/legal/build_privacy.py from docs/release-1.0/privacy-policy.md)
            and the support answers from docs/release/support.md (English).
            Without it the last imported copies in content/ are used.

Placeholders kept on purpose until the owner fills them: [SUPPORT EMAIL],
[DEVELOPER NAME], [BATTERY FIGURE].
"""
import argparse
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
CONTENT = ROOT / "content"

SUPPORT_EMAIL = "[SUPPORT EMAIL]"
DEVELOPER = "[DEVELOPER NAME]"
BATTERY = "[BATTERY FIGURE]"
SITE_PATH = "/georoam-site/"   # GitHub Pages project path (used by 404.html, served at any address)
APPLE_EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

# ---------------------------------------------------------------- markdown

def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|mailto:[^)\s]+|[./][^)\s]*)\)", r'<a href="\2">\1</a>', text)
    return text


def markdown(md, top=2):
    """The subset the policy and support texts use: headings, paragraphs,
    bullet lists (with wrapped lines), tables, bold/italic/code/links."""
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    lines = md.splitlines()
    levels = [len(m.group(1)) for m in (re.match(r"(#{1,4})\s", l) for l in lines) if m]
    shift = top - min(levels) if levels else 0
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        m = re.match(r"(#{1,4})\s+(.*)", line)
        if m:
            level = max(2, min(len(m.group(1)) + shift, 4))   # the page title is the only h1
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue
        if line.lstrip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            t = ["<div class=\"table-wrap\"><table><thead><tr>"]
            t += [f"<th>{inline(c)}</th>" for c in head]
            t.append("</tr></thead><tbody>")
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue
        if re.match(r"\s*[-*]\s+", line):
            items = []
            while i < len(lines) and lines[i].strip():
                if re.match(r"\s*[-*]\s+", lines[i]):
                    items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"(#{1,4}\s|\s*[-*]\s|\s*\|)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)

# ---------------------------------------------------------------- page

ICON = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#FF8A3D" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{}"/></svg>'
CHECK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#FF8A3D" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>'

FEATURES = [
    ("M3 17h2l2-5h10l2 5h2M7 17a2 2 0 1 0 4 0M13 17a2 2 0 1 0 4 0", "Trips record themselves",
     "Turn on automatic recording and every drive is saved on its own — or start a walk, run, hike or bike ride yourself. Long stops pause the timer."),
    ("M4 19l5-14 4 9 3-5 4 10", "Every trip, in detail",
     "Route on the map, distance, time, speeds and stops. A heatmap of where you've been and your Year in Review."),
    ("M4 5h16v11H4zM8 20h8M12 16v4", "CarPlay",
     "Start, pause and finish on the car's screen, with distance and driving time. Driving time counts only while you move."),
    ("M6 21V4h7a4 4 0 0 1 0 8H6", "Parking under control",
     "Scan the ticket: the Lock Screen and Dynamic Island show the free time left, then the paid time. A reminder before time runs out, and the way back to your car."),
    ("M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6", "Receipts in seconds",
     "Photograph a receipt or its tax QR code — shop, total, items, time and place fill in. Several receipts on one photo become separate expenses."),
    ("M7 3h7l5 5v13H7zM14 3v5h5M10 13h6M10 17h6", "Reports in PDF and CSV",
     "Trips, mileage, activity and spending for any period — ready to keep or send."),
    ("M12 3l9 16H3zM12 10v4M12 17h.01", "SOS, always free",
     "SOS light signal, flashlight modes and Morse code — no network needed. Compass with coordinates, and My Location with the country's emergency number."),
]

PLANS = [
    ("Free", "$0", "", "No card needed", False, [
        "Automatic trip recording, CarPlay and widgets",
        "Parking timer and reminders",
        "Trips and reports for the last 14 days",
        "Expenses, and Apple Pay payments via Shortcuts",
        "20 receipt scans to start + 5 every month",
        "SOS and safety tools",
    ]),
    ("Journeys", "$2.99", "/ month", "or $24.99 / year", False, [
        "Full journey history",
        "Route details, heatmap and Year in Review",
        "Navigation along your saved routes",
        "GPX export and mileage report",
        "Up to 60 parking ticket scans a month",
        "Everything in Free",
    ]),
    ("Journeys + Expenses", "$4.99", "/ month", "or $39.99 / year", True, [
        "100 receipt scans a month + 5 free",
        "Spending reports for any period (PDF, CSV)",
        "Odometer scan and work report",
        "Everything in Journeys",
    ]),
]

FAQ = [
    ("Do I need to start every trip myself?",
     "No. Turn on Automatic Journey Recording in Settings and allow location access \u201cAlways\u201d — drives are saved on their own. Walks, runs, hikes and bike rides you start with one tap."),
    ("Does GeoRoam drain my battery?",
     f"It uses GPS only while a trip is recorded and pauses at long stops. {BATTERY}"),
    ("Why are receipt scans limited?",
     "Each scan is read by AI and has a real cost, so every plan includes a number of scans. If reading fails, the scan comes back to your balance. Adding expenses by hand and Apple Pay payments never use scans."),
    ("How do Apple Pay payments get into GeoRoam?",
     "Once, in the Shortcuts app: Automation → New → Wallet → choose your cards → Run Immediately, with the GeoRoam action. The app shows the steps. It works for tap-to-pay at a terminal, not for payments in apps or on websites."),
    ("What if I have no internet?",
     "Trip recording, the parking timer and the SOS light signal work without a network. A receipt waits and is read once you're back online."),
    ("How do I cancel or change my plan?",
     "Settings → Subscription & Scans → Change Plan, or in your Apple ID subscriptions. A higher plan starts right away; a lower plan or another billing period starts at your next renewal."),
    ("Which languages does GeoRoam speak?",
     "15: English, Arabic, Chinese (Simplified), Dutch, French, German, Italian, Japanese, Korean, Polish, Portuguese, Russian, Spanish, Turkish and Ukrainian."),
]

# As printed on the demo receipt; the clean names come from the app's own
# screenshot (filled in after the shoot).
RECEIPT_PRINTED = ["ORG BNNA 2LB", "GRK YGRT PLN 32OZ", "SPRK WTR LIME 12PK", "CRV DEP"]


def features_html():
    return "\n".join(
        f'      <div class="card"><div class="icon">{ICON.format(path)}</div><h3>{html.escape(t)}</h3><p>{html.escape(x)}</p></div>'
        for path, t, x in FEATURES)


def plans_html():
    out = []
    for name, price, period, yearly, top, items in PLANS:
        badge = '<span class="badge">Most complete</span>' if top else ""
        lis = "".join(f"<li>{CHECK}<span>{html.escape(i)}</span></li>" for i in items)
        out.append(
            f'      <div class="plan{" top" if top else ""}"><div class="plan-head"><span class="plan-name">{html.escape(name)}</span>{badge}</div>'
            f'<div class="price">{price} <small>{period}</small></div><span class="small">{html.escape(yearly)}</span><ul>{lis}</ul></div>')
    return "\n".join(out)


def faq_html():
    return "\n".join(f"    <details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)


def receipt_html():
    printed = "".join(f"<code>{html.escape(l)}</code>" for l in RECEIPT_PRINTED)
    return (f'      <div class="printed"><span class="eyebrow">As printed</span>{printed}</div>\n'
            '      <div class="arrow" aria-hidden="true"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 4v16M6 14l6 6 6-6"/></svg></div>\n'
            '      <div class="clean"><span class="eyebrow">In GeoRoam</span><p class="small" style="margin-top:8px">Clear names from the app — screenshot coming soon.</p></div>')


def page(title, description, body, depth, current="", root=None):
    root = root if root is not None else "../" * depth
    nav = [("Features", f"{root}#features"), ("Pricing", f"{root}#pricing"), ("Privacy", f"{root}privacy/"),
           ("FAQ", f"{root}#faq"), ("Support", f"{root}support/")]
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{h}"{cur if n == current else ""}>{n}</a>' for n, h in nav)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; font-src 'self'; script-src 'none'; base-uri 'self'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{root}assets/fonts/inter-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/css/site.css">
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="brand" href="{root}"><img src="{root}assets/img/logo.svg" width="36" height="36" alt=""><span>GEOROAM</span></a>
<nav class="nav" aria-label="Main">{links}</nav>
</div></header>
<main>
{body.replace("{{root}}", root)}
</main>
<footer class="site-footer"><div class="wrap">
<span>© 2026 {html.escape(DEVELOPER)}</span>
<nav aria-label="Legal"><a href="{root}support/">Support</a><a href="{root}privacy/">Privacy Policy</a><a href="{root}terms/">Terms of Use</a></nav>
<span class="tm">Apple, Apple Pay, CarPlay, iPhone and Dynamic Island are trademarks of Apple Inc.</span>
</div></footer>
</body>
</html>
"""


def write(rel, text):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("written", rel)


def support_section(md):
    """The English part of docs/release/support.md (between '## English' and the next '---')."""
    m = re.search(r"## English\s*\n(.*?)\n---", md, flags=re.S)
    if not m:
        raise SystemExit("support.md: no English section")
    text = m.group(1).replace("<CONTACT EMAIL>", SUPPORT_EMAIL)
    # Questions are bold lines followed by their answer.
    return re.sub(r"^\*\*(.+?)\*\*\s*$", r"### \1", text, flags=re.M)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--app-repo", type=pathlib.Path)
    args = parser.parse_args()
    CONTENT.mkdir(exist_ok=True)
    if args.app_repo:
        app = args.app_repo.resolve()
        (CONTENT / "privacy-policy.en.md").write_text((app / "GeoRoam/Resources/Legal/PrivacyPolicy-en.md").read_text(encoding="utf-8"), encoding="utf-8")
        (CONTENT / "policy.json").write_text((app / "GeoRoam/Resources/Legal/PrivacyPolicy.json").read_text(encoding="utf-8"), encoding="utf-8")
        (CONTENT / "support.en.md").write_text(support_section((app / "docs/release/support.md").read_text(encoding="utf-8")), encoding="utf-8")

    updated = json.loads((CONTENT / "policy.json").read_text())["updated"]
    import datetime
    updated_text = datetime.date.fromisoformat(updated).strftime("%-d %B %Y")

    index = (CONTENT / "index.html").read_text(encoding="utf-8")
    index = (index.replace("{{features}}", features_html()).replace("{{plans}}", plans_html())
                  .replace("{{faq}}", faq_html()).replace("{{receipt}}", receipt_html()))
    write("index.html", page("GeoRoam — Trips, Parking & Receipts",
                             "GeoRoam records your trips on its own, counts down your parking on the Lock Screen, reads paper receipts and keeps it all on your iPhone.",
                             index, 0))

    privacy = markdown((CONTENT / "privacy-policy.en.md").read_text(encoding="utf-8"))
    write("privacy/index.html", page("Privacy Policy — GeoRoam", "What data GeoRoam uses, what leaves your iPhone, and your choices.",
                                     f'<article class="wrap doc"><h1>Privacy Policy</h1><p class="small">Last updated {updated_text}</p>\n{privacy}</article>', 1, "Privacy"))

    terms = markdown(f"""GeoRoam is licensed to you under Apple's standard [Licensed Application End User License Agreement]({APPLE_EULA}) (EULA). The same terms are linked from the app's paywall and Settings.

## Subscriptions

Journeys and Journeys + Expenses are auto-renewable subscriptions sold through the App Store. Every paid plan can be tried free for two weeks by new subscribers. Subscriptions renew automatically unless cancelled at least 24 hours before the end of the current period. Manage or cancel anytime in your Apple ID settings, or in GeoRoam: Settings → Subscription & Scans.

## Your data

How GeoRoam handles your data is described in the [Privacy Policy](../privacy/).

## Contact

Questions about these terms: {SUPPORT_EMAIL}.
""")
    write("terms/index.html", page("Terms of Use — GeoRoam", "The terms GeoRoam is offered under.",
                                   f'<article class="wrap doc"><h1>Terms of Use</h1>\n{terms}</article>', 1))

    support = markdown((CONTENT / "support.en.md").read_text(encoding="utf-8"), top=3)
    write("support/index.html", page("Support — GeoRoam", "Answers to common questions and how to reach GeoRoam support.",
                                     f'<article class="wrap doc"><h1>Support</h1><p>Write to us at {SUPPORT_EMAIL}. In the app, Settings → About → Copy Support Info copies the app version and settings — nothing personal — to paste into your message.</p>\n<h2>Common questions</h2>\n{support}</article>', 1, "Support"))

    write("404.html", page("Not found — GeoRoam", "This page doesn't exist.",
                           '<article class="wrap doc"><h1>Page not found</h1><p><a href="{{root}}">Go to the GeoRoam home page</a></p></article>', 0, root=SITE_PATH))


if __name__ == "__main__":
    main()
