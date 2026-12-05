#!/usr/bin/env python3
"""Olive/gold breadth edition, inverted luminance: light map/ALSO/masthead, dark cards/date-check."""
from PIL import Image, ImageDraw, ImageFont
import math, textwrap

W = H = 1024
OLIVE = (43, 48, 22); OLIVE2 = (74, 82, 38); OLIVE3 = (105, 114, 58)
GOLD = (201, 162, 39); GOLD2 = (232, 197, 92); CREAM = (247, 241, 220)
PAPER = (252, 248, 232); INK = (34, 36, 24); MUT = (96, 98, 78)
RED = (178, 44, 32); TEAL = (28, 92, 96); SEA = (35, 94, 104)
F = "/usr/share/fonts/truetype/noto/NotoSans-Condensed%s.ttf"
SER = "/usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf"
def f(sz, bold=False): return ImageFont.truetype(F % ("Bold" if bold else ""), sz)
def sf(sz, bold=False): return ImageFont.truetype(SER % ("Bold" if bold else "Regular"), sz)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, text, font, width, fill=INK, lh=None, maxlines=9):
    lh = lh or font.size + 2
    for ln in wrap(text, font, width)[:maxlines]:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

# ---------- top ticker strip (dark band, light type) ----------
d.rectangle([0, 0, W, 34], fill=(24, 26, 14))
d.rectangle([0, 0, 118, 34], fill=GOLD)
d.text((10, 7), "FRI 4 DEC", font=f(19, True), fill=INK)
ticker = "BTC ~$51,100  |  BRENT ~$93  |  GOLD ~$3,735/OZ  |  SENSEX 83,796.94 (+0.52%)  |  STOXX -0.25%  |  PAYROLLS -6,000"
d.text((128, 8), ticker, font=f(17, True), fill=GOLD2)

# ---------- left map column (light panel) ----------
d.rectangle([0, 34, 274, 622], fill=CREAM)
d.text((12, 42), "WHERE IT HAPPENED", font=f(19, True), fill=OLIVE)
d.text((12, 63), "13 lead stories · pins = story nos.", font=f(12), fill=MUT)
# stylised continents (dark blobs) on pale sea panel
d.rounded_rectangle([10, 84, 264, 356], 8, fill=(214, 226, 214), outline=OLIVE, width=2)
for gx2 in range(34, 264, 28): d.line([gx2, 86, gx2, 354], fill=(178, 196, 178), width=1)
for gy2 in range(112, 356, 28): d.line([12, gy2, 262, gy2], fill=(178, 196, 178), width=1)
lands = [
 [(18,118),(42,100),(78,102),(92,122),(74,142),(52,150),(34,140)],          # N America
 [(58,168),(82,162),(90,196),(76,246),(64,252),(56,204)],                    # S America
 [(112,108),(138,96),(152,112),(140,130),(116,130)],                         # Europe
 [(116,140),(152,138),(164,172),(146,226),(128,214),(114,176)],              # Africa
 [(152,104),(214,92),(252,112),(240,142),(206,150),(196,176),(178,150),(156,132)],  # Asia
 [(196,238),(240,232),(254,254),(226,270),(200,262)],                        # Australia
]
for poly in lands:
    d.polygon(poly, fill=(74, 82, 38), outline=(43, 48, 22))
for (tx, ty, lab, lc) in [(34,152,"AMERICAS",INK),(112,132,"EUROPE",CREAM),(124,196,"AFRICA",CREAM),(196,124,"ASIA",CREAM),(204,272,"OCEANIA",INK)]:
    d.text((tx, ty), lab, font=f(10, True), fill=lc)
pins = {7:(48,124),6:(124,112),3:(166,112),2:(188,104),5:(172,152),13:(156,168),
        4:(140,148),8:(198,172),12:(234,128),11:(222,148),10:(66,138),9:(86,166),1:(242,222)}
for n, (x, y) in pins.items():
    d.ellipse([x-10, y-10, x+10, y+10], fill=GOLD, outline=OLIVE, width=2)
    t = str(n); d.text((x-d.textlength(t, font=f(12, True))/2, y-7), t, font=f(12, True), fill=INK)
d.text((16, 330), "Papua 1 · Sarov 2 · Hormuz 5 · Gaza 4", font=f(12, True), fill=OLIVE)
# date-check box under map (dark block)
d.rounded_rectangle([10, 366, 264, 612], 8, fill=(30, 34, 16), outline=RED, width=3)
d.rectangle([10, 366, 264, 398], fill=GOLD)
d.text((18, 371), "! DATE CHECK — NOT FRI 4 DEC", font=f(15, True), fill=INK)
dc = [
 "Hormuz: 1-tanker claim = Thu 3 Dec;",
 "a similar 3-tanker claim = 1 Dec.",
 "Sarov blast = Thu night 3 Dec,",
 "disclosed Fri. Radiation normal.",
 "Gaza 22,500 flooded/damaged tents",
 "announced Thu; child drowned Wed.",
 "Houthi debris injuring 4 = Thu;",
 "Fri = 2nd night interception.",
 "Papua unrest 1–2 Dec; toll Fri.",
 "Ethiopia amendment passed Thu;",
 "Fri proclamation takes effect 8 Dec.",
 "Only Fri developments dated today.",
]
y = 404
for ln in dc:
    d.text((18, y), ln, font=f(13), fill=CREAM); y += 15
d.text((18, y+1), "41 stories · each 2 sources", font=f(14, True), fill=GOLD2)

# ---------- right hero: Hormuz CLAIM ----------
hx, hy, hw, hh = 282, 42, 734, 252
d.rounded_rectangle([hx, hy, hx+hw, hy+hh], 10, fill=(198, 222, 218), outline=OLIVE, width=3)
d.rectangle([hx+hw//2, hy+3, hx+hw-3, hy+hh-3], fill=SEA)  # right half of strait dark
# dark sky / land masses over a pale strait
d.rectangle([hx+3, hy+3, hx+hw-3, hy+86], fill=(52, 46, 30))
d.polygon([(hx, hy+86), (hx+300, hy+52), (hx+520, hy+86), (hx+hw, hy+60), (hx+hw, hy+118), (hx, hy+140)], fill=(74, 62, 34))
d.polygon([(hx, hy+hh), (hx+260, hy+hh-58), (hx+560, hy+hh-40), (hx+hw, hy+hh-72), (hx+hw, hy+hh)], fill=(43, 48, 22))
for i in range(26):  # sea sparkle
    x = hx + 24 + (i * 53) % 690; y = hy + 128 + (i * 29) % 74
    d.line([x, y, x+16, y], fill=(90, 140, 140), width=2)
def tanker(cx, cy, s=1.0):
    d.polygon([(cx-58*s, cy), (cx+58*s, cy), (cx+42*s, cy+18*s), (cx-42*s, cy+18*s)], fill=(38, 38, 42))
    d.rectangle([cx-44*s, cy-13*s, cx+30*s, cy], fill=(120, 52, 36))
    d.rectangle([cx+30*s, cy-26*s, cx+48*s, cy], fill=CREAM)
    for k in range(4):  # flames + smoke
        fx = cx - 34*s + k*20*s
        d.polygon([(fx, cy-12*s), (fx+9*s, cy-44*s-(k%2)*12*s), (fx+18*s, cy-12*s)], fill=(240, 120, 30))
        d.polygon([(fx+4*s, cy-12*s), (fx+9*s, cy-32*s), (fx+14*s, cy-12*s)], fill=GOLD2)
        d.ellipse([fx-2, cy-78*s-k*4, fx+24*s, cy-52*s-k*4], fill=(70, 66, 60, 170))
tanker(hx+150, hy+168, 1.0); tanker(hx+372, hy+150, 0.82); tanker(hx+582, hy+176, 0.92)
for (mx, my) in [(hx+252, hy+196), (hx+472, hy+190), (hx+662, hy+150)]:  # mines
    d.ellipse([mx-11, my-11, mx+11, my+11], fill=(30, 30, 34))
    for a in range(0, 360, 45):
        d.line([mx, my, mx+17*math.cos(math.radians(a)), my+17*math.sin(math.radians(a))], fill=(30, 30, 34), width=3)
d.text((hx+18, hy+96), "2 north of Khasab", font=f(14, True), fill=GOLD2)
d.text((hx+520, hy+104), "1 near Musandam", font=f(14, True), fill=GOLD2)
# hero text panel (light block)
d.rectangle([hx, hy, hx+hw, hy+74], fill=CREAM)
d.rectangle([hx, hy, hx+118, hy+74], fill=RED)
d.text((hx+12, hy+8), "5 · CLAIM", font=f(24, True), fill=(255, 255, 255))
d.text((hx+12, hy+38), "UNVERIFIED", font=f(15, True), fill=GOLD2)
d.text((hx+130, hy+6), "IRAN · HORMUZ — IRGC: 3 tankers hit mines, burned", font=f(24, True), fill=INK)
para(hx+130, hy+38, "Overnight into Fri, says IRGC. No ship names or casualties given; not independently verified. AP · Arab News", f(16), 592, fill=(96, 72, 20), lh=18)

# ---------- 12 lead cards (3 x 4) under hero ----------
leads = [
 ("1 INDONESIA · PAPUA", "62 dead in Papua + 2 in Kendari = 64; 69 hurt, 11,111 displaced; Wamena 39 dead. Announced Fri; unrest 1–2 Dec. Reuters·AP"),
 ("2 RUSSIA · SAROV", "5 staff dead at nuclear-weapons research centre; Thu-night blast disclosed Fri. Powder self-detonated, non-nuclear site, radiation normal. Reuters·AP"),
 ("3 UKRAINE · WAR", "Kyiv says it hit Sverdlov explosives plant, Dzerzhinsk, overnight; 53rd GRAU Arsenal also targeted; governor: 2 industrial sites damaged by drones. Reuters·Ukraine GS"),
 ("4 GAZA · AID", "Winter Emergency Committee Fri: displacement sites are “disaster zones” — move to higher ground. 22,500 tents figure was Thu. Anadolu·ANTARA"),
 ("6 RUSSIA · UK/FRANCE", "Burnham–Macron transcript row grows Fri: UK envoy Nigel Casey tells Russian MFA it is fake; Paris summons senior Russian official. Alleged call 16 Oct. Reuters·AP"),
 ("7 UNITED STATES · JOBS", "Nov payrolls -6,000 vs +90,000 expected; jobless 4.1% to 4.0% as labour force shrank. Oct revised +144,000. Reuters·BLS"),
 ("8 INDIA · RATES", "RBI hikes repo 50bp, 5.50% to 6.00%, MPC 5–1 Fri; Oct retail inflation 6.09%, above 6% tolerance cap; “calibrated tightening”. RBI·Reuters"),
 ("9 MARKETS · CRYPTO", "Bitcoin tests $50,000 Fri, ~$51,100, lowest since Aug 2024 (CoinDesk); US spot BTC ETFs lost $715.6m Thu. Fri snapshot. CoinDesk·Reuters"),
 ("10 TECH · OPENAI", "WSJ Fri: annualised revenue to Nov ~$50bn, flat ~2 months, ~20% below Q4 internal target; Nvidia ~-4% early. Media report. WSJ·Investopedia"),
 ("11 S. KOREA · COURTS", "Seoul appeals court Fri cuts Yoon Suk Yeol 30 to 23 yrs (drone to N. Korea, 2024 martial-law pretext); Kim Yong-hyun 23 yrs, Yeo In-hyung 10. Reuters·Yonhap"),
 ("12 N. KOREA · SUBMARINE", "S. Korean military intel Fri: exterior of first nuclear-powered sub, said 8,700 tons, in final construction; reactor / service date unclear. Reuters·Yonhap"),
 ("13 SAUDI · HOUTHI", "Saudi air defence intercepts Houthi cruise missile toward Riyadh Fri, 2nd straight night. Debris injuring 4 was Thu. Al Jazeera·Gulf News/SPA"),
]
gx, gy, cw, ch = 282, 302, 242, 79
for i, (head, body) in enumerate(leads):
    x = gx + (i % 3) * (cw + 4); y = gy + (i // 3) * (ch + 3)
    if i % 3 == 1:  # centre column light, side columns dark
        d.rounded_rectangle([x, y, x+cw, y+ch], 6, fill=PAPER, outline=OLIVE, width=2)
        d.rectangle([x, y, x+cw, y+19], fill=OLIVE)
        d.text((x+7, y+2), head, font=f(14, True), fill=GOLD2)
        para(x+7, y+22, body, f(12), cw-14, fill=INK, lh=13, maxlines=4)
    else:
        d.rounded_rectangle([x, y, x+cw, y+ch], 6, fill=(43, 48, 22) if i % 2 else (56, 62, 32), outline=GOLD, width=2)
        d.rectangle([x, y, x+cw, y+19], fill=GOLD if i % 2 else GOLD2)
        d.text((x+7, y+2), head, font=f(14, True), fill=INK)
        para(x+7, y+22, body, f(12), cw-14, fill=CREAM, lh=13, maxlines=4)

# ---------- ALSO ticker-style strip: 28 one-liners, 2 cols ----------
also = [
 "14 OECD raises world growth to 3.2% in 2026, 3.3% 2027–28, Fri — OECD·Reuters",
 "15 EU anti-subsidy duties: China tyres 23.89–24.01%, light thermal paper 28.8–70.5%, 5 yrs — Reuters·MLex",
 "16 Mercosur leaders in Montevideo Fri amid Milei–Lula tension; collective vs solo trade — Reuters·CNA",
 "17 Abby Choi's ex-husband + 2 ex-in-laws guilty in Hong Kong Fri, life in jail — AP·BBC",
 "18 Ethiopia parliament Fri: amended constitution effective 8 Dec; amendment passed Thu — Abay/Fana·EBC",
 "19 France + UK lead Paris talks Fri, ~40 nations, on Russia “shadow fleet” sanctions — Reuters·Le Monde",
 "20 Estonia FM Tsahkna Fri: will close Baltic to Russia if it attacks EU/NATO — RND/Spiegel·DW",
 "21 Kyiv mayor declares Fri mourning; city sometimes has 700MW of 1,600MW needed — Reuters·SRN",
 "22 Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi, officially training accident, other reports link Houthi attack — SANA·MEE",
 "23 Trump Fri: doesn't expect Putin at Florida G20 14–15 Dec; Russia sends senior official — AP·NY Post",
 "24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m; outcome unconfirmed — Reuters·AP",
 "25 Japan weighs 5-yr defence ~¥70tn ($439bn) vs current ¥43tn plan; not decided — Reuters·Traders Union",
 "26 France Fri to back EU authorisation of Tesla assisted driving ahead of 15 Dec vote — Reuters·CryptoBriefing",
 "27 Six EU public banks plan ≥€500m defence-infrastructure funds, two funds possible 2027 — Reuters·Euronext",
 "28 Tesla sends assisted-driving upgrade to some China models Fri; ready 2–6 weeks after — Reuters·CarNewsChina",
 "29 Kioxia files draft US listing, buyback up to 25% of shares, ¥2.2tn, Fri — Reuters·Morningstar",
 "30 AirAsia Fri: mandatory carbon surcharge RM2–RM15, intl flights from 15 Jan — Reuters·AFP",
 "31 Sensex closes Fri +429.57 (+0.52%) at 83,796.94; Nifty +50.40 to 25,698.90 — Hindu BL·TradeBrains",
 "32 Europe shares open lower Fri: STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 gains — Reuters·Sharecast",
 "33 Brent ~$93, gold ~$3,735/oz in Fri snapshot amid US–Iran tension, safe-haven demand — Moneycontrol·Hindu BL",
 "34 Verstappen fastest Abu Dhabi FP1 Fri, 1:26.381; Leclerc +0.254s, Hamilton +0.292 — BBC·F1i",
 "35 Real Madrid Fri extends captain Fede Valverde's contract to 30 June 2031 — Real Madrid·Reuters",
 "36 Andhra chase 204/5, beat Punjab 203/8 by 5 wkts, first Syed Mushtaq Ali final — IANS·UniqueScores",
 "37 BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain v Sri Lanka 13–27 Dec — Reuters·ESPNcricinfo",
 "38 Capt. Amarinder Singh leaves BJP, rejoins Congress Fri after five years — Hindu BL·Devdiscourse",
 "39 Esther Wanja Muthoni, Kenyan mother once given 100 lashes in Saudi, home with baby Fri; verdict overturned 28 Nov — People Daily·Sing'Oei",
 "40 M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Islands, depth 10km — USGS·Earth Alerts",
 "41 Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162 Fri; face Andhra in Sunday final — Hollywoodbets·TechWordNews",
]
ay = 630
d.rectangle([0, ay, W, H], fill=CREAM)
d.rectangle([512, ay+26, W, 946], fill=(43, 48, 22))  # right ALSO column dark
d.rectangle([0, ay, W, ay+26], fill=(30, 34, 16))
d.text((12, ay+3), "ALSO TODAY — 28 MORE, EACH TWO SOURCES", font=f(18, True), fill=GOLD2)
d.text((760, ay+4), "14 – 41", font=f(18, True), fill=GOLD2)
for i, s in enumerate(also):
    col, row = i // 14, i % 14
    x = 8 + col * 512; y = ay + 30 + row * 20
    if row % 2 == 0: d.rectangle([x-4, y-1, x+504, y+18], fill=(60, 66, 36) if col else (238, 226, 188))
    sz = 13
    while sz > 9 and d.textlength(s, font=f(sz)) > 500: sz -= 1
    d.text((x, y + (13 - sz) // 2), s, font=f(sz), fill=CREAM if col else INK)

# ---------- bottom masthead ----------
my = 946
d.rectangle([0, my, W, H], fill=GOLD)
d.rectangle([0, my, W, my+5], fill=(30, 34, 16))
d.text((16, my+12), "THE WORLD IN ONE DAY", font=sf(40, True), fill=INK)
d.text((16, my+56), "Friday 4 December 2026 · 41 stories · numbers keep their meaning · sources on every line", font=f(16, True), fill=INK)
d.rounded_rectangle([806, my+14, 1008, my+64], 8, fill=(30, 34, 16))
d.text((830, my+20), "41 STORIES", font=f(26, True), fill=GOLD2)
d.text((846, my+48), "13 lead + 28 also", font=f(13, True), fill=CREAM)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
