#!/usr/bin/env python3
"""Draw the Dec 6 2026 world-news front page (1024x1024 PNG) with Pillow.

This is the drawing script only. The bounty entry program is main.py,
which simply copies the finished entry.png to the output directory
(stdlib only, no network, deterministic).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(draw, text, fnt, x, y, max_w, line_h, max_lines=None, fill=(0, 0, 0)):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        # trim last line so the ellipsis fits
        while lines and draw.textlength(lines[-1] + "...", font=fnt) > max_w:
            lines[-1] = lines[-1][:-1].rstrip()
        lines[-1] = lines[-1] + "..."
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += line_h
    return y

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)
INK = (0, 0, 0)
RED = (139, 0, 0)
GREY = (80, 80, 80)
M = 26
CW = W - 2 * M

# ---- Masthead ----
d.text((W // 2, 20), "THE WORLD", font=font(SERIF, 64), fill=INK, anchor="ma")
d.text((W // 2, 88), "SUNDAY 6 DECEMBER 2026  •  30 STORIES  •  6 REGIONS",
       font=font(SANS_B, 13), fill=INK, anchor="ma")
d.line([(M, 112), (W - M, 112)], fill=INK, width=3)
d.line([(M, 116), (W - M, 116)], fill=INK, width=1)

# ---- Lead ----
y = 128
d.text((M, y), "LEAD  —  UNITED STATES  •  5 DEC 2026", font=font(SANS_B, 12), fill=RED)
y += 20
y = draw_wrapped(d, "Firing squad executes Fort Hood gunman — first US military execution in 65 years",
                 font(SERIF, 25), M, y, CW, 30, max_lines=2)
y += 4
y = draw_wrapped(d, "Nidal Hasan, 56, was executed at Fort Hood, Texas, on 5 Dec, 17 years after killing 13 people in 2009. "
                 "The 14-soldier firing squad — four live rounds, nine blanks — pronounced him dead at 1:17 p.m. "
                 "It was the military's first execution since 1961 and its first by firing squad since World War II.",
                 font(SANS, 12), M, y, CW, 16, max_lines=3)
d.line([(M, 272), (W - M, 272)], fill=INK, width=2)

# ---- Headline panels: 3 cols x 2 rows ----
panels = [
    ("MIDDLE EAST  •  5 DEC", "Gaza braces for a new storm",
     "Three storms have flooded or damaged 103,630 tents and affected 220,000 displaced people since early Nov. A new storm is due Sun-Mon, with winds to 60 km/h."),
    ("ASIA  •  5 DEC", "Eight killed at Reko Diq mine",
     "Gunmen stormed Barrick's copper-gold mine in Pakistan, taking dozens hostage. One Australian and two South Africans were among the eight killed. The BLF claimed the attack."),
    ("MIDDLE EAST  •  5 DEC", "Missile for Riyadh shot down",
     "The Saudi-led coalition intercepted a Houthi ballistic missile aimed at Riyadh, then launched a 'decisive response'. The Houthis threatened a Riyadh tower and Aramco HQ."),
    ("MIDDLE EAST  •  4 DEC", "F-16 down near Hormuz; pilot saved",
     "A US F-16 went down near the Strait of Hormuz on 4 Dec. The pilot ejected and was picked up by a US drone boat off Oman, in good condition. Cause under inquiry."),
    ("EUROPE  •  6 DEC", "Ukraine hits missile-fuel plant",
     "Ukrainian missiles and drones struck the Redkino chemical plant in Tver overnight on 6 Dec, with at least 10 explosions reported. The site makes cruise-missile fuel."),
]
pw = (CW - 20) // 3
ph = 128
px0, py0 = M, 284
for i, (kick, head, body) in enumerate(panels):
    cx = px0 + (i % 3) * (pw + 10)
    cy = py0 + (i // 3) * (ph + 10)
    d.rectangle([cx, cy, cx + pw, cy + ph], outline=INK, width=1)
    d.text((cx + 8, cy + 7), kick, font=font(SANS_B, 10), fill=RED)
    draw_wrapped(d, head, font(SERIF, 15), cx + 8, cy + 24, pw - 16, 18, max_lines=2)
    draw_wrapped(d, body, font(SANS, 10), cx + 8, cy + 62, pw - 16, 13, max_lines=5)
# numbers box, row 2 col 3
cx = px0 + 2 * (pw + 10)
cy = py0 + 1 * (ph + 10)
d.rectangle([cx, cy, cx + pw, cy + ph], outline=INK, width=1)
d.text((cx + 8, cy + 7), "BY THE NUMBERS  •  6 DEC", font=font(SANS_B, 10), fill=RED)
nums = ["103,630  tents flooded in Gaza",
        "600,000+  Russian troops killed — MI6",
        "26  killed in Fujian tunnel fire",
        "$1.5tn  US defence budget sought",
        "23 hrs  — new US trading day"]
ny = cy + 26
for n in nums:
    d.text((cx + 8, ny), n, font=font(SANS, 10), fill=INK)
    ny += 16
d.text((cx + 8, ny + 4), "Full sources: SOURCES.md", font=font(SANS, 9), fill=GREY)

# ---- Day in brief ----
by = py0 + 2 * ph + 10 + 14  # 566
d.text((M, by), "DAY IN BRIEF  —  24 MORE STORIES", font=font(SANS_B, 13), fill=INK)
d.line([(M, by + 20), (W - M, by + 20)], fill=INK, width=2)

brief = [
    ("N. AMERICA • 5 DEC", "Trump defends Iran war at Reagan Library",
     "Calls the war 'the right decision', seeks a $1.5tn defence budget and 'peace through strength'."),
    ("N. AMERICA • 4 DEC", "TSMC breaks ground on 5th Arizona fab",
     "Trump attends the Phoenix ceremony; TSMC's planned US investment stays at $265bn."),
    ("N. AMERICA • 4 DEC", "Nvidia delays quarterly filing",
     "Cites 'material weaknesses' in internal controls; shares fell more than 7% on Friday."),
    ("N. AMERICA • 6 DEC", "US stocks go to 23 hours a day",
     "Nasdaq and NYSE Arca start 23/5 trading on Sun 9 p.m. ET; the 9:30 a.m. open is unchanged."),
    ("N. AMERICA • 5 DEC", "AI labs warn on internet cryptography",
     "Anthropic and OpenAI say unreleased models found weaknesses; 'no immediate threat'."),
    ("N. AMERICA • 5 DEC", "Trump: firms face up to 300% tariffs",
     "Companies that sell in the US without building factories there face 100-300% tariffs."),
    ("MIDDLE EAST • 5 DEC", "CIA: US needs no deal with Iran",
     "Ratcliffe says the blockade will leave Iran with no oil income by the end of 2026."),
    ("MIDDLE EAST • 5 DEC", "Indian tanker hit; all 33 crew safe",
     "MT Desh Viraat was hit by an unknown projectile at Fujairah anchorage, UAE."),
    ("MIDDLE EAST • 5 DEC", "Iran: five tankers catch fire in Hormuz",
     "Iran's Guards say five tankers were hit by blasts while using a route Tehran bars."),
    ("MIDDLE EAST • 5 DEC", "Houthis hit Farasan port pier",
     "A missile struck a Red Sea port pier; a power-station attack was foiled. No injuries."),
    ("MIDDLE EAST • 5 DEC", "Qatar 'trying everything' for a deal",
     "Qatar's PM says Doha is working with Pakistan to advance a US-Iran peace agreement."),
    ("MIDDLE EAST • 6 DEC", "Singer pauses Riyadh show in alert",
     "A concert in Riyadh paused during a missile threat; the danger later passed."),
    ("ASIA • 5 DEC", "China space test alarms US admiral",
     "A late-Oct test fired a projectile from orbit at a missile; the US calls it 'brazen'."),
    ("ASIA • 5 DEC", "Fujian tunnel fire kills 26",
     "A truck caught fire in the Jikeng tunnel late on 4 Dec, trapping a bus behind it."),
    ("ASIA • 6 DEC", "China-linked hackers used AI, NYT says",
     "Hackers are suspected of AI-powered breaches at US agencies, incl. CIA and FBI networks."),
    ("OCEANIA • 5 DEC", "Tasmania fires burn 18,900 hectares",
     "Flinders Island: 17,400 ha; Triabunna: 1,500 ha. Strong winds hamper containment."),
    ("EUROPE • 5 DEC", "France to halve Russian tourist visas",
     "Tourist visas for Russians will be cut by half in 2027, from 2025 levels."),
    ("EUROPE • 5 DEC", "MI6: 600,000+ Russians killed in Ukraine",
     "Metreweli puts Russian casualties above 1.6m and warns of 'catastrophic' AI risks."),
    ("EUROPE • 5 DEC", "Inter fight back for 4-4 draw",
     "Inter trailed Frosinone 4-1 at half-time; Esposito scored a stoppage-time equaliser."),
    ("EUROPE • 5 DEC", "Man Utd win; Liverpool and City slip",
     "Man Utd beat Coventry 3-1. Chelsea beat Liverpool 3-0; Man City drew 1-1 at Brentford."),
    ("EUROPE • 5 DEC", "Raphinha reaches 100 Barcelona goals",
     "His brace helped Barcelona beat Celta Vigo 4-1 and move nine points clear in La Liga."),
    ("LATIN AMERICA • 5 DEC", "Brazil's Lula has lesion removed",
     "A basal-cell lesion was removed from his right arm; he resumes duties on Monday."),
    ("AFRICA • 5 DEC", "Gambia votes for president",
     "Incumbent Adama Barrow seeks a third term; counting was under way on 6 Dec."),
    ("OCEANIA • 5 DEC", "Sixers win WBBL final by one wicket",
     "Sydney beat Perth 124/9 to 123/9, with one ball left; Gardner made 40 and took 3-15."),
]
col_w = (CW - 16) // 2
iy = by + 28
for idx, (kick, head, body) in enumerate(brief):
    col = idx // 12
    row = idx % 12
    x = M + col * (col_w + 16)
    y = iy + row * 33
    d.text((x, y), kick + " — " + head, font=font(SANS_B, 10), fill=INK)
    # truncate title line if too wide
    draw_wrapped(d, body, font(SANS, 10), x, y + 13, col_w, 12, max_lines=1)
    # thin separator every 3 items
    if row % 3 == 2 and row != 11:
        d.line([(x, y + 30), (x + col_w, y + 30)], fill=(210, 210, 210), width=1)

# footer
d.text((W // 2, 1006), "Drawn in code  •  Every story sourced in SOURCES.md  •  Dates are the event / report dates, 5-6 Dec 2026",
       font=font(SANS, 9), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
