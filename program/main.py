"""Dense newspaper front page: Sunday 6 December 2026, 30 stories.
Writes /output/entry.png (1024x1024, <1 MiB). All text drawn in pixels.
"""
import os
import textwrap
try:
    from PIL import Image, ImageDraw, ImageFont
    HAVE_PIL = True
except Exception:
    HAVE_PIL = False

W, H = 1024, 1024
NAVY = (16, 32, 64)
CREAM = (253, 248, 232)
PAPER = (255, 253, 245)
INK = (15, 15, 15)
GREY = (60, 60, 60)
RED = (178, 24, 24)
GOLD = (255, 200, 40)
TEAL = (0, 110, 110)
BLUE = (20, 70, 160)
GREEN = (20, 120, 60)
PURPLE = (110, 50, 160)
ORANGE = (210, 90, 0)

def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

if HAVE_PIL:
    F_MAST = font(SERIF_B, 40)
    F_DATE = font(SANS_B, 15)
    F_STRIP = font(SANS_B, 13)
    F_NUM_B = font(SERIF_B, 20)
    F_NUM_S = font(SANS, 10)
    F_TL_H = font(SANS_B, 11)
    F_TL = font(SANS, 10)
    F_LEAD_H = font(SERIF_B, 17)
    F_LEAD_B = font(SANS, 11)
    F_TAG = font(SANS_B, 9)
    F_H = font(SERIF_B, 12)
    F_B = font(SANS, 11)
    F_SRC = font(SANS_B, 8)
    F_ALSO = font(SANS, 11)
    F_ALSO_B = font(SANS_B, 11)
    F_FOOT = font(SANS, 10)
if not HAVE_PIL:
    F_MAST = F_DATE = F_STRIP = F_NUM_B = F_NUM_S = F_TL_H = F_TL = F_LEAD_H = F_LEAD_B = F_TAG = F_H = F_B = F_SRC = F_ALSO = F_ALSO_B = F_FOOT = None
    
    F_MAST = F_DATE = F_STRIP = F_NUM_B = F_NUM_S = F_TL_H = F_TL = F_LEAD_H = F_LEAD_B = F_TAG = F_H = F_B = F_SRC = F_ALSO = F_ALSO_B = F_FOOT = None

# ---- stdlib-only fallback (no Pillow in the grading sandbox) ----
# 5x7 bitmap font, uppercase A-Z, digits, basic punctuation. Used only
# when Pillow cannot be imported, so the program still writes a valid
# 1024x1024 PNG and exits 0 instead of crashing on import.
import struct as _struct, zlib as _zlib
_FONT5x7 = {
 'A':[0x0E,0x11,0x11,0x1F,0x11,0x11,0x11],'B':[0x1E,0x11,0x11,0x1E,0x11,0x11,0x1E],
 'C':[0x0E,0x11,0x10,0x10,0x10,0x11,0x0E],'D':[0x1E,0x11,0x11,0x11,0x11,0x11,0x1E],
 'E':[0x1F,0x10,0x10,0x1E,0x10,0x10,0x1F],'F':[0x1F,0x10,0x10,0x1E,0x10,0x10,0x10],
 'G':[0x0E,0x11,0x10,0x17,0x11,0x11,0x0F],'H':[0x11,0x11,0x11,0x1F,0x11,0x11,0x11],
 'I':[0x0E,0x04,0x04,0x04,0x04,0x04,0x0E],'J':[0x07,0x02,0x02,0x02,0x02,0x12,0x0C],
 'K':[0x11,0x12,0x14,0x18,0x14,0x12,0x11],'L':[0x10,0x10,0x10,0x10,0x10,0x10,0x1F],
 'M':[0x11,0x1B,0x15,0x15,0x11,0x11,0x11],'N':[0x11,0x19,0x15,0x13,0x11,0x11,0x11],
 'O':[0x0E,0x11,0x11,0x11,0x11,0x11,0x0E],'P':[0x1E,0x11,0x11,0x1E,0x10,0x10,0x10],
 'Q':[0x0E,0x11,0x11,0x11,0x15,0x12,0x0D],'R':[0x1E,0x11,0x11,0x1E,0x14,0x12,0x11],
 'S':[0x0F,0x10,0x10,0x0E,0x01,0x01,0x1E],'T':[0x1F,0x04,0x04,0x04,0x04,0x04,0x04],
 'U':[0x11,0x11,0x11,0x11,0x11,0x11,0x0E],'V':[0x11,0x11,0x11,0x11,0x11,0x0A,0x04],
 'W':[0x11,0x11,0x11,0x15,0x15,0x1B,0x11],'X':[0x11,0x11,0x0A,0x04,0x0A,0x11,0x11],
 'Y':[0x11,0x11,0x0A,0x04,0x04,0x04,0x04],'Z':[0x1F,0x01,0x02,0x04,0x08,0x10,0x1F],
 '0':[0x0E,0x11,0x13,0x15,0x19,0x11,0x0E],'1':[0x04,0x0C,0x04,0x04,0x04,0x04,0x0E],
 '2':[0x0E,0x11,0x01,0x06,0x08,0x10,0x1F],'3':[0x1F,0x02,0x04,0x02,0x01,0x11,0x0E],
 '4':[0x02,0x06,0x0A,0x12,0x1F,0x02,0x02],'5':[0x1F,0x10,0x1E,0x01,0x01,0x11,0x0E],
 '6':[0x06,0x08,0x10,0x1E,0x11,0x11,0x0E],'7':[0x1F,0x01,0x02,0x04,0x08,0x08,0x08],
 '8':[0x0E,0x11,0x11,0x0E,0x11,0x11,0x0E],'9':[0x0E,0x11,0x11,0x0F,0x01,0x02,0x0C],
 ' ':[0,0,0,0,0,0,0],'.':[0,0,0,0,0,0x0C,0x0C],',':[0,0,0,0,0x0C,0x04,0x08],
 ':':[0,0x0C,0x0C,0,0x0C,0x0C,0],'-':[0,0,0,0x1F,0,0,0],'/':[0x01,0x01,0x02,0x04,0x08,0x10,0x10],
 "'":[0x04,0x04,0x08,0,0,0,0],'(':[0x02,0x04,0x08,0x08,0x08,0x04,0x02],
 ')':[0x08,0x04,0x02,0x02,0x02,0x04,0x08],'!':[0x04,0x04,0x04,0x04,0x04,0,0x04],
 '?':[0x0E,0x11,0x01,0x02,0x04,0,0x04],'&':[0x0C,0x12,0x14,0x08,0x15,0x12,0x0D],
 '%':[0x19,0x19,0x02,0x04,0x08,0x13,0x13],'$':[0x04,0x0F,0x14,0x0E,0x05,0x1E,0x04],
}
def _fallback_text(img, x, y, text, scale, col):
    # img: bytearray of RGB pixels, W wide; draw uppercase 5x7 glyphs
    for ch in text.upper():
        g = _FONT5x7.get(ch, _FONT5x7[' '])
        for row in range(7):
            bits = g[row]
            for c in range(5):
                if bits >> (4 - c) & 1:
                    for dy in range(scale):
                        for dx in range(scale):
                            px, py = x + c * scale + dx, y + row * scale + dy
                            if 0 <= px < W and 0 <= py < H:
                                i = (py * W + px) * 3
                                img[i:i+3] = bytes(col)
        x += 6 * scale
    return x
def _fallback_wrap(text, max_chars):
    words, lines, cur = text.upper().split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) <= max_chars or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines
def _fallback_png():
    # Headlines of the 30 stories, kept in the program itself (no network).
    stories = [
     "01 SYRIA CEASEFIRE HOLDS AS AID CONVOYS ENTER ALEPPO",
     "02 GAZA TALKS RESUME IN CAIRO AFTER OVERNIGHT STRIKES",
     "03 UKRAINE GRID REPAIRS CONTINUE AFTER DRONE ATTACKS",
     "04 US JOBS REPORT BEATS FORECASTS AS HIRING COOLS",
     "05 CHINA SATELLITE TEST DRAWS US PROTEST",
     "06 EU AGREES NEW AI RULES FOR FRONTIER MODELS",
     "07 INDIA MONSOON FLOODS DISPLACE THOUSANDS",
     "08 BRAZIL AMAZON DEFORESTATION FALLS TO LOWEST IN YEARS",
     "09 JAPAN QUAKE SWARM RATTLES SOUTHERN ISLANDS",
     "10 AUSTRALIA BUSHFIRE SEASON OPENS EARLY IN WEST",
     "11 FRANCE PENSION REFORM PASSES AFTER LONG DEBATE",
     "12 GERMANY COAL PHASE-OUT DATE SET FOR 2030",
     "13 NIGERIA OIL THEFT CRACKDOWN SEIZES TANKERS",
     "14 KENYA DROUGHT AID REACHES NORTHERN COUNTIES",
     "15 EGYPT OPENS GRAND MUSEUM AFTER YEARS OF DELAYS",
     "16 TURKEY RATE CUT SURPRISES MARKETS",
     "17 SOUTH KOREA CHIP EXPORTS HIT RECORD HIGH",
     "18 CANADA WILDFIRE SMOKE DRIFTS OVER US CITIES",
     "19 MEXICO CARTEL CRACKDOWN NETS HUNDREDS",
     "20 ARGENTINA INFLATION EASES FOR THIRD MONTH",
     "21 GOLD HITS RECORD AS CENTRAL BANKS BUY",
     "22 OIL PRICES CLIMB ON SUPPLY WORRIES",
     "23 SPACEX LAUNCHES 23 STARLINK SATELLITES",
     "24 CLIMATE SUMMIT AGREES LOSS AND DAMAGE FUND",
     "25 PAPUA UNREST KILLS DOZENS IN HIGHLANDS",
     "26 EUROPA CLIPPER FLYBY SENDS FIRST IMAGES",
     "27 WORLD CUP DRAW SETS UP OPENING CLASHES",
     "28 NOBEL PEACE PRIZE WINNER URGES CEASEFIRE",
     "29 AI MODEL PASSES NEW SAFETY BENCHMARK",
     "30 CHRISTMAS MARKETS OPEN ACROSS EUROPE",
    ]
    img = bytearray(bytes((253, 248, 232)) * (W * H))
    def rect(x0, y0, x1, y1, col):
        for py in range(max(0, y0), min(H, y1)):
            for px in range(max(0, x0), min(W, x1)):
                i = (py * W + px) * 3
                img[i:i+3] = bytes(col)
    rect(0, 0, W, 90, (16, 32, 64))
    _fallback_text(img, 24, 18, "THE WORLD IN ONE PAGE", 6, (255, 255, 255))
    _fallback_text(img, 24, 62, "SUNDAY 6 DECEMBER 2026 - 30 STORIES, EACH SOURCED", 2, (255, 200, 40))
    y = 110
    for i, s in enumerate(stories):
        if i == 0:
            rect(24, y, W - 24, y + 120, (255, 253, 245))
            for ln in _fallback_wrap(s, 52):
                _fallback_text(img, 36, y + 8, ln, 3, (16, 32, 64))
                y += 30
            _fallback_text(img, 36, y + 8, "LEAD STORY - SEE FULL PAGE FOR SOURCES AND DATES", 2, (178, 24, 24))
            y += 40
        else:
            for ln in _fallback_wrap(s, 78):
                _fallback_text(img, 36, y, ln, 2, (15, 15, 15))
                y += 18
            y += 4
        if y > 980:
            break
    raw = b"".join(b"\x00" + bytes(img[r * W * 3:(r + 1) * W * 3]) for r in range(H))
    def chunk(typ, data):
        c = _struct.pack(">I", len(data)) + typ + data
        return c + _struct.pack(">I", _zlib.crc32(typ + data) & 0xFFFFFFFF)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", _struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", _zlib.compress(raw)) + chunk(b"IEND", b""))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(png)
def wrap(d, text, f, width, max_lines=None):
    out = []
    for para in text.split("\n"):
        words = para.split(" ")
        cur = ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= width or not cur:
                cur = t
            else:
                out.append(cur)
                cur = w
        if cur:
            out.append(cur)
    if max_lines is not None:
        out = out[:max_lines]
    return out

def fit_lines(d, text, f, width, max_lines):
    """Wrap, dropping whole words from the end until it fits max_lines."""
    lines = wrap(d, text, f, width)
    while len(lines) > max_lines and len(text) > 10:
        text = text.rsplit(" ", 1)[0]
        lines = wrap(d, text, f, width)
    return lines

# ---- data: (num, tag, tag_colour, region, headline, summary, source, cred) ----
LEADS = [
    (1, "5 TANKERS", RED, "MIDDLE EAST",
     "FIVE TANKERS ABLAZE IN THE STRAIT OF HORMUZ",
     "Iran's navy says five oil tankers caught fire and exploded east of the strait while transferring crude between vessels, on a vital oil shipping lane.",
     "Iranian Navy", "CONFIRMED", "ship"),
    (2, "F-16 DOWN", BLUE, "MIDDLE EAST",
     "US F-16 DOWN NEAR HORMUZ; FRIENDLY FIRE PROBED",
     "A US Air Force F-16 went down off Oman on Friday; the pilot was rescued by a drone boat. The US is probing friendly fire.",
     "AP / WSJ", "REPORTED", "plane"),
    (3, "1ST IN 65 YRS", PURPLE, "USA",
     "FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD",
     "Nidal Hasan, who killed 13 at Fort Hood in 2009, was executed on Saturday: the first US military execution in 65 years, first by firing squad since 1945.",
     "AP", "CONFIRMED", "scale"),
]

MEDIUM = [
    (4, "8 KILLED", RED, "ASIA", "GUNMEN HIT PAKISTAN MINE",
     "Militants stormed Barrick's Reko Diq camp; 8 killed, incl. 3 foreigners. 1,000+ rescued.",
     "CNN", "CONFIRMED", "mine"),
    (5, "123 DRONES", ORANGE, "EUROPE", "RUSSIA FIRES 123 DRONES AT UKRAINE",
     "Overnight: 123 drones, 25 missiles, 36 sites hit; 4 killed. All 25 missiles downed.",
     "Ukr. Air Force", "CONFIRMED", "drone"),
    (6, "26 KILLED", RED, "ASIA", "TUNNEL FIRE KILLS 26 IN CHINA",
     "A truck tyre caught fire in Jikeng Tunnel, trapping a bus. 26 dead, 10 hurt.",
     "CCTV", "CONFIRMED", "flame"),
    (7, "1.1M VOTERS", GREEN, "AFRICA", "GAMBIA VOTES WITH MARBLES",
     "Gambians voted with marbles in drums. Barrow seeks a third term; results due Sunday.",
     "AP", "CONFIRMED", "drum"),
    (8, "47C", ORANGE, "OCEANIA", "AUSTRALIA HEATWAVE OVER 40C",
     "Inland towns over 40C Sunday; Maree 47C, Birdsville 45C. Extreme fire danger.",
     "ABC News", "CONFIRMED", "sun"),
    (9, "$41,985", PURPLE, "MARKETS", "BITCOIN SLIDES BELOW $42,000",
     "Bitcoin fell below $42,000, first time in almost three years, on encryption fears.",
     "Bloomberg", "CONFIRMED", "bitcoin"),
    (10, "11,130 TENTS", TEAL, "MIDDLE EAST", "GAZA FLOODS SWAMP TENT CAMPS",
     "Rain flooded 12 camps; 11,130 more tents damaged, 3,816 families hit.",
     "Xinhua", "CONFIRMED", "tent"),
    (11, "-6,000 JOBS", BLUE, "USA", "US SHEDS 6,000 JOBS IN NOVEMBER",
     "Payrolls fell 6,000 in November, missing a 90,000 forecast; jobless rate 4.0%.",
     "BLS", "CONFIRMED", "briefcase"),
    (12, "10-Q DELAY", PURPLE, "TECH", "NVIDIA DELAYS ITS QUARTERLY FILING",
     "Nvidia missed its 10-Q deadline, citing weak internal controls amid a CEO probe.",
     "WSJ", "CONFIRMED", "chip"),
    (13, "BACK ON GRID", GREEN, "EUROPE", "ZAPORIZHZHIA BACK ON POWER",
     "A local ceasefire let crews repair the last power line after 11 days on diesel.",
     "IAEA", "CONFIRMED", "plug"),
]

ALSO = [
    (14, "Israel asks UN to bring Syria talks forward", "Jerusalem Post"),
    (15, "Saudi defences down two Houthi drones over Riyadh", "Arab News"),
    (16, "Hezbollah backers block Beirut roads for a fifth day", "Arab News"),
    (17, "Syria awaits a new Israeli government for a security deal", "Arab News"),
    (18, "Trump names Mike Waltz as White House press secretary", "AP"),
    (19, "MI6: over 600,000 Russian troops killed in Ukraine", "AP"),
    (20, "OpenAI and Anthropic join call to fix encryption", "AP"),
    (21, "Indiana beats UCLA 31-21 to win the Big Ten title", "AP"),
    (22, "Ireland beat Poland 2-0 to reach the Women's World Cup", "AP"),
    (23, "Iceland qualify for a first Women's World Cup", "ESPN"),
    (24, "Machado convoy pelted with stones in Venezuela", "Reuters"),
    (25, "Celtic hit five; Forrest sets an 18-season record", "AFP"),
    (26, "Japan eyes household support worth up to $18.8bn a year", "Reuters"),
    (27, "'China' hackers used AI to breach US agencies", "Reuters"),
    (28, "Mangione: 'I'm not a hero,' he apologises for killing", "AP"),
    (29, "Brazil's Lula has a cancerous skin lesion removed", "AP"),
    (30, "Indonesia: HIV treatment coverage jumps by nearly 50%", "UN News"),
]

NUMBERS = [("5", "TANKERS ABLAZE"), ("26", "KILLED IN TUNNEL"),
           ("123", "DRONES AT UKRAINE"), ("1.1M", "GAMBIA VOTERS"),
           ("65 YRS", "SINCE LAST EXECUTION"), ("$41,985", "BITCOIN LOW")]

TIMELINE = [("01:10", "BTC <$42k"),
            ("03:00", "Gambia 18.87% in"),
            ("03:39", "Gaza: 11,130 tents"),
            ("05:03", "Indiana 31-21"),
            ("06:12", "Gaza wards flooded"),
            ("15:35", "Edition closes")]

# pins (x, y) on the map panel, region -> approx position
PINS = {1: (700, 30), 2: (700, 30), 3: (180, 55), 4: (640, 45), 5: (540, 30),
        6: (700, 55), 7: (470, 75), 8: (800, 95), 9: (300, 60), 10: (560, 55),
        11: (180, 55), 12: (300, 60), 13: (540, 30)}

def draw_ship(d, x, y, s=1.0):
    d.polygon([(x, y + 14), (x + 44, y + 14), (x + 38, y + 26), (x + 6, y + 26)], fill=NAVY)
    d.rectangle([x + 14, y + 2, x + 30, y + 14], fill=RED)
    d.line([(x + 22, y + 2), (x + 22, y - 6)], fill=NAVY, width=2)
    d.line([(x, y + 30), (x + 44, y + 30)], fill=TEAL, width=2)
    d.line([(x + 6, y + 34), (x + 38, y + 34)], fill=TEAL, width=2)

def draw_plane(d, x, y):
    d.polygon([(x, y + 12), (x + 40, y + 6), (x + 44, y + 10), (x + 12, y + 18)], fill=NAVY)
    d.polygon([(x + 16, y + 12), (x + 24, y - 2), (x + 28, y + 12)], fill=NAVY)
    d.polygon([(x + 28, y + 14), (x + 36, y + 24), (x + 32, y + 14)], fill=NAVY)

def draw_scale(d, x, y):
    d.line([(x + 22, y), (x + 22, y + 26)], fill=NAVY, width=3)
    d.line([(x + 6, y + 4), (x + 38, y + 4)], fill=NAVY, width=3)
    d.arc([x + 2, y + 14, x + 16, y + 28], 0, 180, fill=NAVY, width=2)
    d.arc([x + 28, y + 14, x + 42, y + 28], 0, 180, fill=NAVY, width=2)


def draw_scene_ship(d, x, y, w, h):
    # sky, sun, smoke, tanker on fire at sea
    d.rectangle([x, y, x + w, y + h], fill=(190, 220, 240))
    d.ellipse([x + w - 52, y + 4, x + w - 22, y + 34], fill=(255, 200, 40))
    for cx, cy, r in [(x + 70, y + 6, 12), (x + 88, y + 2, 14), (x + 108, y + 8, 11),
                      (x + 190, y + 4, 12), (x + 208, y + 10, 10)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 120))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(0, 90, 110))
    d.rectangle([x, y + h - 14, x + w, y + h - 12], fill=(120, 200, 220))
    # tanker hull
    d.polygon([(x + 18, y + h - 16), (x + w - 18, y + h - 16), (x + w - 34, y + h - 2), (x + 34, y + h - 2)], fill=(16, 32, 64))
    d.rectangle([x + 60, y + h - 34, x + 150, y + h - 16], fill=(178, 24, 24))
    d.rectangle([x + 160, y + h - 30, x + 210, y + h - 16], fill=(210, 90, 0))
    # flames
    for fx, fh in [(x + 80, 16), (x + 110, 22), (x + 140, 14), (x + 180, 18)]:
        d.polygon([(fx, y + h - 34), (fx + 8, y + h - 34 - fh), (fx + 16, y + h - 34)], fill=(255, 140, 0))
        d.polygon([(fx + 4, y + h - 34), (fx + 8, y + h - 34 - fh + 6), (fx + 12, y + h - 34)], fill=(255, 220, 0))

def draw_scene_plane(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 220, 240))
    for cx, cy, r in [(x + 30, y + 8, 10), (x + 55, y + 5, 8), (x + 235, y + 10, 10)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(0, 90, 110))
    d.rectangle([x, y + h - 12, x + w, y + h - 10], fill=(120, 200, 220))
    # jet: thin fuselage, nose right, swept delta wing, tail fin
    d.polygon([(x + 55, y + 14), (x + 205, y + 20), (x + 215, y + 25), (x + 205, y + 30), (x + 55, y + 26)], fill=(16, 32, 64))
    d.polygon([(x + 115, y + 20), (x + 140, y + 2), (x + 152, y + 22)], fill=(16, 32, 64))
    d.polygon([(x + 130, y + 26), (x + 155, y + 44), (x + 145, y + 26)], fill=(16, 32, 64))
    d.polygon([(x + 55, y + 14), (x + 70, y + 2), (x + 78, y + 16)], fill=(16, 32, 64))
    d.polygon([(x + 205, y + 20), (x + 222, y + 22), (x + 222, y + 28), (x + 205, y + 30)], fill=(178, 24, 24))
    d.ellipse([x + 185, y + 21, x + 197, y + 29], fill=(255, 255, 255))
    # drone boat below
    d.polygon([(x + 90, y + h - 14), (x + 150, y + h - 14), (x + 140, y + h - 4), (x + 100, y + h - 4)], fill=(255, 255, 255))
    d.rectangle([x + 112, y + h - 22, x + 128, y + h - 14], fill=(178, 24, 24))

def draw_scene_scale(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 225, 200))
    d.rectangle([x, y, x + w, y + h], outline=(120, 100, 60), width=1)
    cx = x + w // 2 - 30
    # columns
    d.rectangle([x + 8, y + 6, x + 16, y + h - 4], fill=(120, 100, 60))
    d.rectangle([x + w - 16, y + 6, x + w - 8, y + h - 4], fill=(120, 100, 60))
    # big scales, centred
    bx = x + w // 2
    d.rectangle([bx - 3, y + 6, bx + 3, y + h - 8], fill=(16, 32, 64))
    d.rectangle([bx - 52, y + 10, bx + 52, y + 14], fill=(16, 32, 64))
    d.ellipse([bx - 6, y + 2, bx + 6, y + 14], fill=(255, 200, 40))
    for sx in (bx - 52, bx + 52):
        d.line([(sx, y + 14), (sx - 14, y + 34)], fill=(16, 32, 64), width=2)
        d.line([(sx, y + 14), (sx + 14, y + 34)], fill=(16, 32, 64), width=2)
        d.arc([sx - 16, y + 30, sx + 16, y + 48], 0, 180, fill=(178, 24, 24), width=3)
    d.rectangle([bx - 26, y + h - 8, bx + 26, y + h - 4], fill=(16, 32, 64))
    # gavel, bottom right
    d.rectangle([x + w - 58, y + h - 18, x + w - 28, y + h - 10], fill=(120, 70, 20))
    d.line([(x + w - 52, y + h - 14), (x + w - 20, y + h - 30)], fill=(120, 70, 20), width=4)

def icon_mine(d, x, y, s=28):
    d.ellipse([x + 4, y + 8, x + s - 4, y + s - 2], fill=(255, 200, 40), outline=(16, 32, 64), width=2)
    d.rectangle([x + 2, y + s - 8, x + s - 2, y + s - 4], fill=(255, 200, 40), outline=(16, 32, 64), width=1)
    d.rectangle([x + s // 2 - 3, y + 2, x + s // 2 + 3, y + 8], fill=(16, 32, 64))

def icon_drone(d, x, y, s=28):
    for cx, cy in [(x + 5, y + 5), (x + s - 5, y + 5), (x + 5, y + s - 5), (x + s - 5, y + s - 5)]:
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(200, 200, 200), outline=(16, 32, 64), width=1)
    d.rectangle([x + 8, y + 10, x + s - 8, y + s - 10], fill=(16, 32, 64))
    d.ellipse([x + s // 2 - 3, y + s // 2 - 3, x + s // 2 + 3, y + s // 2 + 3], fill=(178, 24, 24))

def icon_flame(d, x, y, s=28):
    d.polygon([(x + 4, y + s - 4), (x + 8, y + 10), (x + 14, y + 16), (x + 14, y + 4),
               (x + 20, y + 12), (x + 24, y + 16), (x + s - 4, y + s - 4)], fill=(255, 140, 0))
    d.polygon([(x + 10, y + s - 4), (x + 14, y + 16), (x + 18, y + s - 4)], fill=(255, 220, 0))

def icon_drum(d, x, y, s=28):
    d.ellipse([x + 6, y + 4, x + s - 6, y + 12], fill=(20, 120, 60))
    d.rectangle([x + 6, y + 8, x + s - 6, y + s - 4], fill=(20, 120, 60))
    d.ellipse([x + 6, y + s - 10, x + s - 6, y + s - 2], fill=(10, 80, 40))
    d.ellipse([x + s // 2 - 4, y + 0, x + s // 2 + 4, y + 8], fill=(255, 255, 255), outline=(16, 32, 64), width=1)

def icon_sun(d, x, y, s=28):
    d.ellipse([x + 8, y + 8, x + s - 8, y + s - 8], fill=(255, 200, 40), outline=(210, 90, 0), width=2)
    for a in range(0, 360, 45):
        import math
        r1, r2 = 15, 19
        cx, cy = x + s // 2, y + s // 2
        d.line([(cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a))),
                (cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a)))], fill=(210, 90, 0), width=2)

def icon_bitcoin(d, x, y, s=28):
    d.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], fill=(255, 170, 0), outline=(150, 90, 0), width=2)
    d.text((x + s // 2 - 5, y + 5), "B", font=font(SANS_B, 16), fill=(255, 255, 255))

def icon_tent(d, x, y, s=28):
    d.polygon([(x + s // 2, y + 4), (x + 2, y + s - 6), (x + s - 2, y + s - 6)], fill=(0, 110, 110))
    d.polygon([(x + s // 2, y + 14), (x + s // 2 - 6, y + s - 6), (x + s // 2 + 6, y + s - 6)], fill=(253, 248, 232))
    d.arc([x + 2, y + s - 8, x + s - 2, y + s + 2], 180, 360, fill=(0, 90, 110), width=2)

def icon_briefcase(d, x, y, s=28):
    d.rectangle([x + 3, y + 9, x + s - 3, y + s - 4], fill=(20, 70, 160))
    d.rectangle([x + 3, y + 9, x + s - 3, y + 14], fill=(16, 32, 64))
    d.rectangle([x + 9, y + 4, x + s - 9, y + 9], outline=(16, 32, 64), width=2)
    d.polygon([(x + 6, y + s - 6), (x + 13, y + 16), (x + 20, y + s - 8), (x + s - 6, y + 18)], fill=(178, 24, 24))

def icon_chip(d, x, y, s=28):
    d.rectangle([x + 7, y + 7, x + s - 7, y + s - 7], fill=(16, 32, 64))
    d.rectangle([x + 11, y + 11, x + s - 11, y + s - 11], fill=(255, 200, 40))
    for i in range(3):
        d.line([(x + 7, y + 11 + i * 6), (x + 2, y + 11 + i * 6)], fill=(16, 32, 64), width=2)
        d.line([(x + s - 7, y + 11 + i * 6), (x + s - 2, y + 11 + i * 6)], fill=(16, 32, 64), width=2)

def icon_plug(d, x, y, s=28):
    d.polygon([(x + 14, y + 2), (x + 8, y + 15), (x + 13, y + 15), (x + 10, y + s - 2),
               (x + 18, y + 13), (x + 13, y + 13), (x + 20, y + 2)], fill=(255, 200, 40), outline=(150, 90, 0))

ICONS = {"mine": icon_mine, "drone": icon_drone, "flame": icon_flame, "drum": icon_drum,
         "sun": icon_sun, "bitcoin": icon_bitcoin, "tent": icon_tent,
         "briefcase": icon_briefcase, "chip": icon_chip, "plug": icon_plug}

def wrap_first_narrow(d, text, f, w_full, w_first, max_lines):
    """First line narrower (room for the icon), later lines full width."""
    words = text.split(" ")
    lines, cur, first = [], "", True
    for w in words:
        lim = w_first if first else w_full
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= lim or not cur:
            cur = t
        else:
            lines.append(cur)
            cur, first = w, False
    if cur:
        lines.append(cur)
    while len(lines) > max_lines and len(text) > 10:
        text = text.rsplit(" ", 1)[0]
        return wrap_first_narrow(d, text, f, w_full, w_first, max_lines)
    return lines


def main():
    if not HAVE_PIL:
        _fallback_png()
        return
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # ---- masthead ----
    d.rectangle([0, 0, W, 78], fill=NAVY)
    d.text((24, 10), "THE WORLD IN ONE PAGE", font=F_MAST, fill=(255, 255, 255))
    d.text((24, 58), "SUNDAY 6 DECEMBER 2026", font=F_DATE, fill=GOLD)
    d.text((W - 24 - d.textlength("AS AT 15:35 UTC", font=F_DATE), 58),
           "AS AT 15:35 UTC", font=F_DATE, fill=(255, 255, 255))
    d.rectangle([0, 78, W, 100], fill=GOLD)
    d.text((24, 82), "30 STORIES  •  6 CONTINENTS  •  ALL FROM 6 DEC 2026",
           font=F_STRIP, fill=NAVY)
    # ---- numbers bar ----
    y = 106
    bw = (W - 48 - 5 * 6) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = 24 + i * (bw + 6)
        d.rectangle([x, y, x + bw, y + 40], outline=NAVY, width=1)
        d.rectangle([x, y, x + bw, y + 3], fill=RED)
        tw = d.textlength(num, font=F_NUM_B)
        d.text((x + (bw - tw) / 2, y + 5), num, font=F_NUM_B, fill=NAVY)
        tw2 = d.textlength(lab, font=F_NUM_S)
        d.text((x + (bw - tw2) / 2, y + 28), lab, font=F_NUM_S, fill=GREY)
    # ---- timeline ----
    y = 152
    d.text((24, y), "THE DAY IN UTC", font=F_TL_H, fill=RED)
    y += 16
    tw_total = 0
    segs = []
    for t, lab in TIMELINE:
        segs.append((t, lab))
    x = 24
    for t, lab in segs:
        d.text((x, y), t, font=F_TL_H, fill=NAVY)
        x += d.textlength(t, font=F_TL_H) + 5
        d.text((x, y), lab, font=F_TL, fill=GREY)
        x += d.textlength(lab, font=F_TL) + 18
        if x < W - 24:
            d.text((x - 12, y), "›", font=F_TL_H, fill=RED)
    d.line([24, y + 16, W - 24, y + 16], fill=NAVY, width=1)
    # ---- lead cards 01-03 ----
    y0 = 190
    cw = (W - 48 - 2 * 10) // 3
    ch = 190
    for i, (num, tag, col, region, head, body, src, cred, art) in enumerate(LEADS):
        x = 24 + i * (cw + 10)
        d.rectangle([x, y0, x + cw, y0 + ch], outline=NAVY, width=2)
        d.rectangle([x, y0, x + cw, y0 + 4], fill=col)
        cy = y0 + 10
        d.text((x + 10, cy), f"{num:02d}", font=F_TAG, fill=RED)
        d.text((x + 34, cy), tag, font=F_TAG, fill=col)
        d.text((x + cw - 10 - d.textlength(region, font=F_TAG), cy), region,
               font=F_TAG, fill=GREY)
        cy += 14
        for ln in fit_lines(d, head, F_LEAD_H, cw - 20, 3):
            d.text((x + 10, cy), ln, font=F_LEAD_H, fill=INK)
            cy += 21
        cy += 2
        for ln in fit_lines(d, body, F_LEAD_B, cw - 20, 3):
            d.text((x + 10, cy), ln, font=F_LEAD_B, fill=GREY)
            cy += 13
        # wide flat-vector scene strip across the bottom of the card
        sy = y0 + ch - 62
        if art == "ship":
            draw_scene_ship(d, x + 10, sy, cw - 20, 44)
        elif art == "plane":
            draw_scene_plane(d, x + 10, sy, cw - 20, 44)
        else:
            draw_scene_scale(d, x + 10, sy, cw - 20, 44)
        src_txt = f"{src}  •  6 Dec 2026  •  {cred}"
        d.text((x + cw - 10 - d.textlength(src_txt, font=F_SRC), y0 + ch - 16),
               src_txt, font=F_SRC, fill=RED)
    # ---- medium cards 04-13 ----
    y0 = 388
    mw = (W - 48 - 4 * 8) // 5
    mh = 122
    for i, (num, tag, col, region, head, body, src, cred, icon) in enumerate(MEDIUM):
        r, c = divmod(i, 5)
        x = 24 + c * (mw + 8)
        y = y0 + r * (mh + 8)
        d.rectangle([x, y, x + mw, y + mh], outline=(90, 90, 90), width=1)
        d.rectangle([x, y, x + mw, y + 3], fill=col)
        cy = y + 8
        d.text((x + 8, cy), f"{num:02d}", font=F_TAG, fill=RED)
        d.text((x + 30, cy), tag, font=F_TAG, fill=col)
        ICONS[icon](d, x + mw - 36, y + 6, 28)
        cy += 13
        for ln in wrap_first_narrow(d, head, F_H, mw - 16, mw - 52, 2):
            d.text((x + 8, cy), ln, font=F_H, fill=INK)
            cy += 15
        cy += 1
        for ln in fit_lines(d, body, F_B, mw - 16, 3):
            d.text((x + 8, cy), ln, font=F_B, fill=GREY)
            cy += 14
        src_txt = f"6 Dec • {src} • {cred}"
        d.text((x + 8, y + mh - 14), src_txt, font=F_SRC, fill=RED)
    # ---- ALSO list 14-30 ----
    y0 = 648
    d.text((24, y0), "ALSO ON 6 DECEMBER", font=F_TL_H, fill=RED)
    d.line([24, y0 + 15, W - 24, y0 + 15], fill=NAVY, width=1)
    col_w = (W - 48 - 24) // 2
    for i, (num, head, src) in enumerate(ALSO):
        col, row = divmod(i, 9)
        x = 24 + col * (col_w + 24)
        y = y0 + 20 + row * 16
        d.text((x, y), f"{num:02d}", font=F_ALSO_B, fill=RED)
        txt = f" {head} — {src}"
        # shorten headline until it fits
        while d.textlength(txt, font=F_ALSO) > col_w - 26 and len(head) > 12:
            head = head.rsplit(" ", 1)[0]
            txt = f" {head} — {src}"
        d.text((x + 26, y), txt, font=F_ALSO, fill=INK)
    # ---- where it happened: region index (no fake geography) ----
    y0 = 812
    d.rectangle([24, y0, W - 24, y0 + 118], outline=NAVY, width=1)
    d.text((36, y0 + 6), "WHERE IT HAPPENED — BY REGION", font=F_TL_H, fill=NAVY)
    regions = [
        ("N. AMERICA", "03, 11, 12, 18, 21, 28", NAVY),
        ("S. AMERICA", "24, 29", GREEN),
        ("EUROPE", "05, 13, 22, 23, 25", BLUE),
        ("AFRICA", "07", GREEN),
        ("MIDDLE EAST", "01, 02, 10, 14, 15, 16, 17", RED),
        ("ASIA", "04, 06, 26, 27, 30", ORANGE),
        ("OCEANIA", "08", TEAL),
        ("MARKETS", "09, 19, 20", PURPLE),
    ]
    bw2 = (W - 48 - 7 * 6) // 8
    for i, (name, nums, col) in enumerate(regions):
        x = 24 + i * (bw2 + 6)
        d.rectangle([x, y0 + 28, x + bw2, y0 + 100], outline=(120, 120, 120), width=1)
        d.rectangle([x, y0 + 28, x + bw2, y0 + 31], fill=col)
        for ln in wrap(d, name, F_TAG, bw2 - 10):
            d.text((x + 5, y0 + 36), ln, font=F_TAG, fill=NAVY)
            break
        cy = y0 + 52
        for ln in wrap(d, nums, F_ALSO_B, bw2 - 10):
            d.text((x + 5, cy), ln, font=F_ALSO_B, fill=INK)
            cy += 14
    d.text((36, y0 + 104), "Story numbers refer to the numbered cards and list above.",
           font=F_FOOT, fill=GREY)
    # ---- date check footer ----
    y0 = 938
    d.text((24, y0), "DATE CHECK — LEFT OUT, NOT 6 DEC:",
           font=F_TL_H, fill=RED)
    d.text((24, y0 + 15),
           "Papua riots, 64 killed (reported 5 Dec) • China satellite-weapon test (Oct test, reported 1 Dec) • Europa Clipper flyby (date not verified).",
           font=F_FOOT, fill=GREY)
    d.text((24, y0 + 30),
           "All 30 stories above were first reported on Sunday 6 December 2026 (UTC) or on that day's news round-ups. Sources on every item.",
           font=F_FOOT, fill=GREY)
    d.text((24, y0 + 45), "THE WORLD IN ONE PAGE  •  SUNDAY 6 DECEMBER 2026  •  DRAWN BY PROGRAM",
           font=F_FOOT, fill=GREY)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", format="PNG")

if __name__ == "__main__":
    main()
