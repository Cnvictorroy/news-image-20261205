from functools import lru_cache
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw, ImageFont

NAVY, RED, INK = "#14304F", "#C0392B", "#1C1C1C"
PAPER, WHITE, RULE = "#F6F1E5", "#FFFDF6", "#CCC4B4"
WINDOWS_FONTS = Path("C:/Windows/Fonts")
STORIES = [
    ("UKRAINE - WAR", "148 INBOUND", "Russian missiles hit Kyiv and Kaniv dam",
     "123 drones and 25 cruise missiles fired overnight; every cruise missile was downed, but ballistic missiles hit Kyiv and Kaniv, closing the Dnipro dam road. 4 killed, in Kyiv and Kharkiv.",
     "Zelenskyy - Reuters", "CONFIRMED", "MI6, at Doha: Russia's casualties top 1.6 million, for 0.3% of Ukraine gained this year."),
    ("PAKISTAN - ATTACK", "8 EXECUTED", "Hostages executed at Barrick's Reko Diq mine",
     "BLF gunmen seized about 30 workers at the copper-gold camp; 8 hostages - 5 Pakistanis, 2 South Africans, 1 Australian - were executed before SSG commandos ended the siege. 1,251 people were evacuated.",
     "Al Jazeera - CNN", "CONFIRMED", "Barrick suspends operations at one of the world's largest undeveloped copper-gold deposits."),
    ("GAZA - HUMANITARIAN", "12 CAMPS", "Storms flood 12 Gaza camps; WHO warns of meningitis",
     "Overnight rain swamped 12 displacement camps, hitting 4,000+ people; 1.4 million Gazans live in tents. WHO counts 570 meningitis cases since mid-October.",
     "Arab News - Al Jazeera", "CONFIRMED", "A fourth winter in tents, with sewage in the floodwater."),
    ("MARKETS - CRYPTO", "$40,833 LOW", "Bitcoin crashes through $50,000",
     "Intraday low $40,833, the lowest since Jan 2024; $3.6bn liquidated, about 500,000 traders wiped out. Down 66% from October's $126,200 record.",
     "CoinGlass - Binance", "CONFIRMED", ""),
    ("CHINA - DISASTER", "26 DEAD", "Truck fire in Fujian tunnel kills 26",
     "A burning tire filled the Jikeng Tunnel with smoke before dawn, trapping a bus and cars near Ningde. The driver was detained.",
     "CCTV - Xinhua", "OFFICIAL", ""),
    ("GAMBIA - ELECTION", "VOTE DAY", "Gambians vote; Barrow wins a third term",
     "1.15 million registered voters drop marbles into drums, 08:00-17:00 GMT. Barrow declared winner with about 53%; Darboe about 28%.",
     "IEC - AP", "OFFICIAL", ""),
    ("MARKETS - AI", "10-Q DELAYED", "Nvidia admits control failures",
     "Nvidia delays its 10-Q filing amid the AI selloff: Nasdaq -2.4%, S&P 500 -1.5% on the day. Trump defends Huang ahead of the Dec 10 hearing.",
     "AFP - CNBC", "REPORTED", ""),
    ("US - JUSTICE", "1ST SINCE 1961", "Fort Hood gunman executed by firing squad",
     "Nidal Hasan, who killed 13 in 2009, was executed at Fort Hood - the first US military execution in 65 years.",
     "AP - US Army", "CONFIRMED", ""),
    ("SAUDI - DEFENCE", "INTERCEPTED", "Houthi missile and drone downed over Riyadh",
     "Coalition air defences destroyed a ballistic missile and a drone aimed at the capital early Saturday; a Farasan port pier was also hit.",
     "Reuters - SPA", "CONFIRMED", ""),
    ("CHINA - SPACE", "2027 RETURN", "China taps an asteroid",
     "Tianwen-2 samples asteroid Kamo'oalewa - the smallest body ever sampled. The capsule returns in 2027.",
     "Xinhua - CNSA", "OFFICIAL", ""),
    ("US - ECONOMY", "-6,000 JOBS", "Payrolls shrink; jobless rate 4.0%",
     "US employers cut 6,000 jobs in November as unemployment held at 4.0%, the BLS reported.",
     "BLS", "OFFICIAL", ""),
    ("HEALTH - AFRICA", "$40 A YEAR", "HIV prevention shot reaches Zambia",
     "Lenacapavir, a twice-yearly injection that is near-100% effective, starts rolling out at about $40 per person a year.",
     "WHO - Reuters", "REPORTED", ""),
    ("CHINA - WEATHER", "-14C DROP", "Cold wave sweeps northern China",
     "Blizzards and drops of 6-14C are forecast for Dec 5-8 as a cold wave crosses the north.",
     "CMA", "OFFICIAL", ""),
]
BRIEFS = [
    ("US spot bitcoin ETFs saw $535.7m of outflows on Dec 4, led by IBIT's $528.4m", "Farside"),
    ("US forces struck an Iranian mine-laying drone in the Strait of Hormuz", "Geo News"),
    ("CR450 finalized: the world's fastest train - 400 km/h in service, 453 km/h tested", "China Railway"),
    ("Chess: rest day in Geneva; Sindarov leads Gukesh 5.5-3.5 with five games left", "FIDE"),
    ("Papua riot toll put at 62, as bodies are sent home to Jayapura and Paniai", "ANTARA"),
    ("Gold $3,783 an ounce (+0.3%) as investors sought safety; Brent crude $91.63", "Markets"),
    ("Doha Forum: Qatar's PM says Iran mediation faces challenges; Guterres condemns 'collective punishment' in Gaza", "AP"),
    ("Philippines Senate sets Dec 17 vote on the Sara Duterte impeachment verdict", "PNA"),
    ("Vietnam disbursed FDI hits $28bn, up 13.6%, in January-November", "VietnamPlus"),
    ("Argentina: record summer power demand raises blackout fears", "Energy Secretariat"),
    ("Bolton sentenced to 6 months in prison over his classified diary, a former Trump adviser jailed.", "AP"),
    ("MH370 search resumes in the Indian Ocean on Dec 6, families told; Ocean Infinity hunts for the jet lost 12 years ago.", "Malay Mail - Reuters"),
    ("China raises the domestic flight fuel surcharge a third straight month: over-800km levy up to 150 yuan from Dec 5.", "CCTV"),
    ("Trump names Mike Waltz White House press secretary from Jan 1, months after the Signal chat scandal.", "Horizon"),
    ("AI-powered intrusions hit US agencies; officials link the campaign to China and an AI tool.", "FT"),
    ("Gunmen kill at least 50 in villages in Nigeria's Plateau State, the latest in a wave of rural attacks.", "Wisdom General"),
    ("Seoul court cuts ousted president Yoon's sentence to 23 years on appeal.", "Wisdom General"),
    ("Ebola cases pass 12,500 with 6,166 deaths, Africa CDC says, as the outbreak spreads.", "Africa CDC"),
    ("Leaflets calling for elections rain down over Havana from a small plane; Cuba's government has not commented.", "Horizon"),
    ("South Sudan closes voter registration with 2,862,400 on the roll, the NEC says, ahead of long-delayed elections.", "Wisdom General"),
    ("At least 23 migrants, four of them children, die off Tunisia's coast in the latest crossing disaster.", "Horizon"),
    ("Greece's tax portal is knocked offline by a cyber-attack, officials say, as filings stall.", "Wisdom General"),
]
STATS = [
    ("$40,833", "4", "bitcoin's intraday low"),
    ("26", "5", "killed in Fujian tunnel fire"),
    ("8", "2", "hostages executed at Reko Diq"),
    ("1,251", "2", "evacuated from the mine"),
    ("4,000+", "3", "Gazans hit as 12 camps flood"),
    ("53%", "6", "Barrow's winning share, The Gambia"),
]


@lru_cache(maxsize=None)
def face(style, size):
    file = {"body": "arial.ttf", "bold": "arialbd.ttf", "headline": "georgiab.ttf",
            "italic": "georgiai.ttf"}[style]
    return ImageFont.truetype(str(WINDOWS_FONTS / file), size)


def write(draw, at, text, font, fill=INK, align="l"):
    draw.text(at, text, fill=fill, font=font, anchor=align + "t")


def wrap_right(text, font, width, last_inset=0):
    # Build the final line with its reserved source space, then wrap toward the top.
    rows = []
    line = ""
    available = width - last_inset
    for word in reversed(text.split()):
        candidate = word + " " + line if line else word
        if line and font.getlength(candidate) > available:
            rows.append(line)
            available = width
            line = word
        else:
            line = candidate
        if font.getlength(line) > available:
            raise ValueError(f"Word exceeds its column: {word}")
    rows.append(line)
    rows.reverse()
    for index in range(len(rows) - 1):
        current, following = rows[index], rows[index + 1].split()
        while len(following) > 1:
            candidate = current + " " + following[0]
            if font.getlength(candidate) > width:
                break
            current = candidate
            following.pop(0)
        rows[index] = current
        rows[index + 1] = " ".join(following)
    return rows


def tag(draw, right, top, label, fill, ink=WHITE):
    font = face("bold", 9)
    left = right - int(font.getlength(label) + 10)
    draw.rounded_rectangle((left, top, right, top + 11), radius=2, fill=fill)
    write(draw, ((left + right) / 2, top + 2), label, font, ink, "m")
    return left


def wrap_left(text, font, width):
    rows = [""]
    for word in text.split():
        trial = f"{rows[-1]} {word}" if rows[-1] else word
        if font.getlength(trial) <= width:
            rows[-1] = trial
        else:
            if font.getlength(word) > width:
                raise ValueError(f"Word exceeds its column: {word}")
            rows.append(word)
    return rows


def paper():
    canvas = Image.new("RGB", (1024, 724), PAPER)
    draw = ImageDraw.Draw(canvas)
    for y in range(29, 724, 4):
        draw.line((0, y, 1023, y), fill="#F1ECDF")
    random = Random(12052026)
    for _ in range(7400):
        x = random.randrange(1024)
        y = random.randrange(26, 724)
        draw.point((x, y), fill="#ECE4D5")
    for inset, color in enumerate(("#D9CFBB", "#E0D6C3", "#E8DECC", "#EFE6D7")):
        draw.rectangle((inset, 26, 1023 - inset, 723 - inset), outline=color)
    return canvas


def tent(draw, x, y, color):
    draw.polygon(((x, y), (x + 11, y - 13), (x + 23, y)), fill=color, outline=NAVY)
    draw.polygon(((x + 8, y), (x + 11, y - 7), (x + 15, y)), fill="#685B4F")


def skyline(draw):
    for index in range(21):
        x = index * 9
        y = 22 + index * 13 % 14
        draw.rectangle((x, y, x + 8, 39), fill=NAVY)
        if index % 3:
            draw.rectangle((x + 2, y + 4, x + 3, y + 5), fill="#D9A665")


def spark(draw, x, y):
    draw.polygon(((x-12,y),(x-4,y-2),(x-3,y-9),(x+1,y-4),(x+8,y-6),
                  (x+5,y),(x+11,y+4),(x+3,y+4),(x,y+8),(x-3,y+3)),
                 fill="#FFBA55")
    draw.ellipse((x-3, y-3, x+3, y+3), fill=WHITE)


def illustration(number, size):
    backgrounds = ("#294563", "#D8B98B", "#5E8590", "#EEDDD1", "#9E9384",
                   "#DCDAB3", "#ABC9B6", "#BCCCD8", "#345675", "#233750",
                   "#D0DFD8", "#B3D3C8", "#BAD8E7")
    tile = Image.new("RGB", (180, 40), backgrounds[number - 1])
    d = ImageDraw.Draw(tile)
    if number in (1, 9):
        skyline(d)
        position = (80, 21) if number == 1 else (93, 16)
        d.line(((24, 2), position), fill="#EAA77A", width=2)
        d.line(((142, 1), position), fill=WHITE, width=2)
        if number == 9:
            d.line((60, 16, 74, 16), fill="#AED0DA", width=2)
            d.line((66, 12, 69, 20), fill="#AED0DA", width=2)
        spark(d, *position)
    elif number == 2:
        d.polygon(((0,33),(29,11),(55,26),(84,8),(112,30),(145,13),(180,30),(180,40),(0,40)),
                  fill="#A7815C")
        for x in (15, 43, 112, 140):
            tent(d, x, 37, "#EED5A4")
        d.line(((67,37),(83,4),(100,37),(70,31),(97,30),(75,23),(93,22),(79,14),(89,14)),
               width=2, fill=NAVY)
        d.line((84, 5, 111, 5, 111, 28), fill=NAVY, width=2)
    elif number == 3:
        d.rectangle((0, 30, 179, 39), fill="#6CA8B3")
        for x in range(13, 155, 26):
            tent(d, x, 35, "#F2D6A4")
        for x in range(0, 180, 9):
            y = (x * 13) % 14
            d.line((x, y, x-4, y+8), fill="#C5DCE1")
            d.line((x, 38, x+5, 38), fill="#BCE0DE")
    elif number in (4, 11):
        for y in (8, 17, 26, 35):
            d.line((15, y, 164, y), fill=WHITE)
        for x in range(19, 170, 24):
            d.line((x, 5, x, 36), fill=WHITE)
        trend = [(19,7),(43,10),(68,9),(92,26),(115,29),(141,31),(163,35)]
        if number == 11:
            trend = [(19,24),(43,15),(68,20),(92,11),(115,22),(141,25),(163,32)]
        d.line(trend, fill=RED, width=2)
        for x, y in trend:
            d.ellipse((x-2, y-2, x+2, y+2), fill=RED)
    elif number == 5:
        d.rounded_rectangle((26, 3, 157, 62), radius=27, fill="#D1C1AC", outline=NAVY)
        d.rounded_rectangle((36, 9, 147, 62), radius=21, fill="#474B50")
        for x, y, r in ((105,24,9),(117,16,10),(130,14,7)):
            d.ellipse((x-r,y-r,x+r,y+r), fill="#928981")
        d.rectangle((57, 22, 94, 33), fill="#F1C681")
        d.polygon(((94,25),(105,25),(111,33),(94,33)), fill=RED)
        for x in (63,100):
            d.ellipse((x,30,x+7,37), fill=NAVY)
        spark(d, 92, 34)
    elif number == 6:
        for x, color in ((42,"#4E8092"),(70,"#AE544A"),(98,"#52826D")):
            d.rectangle((x, 17, x+19, 34), fill=color)
            d.ellipse((x, 13, x+19, 21), fill=color, outline=NAVY)
            d.line((x+6, 17, x+13, 17), fill=NAVY, width=2)
        d.ellipse((77, 6, 82, 11), fill=WHITE, outline=NAVY)
        d.rectangle((124, 23, 143, 34), fill="#BC8F5F", outline=NAVY)
        d.line((129, 25, 138, 25), fill=NAVY)
    elif number == 7:
        for x in range(37, 73, 7):
            d.line((x, 6, x, 34), fill=NAVY, width=2)
        for y in range(10, 32, 6):
            d.line((29, y, 73, y), fill=NAVY, width=2)
        d.rectangle((34, 8, 70, 31), fill=NAVY)
        d.rectangle((40, 13, 64, 26), fill="#639975", outline=WHITE)
        for index, h in enumerate((25, 20, 16, 10, 6)):
            x = 92 + 13 * index
            d.rectangle((x, 37-h, x+7, 37), fill=RED)
    elif number == 8:
        d.line((44, 5, 44, 39), width=2, fill=NAVY)
        for stripe in range(7):
            y = 6 + stripe * 3
            d.rectangle((45, y, 94, y+2), fill=RED if stripe % 2 == 0 else WHITE)
        d.rectangle((45, 6, 64, 16), fill=NAVY)
        for x in (49, 54, 59):
            for y in (9, 13):
                d.point((x, y), fill=WHITE)
        for x in range(20, 171, 10):
            d.line((x, 30, x, 39), fill=NAVY, width=2)
        d.line((14, 34, 170, 34), fill=NAVY)
    elif number == 10:
        for x in range(9, 175, 8):
            d.point((x, x*x % 38), fill=WHITE)
        d.polygon(((106,28),(121,19),(142,20),(153,27),(158,36),(132,39),(113,35)),
                  fill="#A68B76")
        d.ellipse((128, 26, 141, 32), fill="#7C6E64")
        d.rectangle((43, 16, 82, 26), fill="#6592B5", outline=WHITE)
        d.rectangle((57, 11, 67, 30), fill="#DEAE62")
        d.line((67, 23, 94, 29, 109, 28), fill=WHITE, width=2)
    elif number == 12:
        d.polygon(((89,7),(116,10),(114,27),(102,36),(90,27)), fill="#397963", outline=WHITE)
        d.line(((96,21),(101,26),(109,17)), fill=WHITE, width=2)
        d.rectangle((39, 15, 74, 24), fill=WHITE, outline=NAVY)
        d.line((31, 19, 39, 19), fill=NAVY, width=2)
        d.line((32, 14, 32, 25), fill=NAVY)
        d.line((74, 19, 86, 19), fill=NAVY)
        for x in range(45, 70, 5):
            d.line((x, 16, x, 18), fill=NAVY)
    else:
        for x, y, r in ((48,18,8),(60,13,11),(73,16,9),(84,20,7)):
            d.ellipse((x-r,y-r,x+r,y+r), fill=WHITE)
        for x in (45, 59, 73, 87):
            d.line((x-3, 30, x+3, 30), fill=NAVY)
            d.line((x, 27, x, 33), fill=NAVY)
        d.rounded_rectangle((109, 4, 119, 30), radius=4, fill=WHITE, outline=NAVY)
        d.ellipse((107, 25, 121, 38), fill=RED)
        d.line((114, 16, 114, 31), fill=RED, width=3)
    return tile.resize(size, Image.Resampling.LANCZOS)


def story_card(page, d, x, y, width, height, number):
    category, metric, title, body, source, status, why = STORIES[number - 1]
    right, bottom = x + width - 1, y + height - 1
    strip_height = 37 if why else 24
    footer = bottom - 12
    d.rectangle((x, y, right, bottom), fill=WHITE, outline=RULE)
    page.paste(illustration(number, (width - 2, strip_height)), (x + 1, y + 1))
    d.ellipse((x + 5, y + 4, x + 22, y + 21), fill=RED, outline=WHITE)
    write(d, (x + 13.5, y + 7), str(number), face("bold", 10), WHITE, "m")
    tag(d, right - 4, y + 4, metric, RED)
    left = x + 6
    column = width - 12
    category_top = y + strip_height + 4
    write(d, (left, category_top), category, face("bold", 9), RED)
    body_font = face("body", 11)
    body_rows = wrap_left(body, body_font, column)
    why_prefix = "WHY IT MATTERS: "
    why_rows = wrap_left(why_prefix + why, body_font, column) if why else []
    pitch = 10 if number == 4 else 11
    line_top = category_top + 10
    for size in range(18 if why else 15, 11, -1):
        title_font = face("headline", size)
        title_rows = wrap_left(title, title_font, column)
        if line_top + size * len(title_rows) + pitch * (len(body_rows) + len(why_rows)) <= footer:
            break
    else:
        raise ValueError(f"Story {number} cannot fit")
    for line in title_rows:
        write(d, (left, line_top), line, title_font, NAVY)
        line_top += size
    for line in body_rows:
        write(d, (left, line_top), line, body_font)
        line_top += pitch
    for index, line in enumerate(why_rows):
        if index == 0:
            assert line.startswith(why_prefix)
            write(d, (left, line_top), why_prefix, body_font, RED)
            write(d, (left + body_font.getlength(why_prefix), line_top), line[len(why_prefix):], body_font)
        else:
            write(d, (left, line_top), line, body_font)
        line_top += pitch
    badge_fill = {"CONFIRMED": "#285F49", "OFFICIAL": NAVY, "REPORTED": "#E9BD72"}
    badge_left = tag(d, right - 4, footer, status, badge_fill[status],
                     INK if status == "REPORTED" else WHITE)
    source_font = face("body", 9)
    source_label = "5 Dec - " + source
    assert left + source_font.getlength(source_label) + 3 <= badge_left, number
    write(d, (left, footer + 2), source_label, source_font, NAVY)


CONTINENTS = [
    [(4,22),(16,14),(34,15),(47,9),(70,11),(81,15),(92,12),(108,20),(100,27),
     (87,29),(82,38),(72,38),(67,47),(62,45),(56,39),(47,35),(38,28),(26,27),(16,26)],
    [(64,48),(75,44),(87,47),(97,52),(101,60),(93,64),(88,74),(81,82),(75,75),(72,64),(66,58)],
    [(97,12),(110,4),(128,5),(132,11),(121,18),(105,18)],
    [(135,32),(144,26),(149,17),(161,13),(171,16),(181,11),(201,12),(225,8),
     (244,11),(267,9),(287,14),(300,19),(289,24),(281,32),(272,31),(260,39),
     (252,44),(250,51),(241,47),(235,41),(221,42),(214,50),(207,43),(197,40),
     (189,44),(178,36),(168,33),(159,31),(148,35)],
    [(135,42),(144,36),(156,34),(171,38),(183,46),(176,55),(171,65),(166,73),
     (157,69),(153,61),(149,54),(140,52)],
    [(238,52),(251,54),(260,57),(272,60),(269,63),(252,59),(243,59)],
    [(244,71),(251,65),(269,61),(285,65),(292,74),(280,80),(265,76),(254,78)],
    [(179,63),(182,60),(183,65),(179,70)],
    [(299,73),(304,67),(306,71),(302,78),(296,82)],
]
LOCATIONS = [
    (176,26,175,14), (209,40,210,53), (176,37,168,35), (83,32,94,25),
    (253,41,270,45), (139,48,125,53), (42,35,31,34), (56,38,54,52),
    (185,44,193,51), (247,34,236,24), (80,34,89,43), (166,62,174,77),
    (251,27,259,19),
]


def world_map(d, x, y):
    d.rectangle((x, y, x + 323, y + 131), fill=WHITE, outline=RULE)
    write(d, (x + 6, y + 5), "THE DAY ON THE MAP", face("bold", 12), NAVY)
    ox, oy = x + 7, y + 19
    d.rectangle((ox, oy, ox + 309, oy + 89), fill="#D5E6EB")
    for offset in (18, 36, 54, 72):
        d.line((ox, oy + offset, ox + 309, oy + offset), fill="#C3DBE3")
    for outline in CONTINENTS:
        d.polygon([(ox + a, oy + b) for a, b in outline], fill="#E6D7B5", outline="#BFB195")
    for a, b, px, py in LOCATIONS:
        d.line((ox + a, oy + b, ox + px, oy + py), fill=RED)
    for number, (_, _, px, py) in enumerate(LOCATIONS, 1):
        cx, cy = ox + px, oy + py
        d.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=RED, outline=WHITE)
        write(d, (cx, cy - 3), str(number), face("bold", 8), WHITE, "m")
    write(d, (x + 7, y + 118), "Pins match stories 1-13 - 6 continents", face("body", 10), NAVY)


def news_briefs(page, d, x, y):
    width = 668
    gold = "#E8CB93"
    d.rectangle((x, y, x + width - 1, y + 131), fill=NAVY)
    write(d, (x + 8, y + 4), "ALSO ON SATURDAY 5 DECEMBER", face("bold", 13), WHITE)
    write(d, (x + width - 8, y + 6), "22 MORE STORIES - ALL SOURCED", face("bold", 10), gold, "r")
    d.line((x + width // 2, y + 18, x + width // 2, y + 126), fill="#4F647C")
    # Rasterize at double size so the compact type measures 7 px on the page.
    pitch = 14
    body_font = source_font = face("body", pitch)
    number_font = face("bold", pitch)
    for column in range(2):
        left = x + 8 + column * 334
        start = column * 11
        items = BRIEFS[start:start + 11]
        for percent in range(100, 74, -1):
            scale = percent / 100
            available = 606 / scale
            wrapped = [
                wrap_right(story, body_font, available, (source_font.getlength(source) + 8) / scale)
                for story, source in items
            ]
            if sum(map(len, wrapped)) * pitch <= 226:
                break
        else:
            raise ValueError(f"Briefs column {column + 1} exceeds available height")

        layer = Image.new("RGB", (636, 226), NAVY)
        detail = ImageDraw.Draw(layer)
        line_y = 0
        for offset, (rows, (_, source)) in enumerate(zip(wrapped, items)):
            write(detail, (0, line_y), str(start + offset + 14), number_font, gold)
            for line in rows:
                line_width = body_font.getbbox(line, anchor="lt")[2] + 2
                strip = Image.new("RGB", (line_width, pitch), NAVY)
                write(ImageDraw.Draw(strip), (0, 0), line, body_font, WHITE)
                strip = strip.resize((round(line_width * scale), pitch), Image.Resampling.LANCZOS)
                layer.paste(strip, (28, line_y))
                line_y += pitch
            write(detail, (634, line_y - pitch), source, source_font, gold, "r")
        page.paste(layer.resize((318, 113), Image.Resampling.LANCZOS), (left, y + 18))


def masthead(d):
    d.rectangle((0, 0, 1023, 25), fill=NAVY)
    write(d, (14, 7), "THE WORLD IN ONE DAY", face("bold", 15), WHITE)
    write(d, (1010, 8), "35 DATED STORIES - 6 CONTINENTS - 13 DRAWN SCENES - EVERY ITEM SOURCED",
          face("bold", 11), WHITE, "r")
    write(d, (13, 33), "Saturday 5 December 2026", face("headline", 45), NAVY)
    d.rectangle((700, 33, 1009, 74), fill=WHITE, outline=RED, width=2)
    write(d, (855, 41), "Every story on this page happened or was", face("bold", 13), RED, "m")
    write(d, (855, 56), "first reported on Sat 5 Dec 2026", face("bold", 13), RED, "m")
    write(d, (14, 81), "Bitcoin crashes to $40,833 - Mine hostages executed in Pakistan - Gaza camps flood - Fujian tunnel fire kills 26 - The Gambia votes",
          face("italic", 14), "#49453E")
    d.line((13, 100, 1010, 100), fill=NAVY)
    for index, (value, reference, caption) in enumerate(STATS):
        left = 13 + index * 166
        if index:
            d.line((left, 105, left, 137), fill=RULE)
        number_font = face("headline", 25)
        write(d, (left + 6, 104), value, number_font, NAVY)
        write(d, (left + 9 + number_font.getlength(value), 105), reference, face("bold", 10), RED)
        write(d, (left + 6, 129), caption, face("body", 10))


def main():
    page = paper()
    d = ImageDraw.Draw(page)
    masthead(d)
    for start, count, y, height in ((1, 3, 144, 146), (4, 5, 294, 127), (9, 5, 425, 119)):
        for col in range(count):
            left = 13 + col * 1002 // count
            right = 8 + (col + 1) * 1002 // count
            story_card(page, d, left, y, right - left, height, start + col)
    world_map(d, 13, 548)
    news_briefs(page, d, 342, 548)
    d.rectangle((13, 684, 1009, 703), fill="#E67E22")
    write(d, (511, 689), "DATE CHECK - NOT 5 DEC - broke 4 Dec: US F-16 lost off Hormuz (pilot rescued) - blast at Russia's Sarov nuclear site kills 5 - Huang hearing transcript - followed here, not counted as 5 Dec stories.",
          face("bold", 10), WHITE, "m")
    write(d, (13, 710), "All 35 stories occurred or were first reported on Saturday 5 December 2026 (any time zone).",
          face("body", 10), NAVY)
    write(d, (1010, 710), "CONFIRMED = 2+ outlets - OFFICIAL = agency or official data - REPORTED = one outlet",
          face("bold", 9), NAVY, "r")
    page.save(Path(__file__).with_name("entry.png"), optimize=True)


if __name__ == "__main__":
    main()
