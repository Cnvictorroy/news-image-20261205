from pathlib import Path
from random import Random

from PIL import Image, ImageDraw, ImageFont

NAVY, RED, INK = "#14304F", "#C0392B", "#1C1C1C"
PAPER, WHITE, EDGE = "#F6F1E5", "#FFFDF6", "#CFC7B7"
SCENES = [
    ("UKRAINE - WAR", "148 INBOUND", "Russian missiles hit Kyiv and Kaniv dam",
     "123 drones and 25 cruise missiles fired overnight; every cruise missile was downed, but ballistic missiles hit Kyiv and Kaniv, closing the Dnipro dam road. 4 killed, in Kyiv and Kharkiv.",
     "Zelenskyy - Reuters", "CONFIRMED",
     "MI6, at Doha: Russia's casualties top 1.6 million, for 0.3% of Ukraine gained this year."),
    ("PAKISTAN - ATTACK", "8 EXECUTED", "Hostages executed at Barrick's Reko Diq mine",
     "BLF gunmen seized about 30 workers at the copper-gold camp; 8 hostages - 5 Pakistanis, 2 South Africans, 1 Australian - were executed before SSG commandos ended the siege. 1,251 people were evacuated.",
     "Al Jazeera - CNN", "CONFIRMED",
     "Barrick suspends operations at one of the world's largest undeveloped copper-gold deposits."),
    ("GAZA - HUMANITARIAN", "12 CAMPS", "Storms flood 12 Gaza camps; WHO warns of meningitis",
     "Overnight rain swamped 12 displacement camps, hitting 4,000+ people; 1.4 million Gazans live in tents. WHO counts 570 meningitis cases since mid-October.",
     "Arab News - Al Jazeera", "CONFIRMED",
     "A fourth winter in tents, with sewage in the floodwater."),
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
]
FONT_DIR = Path("C:/Windows/Fonts")
FONTS = {
    "body": "arial.ttf", "label": "arialbd.ttf",
    "title": "georgiab.ttf", "serif": "georgia.ttf", "italic": "georgiai.ttf",
}
font_cache = {}


def font(kind, size):
    key = kind, size
    if key not in font_cache:
        font_cache[key] = ImageFont.truetype(str(FONT_DIR / FONTS[kind]), size)
    return font_cache[key]


def put(draw, x, y, text, kind, size, color=INK, align="l"):
    face = font(kind, size)
    draw.text((x, y), text, font=face, fill=color, anchor=align + "t")


def lines(text, kind, size, width):
    face = font(kind, size)
    output, line = [], ""
    for word in text.split():
        candidate = f"{line} {word}" if line else word
        if line and face.getlength(candidate) > width:
            output.append(line)
            line = word
        else:
            line = candidate
    output.append(line)
    assert all(face.getlength(row) <= width for row in output), text
    return output


def badge(draw, right, y, text, fill, color=WHITE):
    width = round(font("label", 9).getlength(text)) + 10
    draw.rounded_rectangle((right-width, y, right, y+12), radius=3, fill=fill)
    put(draw, right-width/2, y+2, text, "label", 9, color, "m")
    return width


def scene(number, width, height):
    # All illustrations share a coordinate system and are clipped to the scene strip.
    backgrounds = (
        "#233E61", "#DFC193", "#577B86", "#E7D8CC", "#988D83",
        "#DCD6B1", "#B8CFBF", "#C0CED6", "#304E6F", "#263557",
        "#CEDCD7", "#B8D7CC", "#BAD6E2",
    )
    picture = Image.new("RGB", (200, 48), backgrounds[number-1])
    d = ImageDraw.Draw(picture)

    def city():
        for x, roof, span in [(0,34,27),(25,25,15),(41,32,18),(60,20,13),
                              (75,30,20),(98,25,13),(112,34,14),(129,23,24),
                              (155,30,16),(172,25,15),(186,34,14)]:
            d.rectangle((x, roof, x+span, 47), fill=NAVY)
            for window in range(x+4, x+span-1, 6):
                d.line((window, roof+5, window, roof+7), fill="#DBAD69")

    def burst(x, y):
        d.polygon([(x-12,y),(x-4,y-3),(x-3,y-10),(x+2,y-5),(x+10,y-8),
                   (x+6,y),(x+11,y+5),(x+3,y+4),(x,y+10),(x-3,y+4)],
                  fill="#F6B34D")
        d.ellipse((x-3,y-3,x+3,y+3), fill=WHITE)

    def tents():
        for x in range(21, 179, 26):
            d.polygon([(x,39),(x+10,24),(x+21,39)], fill="#F0D3A0", outline=NAVY)
            d.polygon([(x+8,39),(x+11,31),(x+15,39)], fill="#736851")

    if number in (1, 9):
        city()
        target = (78, 24) if number == 1 else (104, 17)
        d.line((26, 2, *target), fill="#E89A73", width=2)
        d.line((143, 2, *target), fill=WHITE, width=2)
        if number == 9:
            d.polygon([(62,12),(72,12),(80,7),(85,8),(80,15),(85,19),(80,20)], fill="#A9CBD8")
        burst(*target)
    elif number == 2:
        d.polygon([(0,36),(37,6),(65,31),(107,11),(145,31),(176,14),(200,31),(200,48),(0,48)], fill="#A4825F")
        tents()
        d.line([(74,45),(91,6),(106,45),(80,33),(103,33),(85,23),(100,23)], fill=NAVY, width=3)
        d.line((87,9,119,9,119,32), fill=NAVY, width=2)
    elif number == 3:
        d.rectangle((0,33,200,47), fill="#6FA8B0")
        tents()
        for x in range(8, 200, 11):
            y = (x*7) % 17
            d.line((x,y,x-4,y+11), fill="#C8DEE2")
            d.line((x,43,x+9,43), fill="#B6DBD9")
    elif number in (4, 11):
        for y in (9, 20, 31, 42):
            d.line((18,y,183,y), fill="#FFF8E5")
        for x in range(22, 180, 26):
            d.line((x,7,x,43), fill="#FFF8E5")
        samples = [(22,9),(52,14),(75,12),(97,29),(123,25),(148,36),(178,41)]
        if number == 11:
            samples = [(22,25),(52,16),(75,22),(97,12),(123,24),(148,26),(178,34)]
        d.line(samples, fill=RED, width=3, joint="curve")
        for x,y in samples:
            d.ellipse((x-2,y-2,x+2,y+2), fill=RED)
    elif number == 5:
        d.rounded_rectangle((33,4,164,65), radius=28, fill="#C5B6A2", outline=NAVY, width=2)
        d.rounded_rectangle((41,9,156,63), radius=23, fill="#42474B")
        for x,y,r in [(101,28,9),(111,20,10),(123,17,9),(135,12,8)]:
            d.ellipse((x-r,y-r,x+r,y+r), fill="#8D8680")
        d.rectangle((61,26,102,39), fill="#E0BA79")
        d.polygon([(102,29),(112,29),(119,35),(119,39),(102,39)], fill=RED)
        for x in (73,105):
            d.ellipse((x,36,x+8,44), fill=NAVY)
        burst(94,39)
    elif number == 6:
        for x, color in [(41,"#537D88"),(73,"#B65A4B"),(105,"#548069")]:
            d.rectangle((x,22,x+22,43), fill=color)
            d.ellipse((x,17,x+22,26), fill=color, outline=NAVY)
            d.line((x+7,21,x+15,21), fill=NAVY, width=2)
        d.ellipse((82,8,89,15), fill=WHITE, outline=NAVY)
        d.rectangle((137,28,157,43), fill="#B88650", outline=NAVY)
        d.line((142,30,151,30), fill=NAVY)
    elif number == 7:
        for x in range(43,80,8):
            d.line((x,7,x,41), fill=NAVY, width=2)
        for y in range(13,38,7):
            d.line((35,y,89,y), fill=NAVY, width=2)
        d.rectangle((41,10,83,38), fill=NAVY)
        d.rectangle((49,15,75,32), fill="#5E956F", outline=WHITE)
        for x,h in [(106,28),(121,22),(136,17),(151,11),(166,6)]:
            d.rectangle((x,43-h,x+8,43), fill=RED)
    elif number == 8:
        d.line((51,8,51,47), fill=NAVY, width=2)
        for y in range(9,29,4):
            d.rectangle((52,y,99,y+3), fill=RED if y%8 == 1 else WHITE)
        d.rectangle((52,9,71,20), fill=NAVY)
        for x in (56,61,66):
            for y in (12,16):
                d.point((x,y), fill=WHITE)
        for x in range(24,183,13):
            d.line((x,34,x,47), fill=NAVY, width=2)
        d.line((19,37,183,37), fill=NAVY, width=2)
    elif number == 10:
        for x in range(20, 181, 11):
            y = x*x%41
            d.ellipse((x,y,x+1,y+1), fill=WHITE)
        d.polygon([(118,32),(133,21),(155,21),(169,29),(175,41),(151,47),(125,43)], fill="#AA8E73")
        d.ellipse((145,29,159,36), fill="#826D63")
        d.rectangle((58,20,94,30), fill="#507BA4", outline=WHITE)
        d.rectangle((72,14,82,35), fill="#DDB16D")
        d.line((82,27,112,34,121,31), fill=WHITE, width=2)
    elif number == 12:
        d.polygon([(94,8),(120,12),(119,31),(108,42),(95,32)], fill="#388372", outline=WHITE)
        d.line((100,24,106,30,115,19), fill=WHITE, width=2)
        d.rectangle((43,19,79,29), fill=WHITE, outline=NAVY)
        for x in range(50,75,6):
            d.line((x,20,x,23), fill=NAVY)
        d.line((33,24,43,24), fill=NAVY, width=2)
        d.line((34,18,34,30), fill=NAVY, width=2)
        d.line((79,24,91,24), fill=NAVY)
    else:
        for x,y,r in [(54,21,10),(68,16,13),(83,20,10),(96,24,7)]:
            d.ellipse((x-r,y-r,x+r,y+r), fill=WHITE)
        for x in (52,68,84,99):
            d.line((x-3,36,x+3,36), fill=NAVY)
            d.line((x,33,x,39), fill=NAVY)
        d.rounded_rectangle((125,5,134,36), radius=4, fill=WHITE, outline=NAVY)
        d.ellipse((122,30,137,45), fill=RED)
        d.line((130,19,130,38), fill=RED, width=3)
    return picture.resize((width, height), Image.Resampling.LANCZOS)


def card(image, draw, x, y, width, height, number):
    label, metric, title, body, source, status, why = SCENES[number-1]
    large = bool(why)
    draw.rectangle((x,y,x+width-1,y+height-1), fill=WHITE, outline=EDGE)
    scene_height = 37 if large else (22 if number == 4 else 25)
    image.paste(scene(number, width-2, scene_height), (x+1,y+1))
    draw.ellipse((x+5,y+4,x+23,y+22), fill=RED, outline=WHITE)
    put(draw, x+14,y+8,str(number),"label",11,WHITE,"m")
    badge(draw,x+width-6,y+4,metric,RED)
    x0, y0 = x+7, y+scene_height+4
    put(draw,x0,y0,label,"label",9,RED)
    footer = y+height-13
    body_lines = lines(body,"body",11,width-14)
    body_step = 10 if number == 4 else 11
    why_text = "WHY IT MATTERS: " + why
    why_lines = lines(why_text,"body",11,width-14) if why else []
    for title_size in range(19 if large else 15, 11, -1):
        title_lines = lines(title,"title",title_size,width-14)
        step = title_size
        if y0+10+step*len(title_lines)+body_step*(len(body_lines)+len(why_lines)) <= footer:
            break
    else:
        raise ValueError(f"Story {number} exceeds its panel")
    row_y = y0+10
    for line in title_lines:
        put(draw,x0,row_y,line,"title",title_size,NAVY)
        row_y += step
    for line in body_lines:
        put(draw,x0,row_y,line,"body",11)
        row_y += body_step
    for index,line in enumerate(why_lines):
        if index == 0:
            prefix = "WHY IT MATTERS: "
            put(draw,x0,row_y,prefix,"body",11,RED)
            put(draw,x0+font("body",11).getlength(prefix),row_y,line[len(prefix):],"body",11)
        else:
            put(draw,x0,row_y,line,"body",11)
        row_y += body_step
    fill = {"CONFIRMED":"#286049","OFFICIAL":NAVY,"REPORTED":"#E9BD72"}[status]
    badge_width = badge(draw,x+width-5,footer,status,fill,INK if status == "REPORTED" else WHITE)
    source_text = "5 Dec - " + source
    assert font("body",9).getlength(source_text) <= width-badge_width-16
    put(draw,x0,footer+2,source_text,"body",9,NAVY)


LAND = [
    [(5,20),(14,15),(23,17),(32,11),(59,10),(71,14),(84,10),(99,14),(107,22),
     (96,27),(88,28),(81,35),(72,39),(67,47),(62,46),(55,39),(44,32),(36,27),(24,28),(15,23)],
    [(65,48),(74,44),(87,48),(97,55),(99,61),(91,65),(88,73),(80,81),(74,75),(72,65),(66,60)],
    [(96,12),(109,5),(130,5),(132,12),(123,18),(108,18)],
    [(136,29),(145,24),(149,16),(162,13),(170,17),(182,12),(203,13),(223,9),
     (249,13),(269,10),(287,15),(301,18),(288,22),(279,31),(269,32),(262,40),(253,43),
     (251,52),(244,48),(236,42),(224,41),(216,50),(208,42),(199,38),(190,42),(181,35),
     (168,34),(158,31),(145,34)],
    [(140,36),(158,33),(174,39),(183,48),(174,57),(172,66),(166,73),(158,70),
     (153,60),(149,54),(139,52),(134,44)],
    [(240,51),(250,55),(259,56),(270,60),(267,63),(253,60),(242,58)],
    [(249,66),(258,62),(273,61),(288,66),(292,74),(279,79),(265,76),(251,77),(244,72)],
    [(179,62),(181,59),(183,65),(180,70),(178,69)],
    [(299,72),(303,68),(306,72),(302,78),(297,81)],
]
PINS = [
    ((176,26),(174,14)), ((211,39),(211,53)), ((177,38),(169,34)),
    ((83,32),(94,25)), ((254,40),(270,45)), ((138,49),(126,53)),
    ((42,37),(32,34)), ((55,39),(54,52)), ((184,44),(193,51)),
    ((248,34),(236,24)), ((80,35),(89,43)), ((168,62),(174,77)),
    ((251,27),(259,19)),
]


def map_panel(draw, x, y, width, height):
    draw.rectangle((x,y,x+width-1,y+height-1), fill=WHITE, outline=EDGE)
    put(draw,x+7,y+4,"THE DAY ON THE MAP","label",12,NAVY)
    ox, oy = x+7, y+17
    draw.rectangle((ox,oy,ox+308,oy+89), fill="#D6E6EA")
    for offset in (20,40,60,80):
        draw.line((ox,oy+offset,ox+308,oy+offset),fill="#C5DCE1")
    for continent in LAND:
        draw.polygon([(ox+a,oy+b) for a,b in continent], fill="#E5D7B6", outline="#B6AB91")
    for (ax,ay),(bx,by) in PINS:
        draw.line((ox+ax,oy+ay,ox+bx,oy+by),fill=RED)
    for index, (_, (bx,by)) in enumerate(PINS,1):
        cx,cy = ox+bx,oy+by
        draw.ellipse((cx-7,cy-7,cx+7,cy+7),fill=RED,outline=WHITE)
        put(draw,cx,cy-3,str(index),"label",8,WHITE,"m")
    put(draw,x+7,y+height-13,"Pins match stories 1-13 - 6 continents","body",10,NAVY)


def briefs_panel(draw, x, y, width, height):
    draw.rectangle((x,y,x+width-1,y+height-1), fill=NAVY)
    put(draw,x+8,y+4,"ALSO ON SATURDAY 5 DECEMBER","label",13,WHITE)
    put(draw,x+width-8,y+6,"10 MORE STORIES - ALL SOURCED","label",10,"#E5C78F","r")
    column_width = (width-24)//2
    draw.line((x+width//2,y+20,x+width//2,y+height-5),fill="#45617A")
    for index,(story,source) in enumerate(BRIEFS):
        column,row = divmod(index,5)
        left = x+8+column*(column_width+8)
        row_y = y+20+row*20+(10 if column == 1 and row >= 2 else 0)
        right = left+column_width
        put(draw,left,row_y,str(index+14),"label",11,"#E5C78F")
        story_left = left+17
        source_width = font("body",9).getlength(source)+5
        wrapped = lines(story,"body",11,right-story_left)
        if len(wrapped) == 2 and font("body",11).getlength(wrapped[-1])+source_width > right-story_left:
            for split in range(len(story.split())-1,0,-1):
                head = " ".join(story.split()[:split])
                tail = " ".join(story.split()[split:])
                if (font("body",11).getlength(head) <= right-story_left
                        and font("body",11).getlength(tail)+source_width <= right-story_left):
                    wrapped = [head,tail]
                    break
        assert len(wrapped) <= (3 if index == 6 else 2) and font("body",11).getlength(wrapped[-1])+source_width <= right-story_left, index+14
        for offset,line in enumerate(wrapped):
            put(draw,story_left,row_y+offset*11,line,"body",11,WHITE)
        put(draw,right,row_y+max(1,len(wrapped)-1)*11+1,source,"body",9,"#E5C78F","r")


def main():
    image = Image.new("RGB",(1024,724),PAPER)
    draw = ImageDraw.Draw(image)
    rng = Random(20261205)
    for y in range(28,724,4):
        draw.line((0,y,1023,y),fill="#F2EDDF")
    for _ in range(8200):
        x,y = rng.randrange(1024),rng.randrange(724)
        draw.point((x,y),fill="#EDE6D6" if min(x,1023-x,y,723-y)<10 else "#F1EADC")
    for left,right,color in [(0,1,"#DCD1BA"),(2,4,"#E5DBC7"),(5,7,"#EEE5D3")]:
        draw.rectangle((left,26,right,722),fill=color)
        draw.rectangle((1023-right,26,1023-left,722),fill=color)

    draw.rectangle((0,0,1023,25),fill=NAVY)
    put(draw,14,7,"THE WORLD IN ONE DAY","label",15,WHITE)
    put(draw,1010,8,"23 DATED STORIES - 6 CONTINENTS - 13 DRAWN SCENES - EVERY ITEM SOURCED","label",11,WHITE,"r")
    put(draw,13,33,"Saturday 5 December 2026","title",45,NAVY)
    draw.rectangle((701,33,1009,74),fill=WHITE,outline=RED,width=2)
    put(draw,855,41,"Every story on this page happened or was","label",13,RED,"m")
    put(draw,855,56,"first reported on Sat 5 Dec 2026","label",13,RED,"m")
    put(draw,14,81,"Bitcoin crashes to $40,833 - Mine hostages executed in Pakistan - Gaza camps flood - Fujian tunnel fire kills 26 - The Gambia votes","italic",14,"#48443E")
    draw.line((13,100,1010,100),fill=NAVY)
    stats = [
        ("$40,833","4","bitcoin's intraday low"), ("26","5","killed in Fujian tunnel fire"),
        ("8","2","hostages executed at Reko Diq"), ("1,251","2","evacuated from the mine"),
        ("4,000+","3","Gazans hit as 12 camps flood"), ("53%","6","Barrow's winning share, The Gambia"),
    ]
    for index,(value,ref,label) in enumerate(stats):
        x = 13+index*166
        if index:
            draw.line((x,105,x,138),fill=EDGE)
        put(draw,x+6,104,value,"title",25,NAVY)
        put(draw,x+9+font("title",25).getlength(value),105,ref,"label",10,RED)
        put(draw,x+6,129,label,"body",10)

    for start,count,y,height in [(1,3,144,145),(4,5,294,127),(9,5,424,120)]:
        for index in range(count):
            left = 13+index*1002//count
            right = 13+(index+1)*1002//count-5
            card(image,draw,left,y,right-left,height,start+index)
    map_panel(draw,13,548,324,132)
    briefs_panel(draw,342,548,668,132)
    draw.rectangle((13,684,1009,703),fill="#E67E22")
    put(draw,511,689,"DATE CHECK - NOT 5 DEC - broke 4 Dec: US F-16 lost off Hormuz (pilot rescued) - blast at Russia's Sarov nuclear site kills 5 - Huang hearing transcript - followed here, not counted as 5 Dec stories.","label",10,WHITE,"m")
    put(draw,13,710,"All 23 stories occurred or were first reported on Saturday 5 December 2026 (any time zone).","body",10,NAVY)
    put(draw,1010,710,"CONFIRMED = 2+ outlets - OFFICIAL = agency or official data - REPORTED = one outlet","label",9,NAVY,"r")
    image.save(Path(__file__).with_name("entry.png"),optimize=True)


if __name__ == "__main__":
    main()
