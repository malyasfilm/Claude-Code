#!/usr/bin/env python3
"""Baut die E-Mail-Entwürfe der Kampfakquise als PDF.

Zwei Fassungen:
  intern/  : jede .md-Datei wie sie ist (DE + EN, mit Hinweisen), 1:1 als PDF
  en/      : nur die englischen Mails für Abdeladim Mis, ohne interne Hinweise

Weg: pandoc (md -> html) -> google-chrome --headless --print-to-pdf
Aufruf: python3 tools/build-kampfakquise-emails-pdf.py <emails-ordner> <ausgabe-ordner>
"""
import re, subprocess, sys, tempfile, pathlib

SRC = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])

CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #111; }
h1 { font-size: 18pt; border-bottom: 3px solid #b8001f; padding-bottom: 4px; }
h2 { font-size: 13.5pt; color: #b8001f; margin-top: 22px; page-break-after: avoid; }
h3 { font-size: 11pt; background: #f1f1f1; padding: 3px 6px; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 9.5pt; margin: 8px 0; }
th, td { border: 1px solid #bbb; padding: 4px 6px; vertical-align: top; text-align: left; }
th { background: #eee; }
hr { border: 0; border-top: 1px solid #ccc; margin: 16px 0; }
.foot { margin-top: 24px; font-size: 8.5pt; color: #666; }
"""

SIG_EN = """[COACH NAME]  
Coach of Abdeladim Mis · Berliner TSC  
[PHONE/WHATSAPP] · [E-MAIL]

Photo & video: Malya's Film Prod. – Mohammad Issa, videographer and photographer of Abdeladim Mis / Team Mis  
malyasfilm@gmail.com · +49 152 02090534 · www.malyasfilm.eu"""

FOOT_EN = "Draft – not sent. Malya's Film Prod. for Team Mis, as of 18 December 2026."
FOOT_DE = "Entwurf – nicht versendet. Malya's Film Prod. für Team Mis, Stand 18.12.2026."


def fix_lists(md):
    """pandoc braucht eine Leerzeile vor Listen; im Entwurf fehlt sie oft."""
    out, prev = [], ""
    for ln in md.split("\n"):
        is_item = bool(re.match(r"\s*([-*]|\d+\.)\s", ln))
        prev_item = bool(re.match(r"\s*([-*]|\d+\.)\s", prev))
        if is_item and prev.strip() and not prev_item and not prev.startswith("|"):
            out.append("")
        out.append(ln)
        prev = ln
    return "\n".join(out)


def render(md, pdf, title, foot):
    md = fix_lists(md)
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        (d / "in.md").write_text(md + f"\n\n<div class=\"foot\">{foot}</div>\n", encoding="utf-8")
        (d / "s.css").write_text(CSS, encoding="utf-8")
        subprocess.run(["pandoc", str(d / "in.md"), "-f", "markdown", "-t", "html5", "-s",
                        "--metadata", f"pagetitle={title}", "--css", str(d / "s.css"),
                        "--embed-resources", "-o", str(d / "o.html")], check=True)
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={pdf}", str(d / "o.html")],
                       check=True, capture_output=True)


# ---------- Englische Fassung für Abdel ----------
TITLES = {
    "01": "Promoters Berlin – KUC, PFB, AGON",
    "02": "Belgium – Alexandre Polizzi (Ultimate Boxing Show), Boxe Belgium, 12 Rounds Promotion",
    "03": "Organisers of previous fights – Halle (Saale), Holzminden",
    "04": "Events – Fight 4 Life (16 January 2027)",
    "05": "Rivals – fight or paid sparring (Meiser, Wall, Cakiqi)",
    "06": "Managers",
    "07": "Sponsors",
}
HEAD = [
    ("Generalsekretariat", "General Secretariat"),
    ("Veranstalter Ultimate Boxing Show", "organiser of the Ultimate Boxing Show"),
    ("Veranstalter Halle", "Organiser Halle"), ("Veranstalter Holzminden", "Organiser Holzminden"),
    (" – über ", " – via "), ("VAE und Frankreich", "UAE and France"),
    ("Filiale Düsseldorf", "Düsseldorf branch"),
    ("AHK Marokko – Deutsch-Marokkanische Industrie- und Handelskammer",
     "AHK Morocco – German-Moroccan Chamber of Industry and Commerce"),
    ("Ausrüster – Venum und Paffen Sport", "Equipment – Venum and Paffen Sport"),
    ("(niedrige Priorität)", "(low priority)"),
]
INTRO_EN = {
    "01": "Sent in German. English version for your information.",
    "02": "Sent in English. Alexandre Polizzi was promoter and matchmaker of your title fight in Charleroi on 15 February 2025 (BoxRec). Best first step: you call or message him yourself, then this email follows. A French version will be added.",
    "03": "Names and addresses of these organisers are not public. Please send them to Mohammad.",
    "04": "Fight 4 Life on 16 January 2027 at Uber Eats Music Hall Berlin: request as a late replacement. Catch the Rookies Vol. 10 (2 October 2027) is covered by the PFB email.",
    "05": "The boxers' direct contacts are not public, so requests go through their promoters. Tone: respectful and sporting, no challenges through the press.",
    "06": "Only verified manager contact with a management offer so far: Prolific Boxing. Further managers only after a recommendation from the BDB or a promoter.",
}
PACKAGE_EN = """## New package: "Fight Partner" (one fight)

An entry option for companies that do not want an annual package. It complements Gold, Silver and Bronze from the sponsorship deck.

| Service | Scope |
|---|---|
| Logo on fight wear | Trunks or robe, one fight |
| Tagged posts or reels | 2 (announcement and result) on Abdel's Instagram, also on Facebook |
| Fight-week story series | 3 to 5 tagged stories with link |
| Images for the partner | 10 edited photos by Malya's Film Prod. for the partner's own use |
| Duration | Fight week until 7 days after the fight |

**Guide price: €750 net per fight, range €500 to €1,500** (depending on logo position and size of the event). Final price set by Team Mis.

Annual packages from the deck: Bronze €1,000–2,000, Silver €2,500–4,500, Gold €6,000–9,000 net per year.
"""

OVERVIEW_EN = """# Emails Abdeladim Mis – overview

All emails are drafts. Nothing has been sent. Every email is sent only after approval by Mohammad.

## Facts used in all emails

| Item | Value |
|---|---|
| Record | 8-3-0, 6 KOs, 11 fights, 50 rounds (BoxRec ID 1141754) |
| Division, fight weight | Super welterweight, 69.85 kg |
| Titles | WBF International (12 Oct 2024, Holzminden, KO 6), WBF Intercontinental (15 Feb 2025, Charleroi, TKO 3) |
| Height, origin, home | 182 cm, born in Safi (Morocco), lives in Berlin |
| Availability | Available now |
| Licence | BDB pro licence for 2027 being renewed (previous licence valid until 31 Dec 2025) |
| Reach | Instagram 35,600, Facebook 8,100, 75,356 Instagram views in 30 days |
| Sender | Abdel's coach at Berliner TSC |

## Still needed before sending

- Coach's name, phone/WhatsApp and email
- Link to the highlight video (YouTube, unlisted is fine)
- Names and contacts of the organisers in Halle and Holzminden
- Confirmation that you still hold the WBF International title
- Email or WhatsApp of Alexandre Polizzi, if you have it

## Signature under every email

""" + SIG_EN + """

## Sending order

| Wave | Recipients |
|---|---|
| 1 | KUC (Almin Kuc), PFB (Mario G. Pokowietz), Fight 4 Life |
| 2 | AGON (Ingo Volckmann), teams of Meiser, Wall, Cakiqi |
| 3 | Alexandre Polizzi first, then Boxe Belgium, 12 Rounds Promotion; organisers Halle and Holzminden |
| 4 | Managers (Prolific Boxing), sponsors |

Follow-up: 4 working days after sending, by phone or WhatsApp.
"""


def en_section(sec):
    """Heading + EN email of one '## ' section, or None if there is no EN email."""
    lines = sec.split("\n")
    head = lines[0]
    for a, b in HEAD:
        head = head.replace(a, b)
    out, take = [], False
    for ln in lines[1:]:
        if ln.startswith("### "):
            take = ln.startswith("### EN")
            if take:
                m = re.match(r"### EN\s*\((.+)\)", ln)
                if m:
                    out.append(f"### {m.group(1).capitalize()}")
            continue
        if ln.startswith("**Vor Versand") or ln.startswith("Abass Baraou:"):  # interne Hinweise nach der Mail
            take = False
            continue
        if take:
            out.append(ln)
    if not out:
        return None
    body = "\n".join(out).strip().rstrip("-").strip()
    body = body.replace("[Signature EN]", "\n" + SIG_EN).replace("[TRAINER NAME]", "[COACH NAME]").replace("[LINK FIGHT-PROFIL]", "[LINK FIGHT PROFILE]")
    return f"## {head}\n\n{body}\n"


def build_en(f):
    key = f.name[:2]
    if key == "00":
        return OVERVIEW_EN
    text = f.read_text(encoding="utf-8")
    secs = re.split(r"\n## ", text)
    parts = [f"# {TITLES[key]}\n"]
    if key in INTRO_EN:
        parts.append(INTRO_EN[key] + "\n")
    if key == "07":
        parts.append(PACKAGE_EN)
    for s in secs[1:]:
        r = en_section(s)
        if r:
            parts.append("---\n\n" + r)
    return "\n".join(parts)


(OUT / "en").mkdir(parents=True, exist_ok=True)
(OUT / "intern").mkdir(parents=True, exist_ok=True)
for f in sorted(SRC.glob("0*.md")):
    stem = f.stem
    md_en = build_en(f)
    left = [w for w in ("Vor Versand", "Versandsprache", "Anhang:", "zur Kontrolle", "nicht belegt") if w in md_en]
    assert not left, (f.name, left)
    render(md_en, OUT / "en" / f"{stem}-EN.pdf", stem, FOOT_EN)
    render(f.read_text(encoding="utf-8"), OUT / "intern" / f"{stem}.pdf", stem, FOOT_DE)
    print("ok", stem)
