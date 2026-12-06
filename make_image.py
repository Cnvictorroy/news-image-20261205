from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SIZE = 1024
BACKGROUND = "#0A1C30"
PANEL = "#132C49"
GRID = "#2A4A6B"
WHITE = "#FFFFFF"
MUTED = "#B9C7D8"
RED = "#FF5347"
AMBER = "#FFC44D"
GREEN = "#37D67A"

FONT_DIR = Path("C:/Windows/Fonts")
FONT_PAIRS = (
    ("arialbd.ttf", "arial.ttf"),
    ("segoeuib.ttf", "segoeui.ttf"),
    ("calibrib.ttf", "calibri.ttf"),
    ("verdanab.ttf", "verdana.ttf"),
)
BOLD, REGULAR = next(
    (FONT_DIR / bold, FONT_DIR / regular)
    for bold, regular in FONT_PAIRS
    if (FONT_DIR / bold).is_file() and (FONT_DIR / regular).is_file()
)


def wrap(text, font, width):
    lines = []
    line = ""
    for word in text.split():
        candidate = f"{line} {word}" if line else word
        if line and font.getlength(candidate) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    lines.append(line)
    return lines


def block(text, size, font_file, color, gap=0, max_lines=None):
    return text, size, font_file, color, gap, max_lines


def layout_text(draw, bounds, blocks, center=False):
    left, top, right, bottom = bounds
    width = right - left
    for shrink in range(15):
        rows = []
        y = top
        fits = True
        for text, size, font_file, color, gap, max_lines in blocks:
            font = ImageFont.truetype(str(font_file), max(11, size - shrink))
            lines = wrap(text, font, width)
            if max_lines is not None and len(lines) > max_lines:
                fits = False
                break
            for index, line in enumerate(lines):
                x0, y0, x1, y1 = draw.textbbox((0, 0), line, font=font)
                if x1 - x0 > width:
                    fits = False
                    break
                x = left + (width - (x1 - x0)) // 2 if center else left
                rows.append(((x - x0, y - y0), line, font, color))
                y += y1 - y0
                if index < len(lines) - 1:
                    y += max(3, font.size // 6)
            y += 4 + gap
        if fits and y <= bottom:
            for position, line, font, color in rows:
                draw.text(position, line, font=font, fill=color)
            return
    raise ValueError(f"Text does not fit in {bounds}: {blocks[0][0]}")


def panel(draw, bounds, accent):
    left, top, _, _ = bounds
    draw.rounded_rectangle(bounds, radius=12, fill=PANEL, outline=GRID, width=2)
    draw.rounded_rectangle((left + 16, top + 13, left + 41, top + 15), radius=1, fill=accent)


def story(draw, bounds, accent, label, title, paragraphs, large=False):
    left, top, right, bottom = bounds
    panel(draw, bounds, accent)
    blocks = [
        block(label, 20 if large else 17, BOLD, accent, 5, 1),
        block(title, 36 if large else 27, BOLD, WHITE, 5),
    ]
    blocks.extend(
        block(paragraph, 23 if large else 21, REGULAR, MUTED, 3)
        for paragraph in paragraphs
    )
    layout_text(draw, (left + 16, top + 25, right - 14, bottom - 8), blocks)


def bitcoin_chart(draw):
    left, top, right, bottom = 682, 228, 963, 414
    for index in range(5):
        y = top + (bottom - top) * index // 4
        draw.line((left, y, right, y), fill=GRID)
    for index in range(4):
        x = left + (right - left) * index // 3
        draw.line((x, top, x, bottom), fill=GRID)

    prices = (126200, 59552, 50889, 40833)
    points = [
        (left + 7 + index * (right - left - 14) // 3,
         bottom - round((price - 35000) * (bottom - top) / 96000))
        for index, price in enumerate(prices)
    ]
    draw.polygon([*points, (points[-1][0], bottom), (points[0][0], bottom)], fill=GRID)
    draw.line(points, fill=RED, width=5, joint="curve")
    for x, y in points:
        draw.ellipse((x - 5, y - 5, x + 5, y + 5), fill=RED, outline=WHITE)
    draw.line((left, bottom, right, bottom), fill=GRID, width=2)
    for x, label, color in (
        (675, "OCT $126,200", MUTED),
        (775, "DEC 1 $59,552", MUTED),
        (875, "$40,833", RED),
    ):
        layout_text(draw, (x, 428, x + 94, 454),
                    [block(label, 14, BOLD, color, max_lines=1)], center=True)


def main():
    image = Image.new("RGB", (SIZE, SIZE), BACKGROUND)
    draw = ImageDraw.Draw(image)

    layout_text(draw, (36, 43, 988, 139), [
        block("THE WORLD IN ONE PICTURE", 56, BOLD, WHITE, 4, 1),
        block("SATURDAY, DECEMBER 5, 2026 - THE DAY IN BRIEF", 25, BOLD, AMBER, max_lines=1),
    ])
    draw.line((36, 147, 987, 147), fill=GRID, width=2)
    draw.line((36, 147, 123, 147), fill=AMBER, width=2)

    panel(draw, (36, 168, 987, 498), RED)
    draw.line((660, 193, 660, 473), fill=GRID)
    layout_text(draw, (54, 193, 647, 488), [
        block("MARKETS - CRYPTO CRASH", 22, BOLD, RED, 4, 1),
        block("BITCOIN CRASHES THROUGH $50,000", 44, BOLD, WHITE, 0, 2),
        block("$40,833", 96, BOLD, RED, 8, 1),
        block("Saturday's intraday low - the lowest since January 2024", 24, REGULAR, MUTED, 5, 1),
        block("$3.6 BILLION in leveraged bets liquidated in 24 hours", 24, BOLD, WHITE, 0, 1),
        block("About 500,000 traders wiped out", 24, REGULAR, WHITE, 0, 1),
        block("Down 66% from October's record $126,200", 24, REGULAR, WHITE, 0, 1),
        block("A quantum-computing scare lit the fuse", 24, REGULAR, WHITE, 0, 1),
    ])
    bitcoin_chart(draw)

    story(draw, (36, 518, 503, 738), RED, "CHINA - DISASTER", "TUNNEL FIRE KILLS 26", (
        "A truck's burning tire filled Fujian's Jikeng Tunnel with smoke before dawn, trapping the cars behind it.",
        "China's State Council has taken over the investigation.",
    ), large=True)
    story(draw, (520, 518, 987, 738), AMBER, "MARKETS - AI SELLOFF", "NVIDIA ADMITS CONTROL FAILURES", (
        "Nvidia delays its 10-Q filing as the AI selloff deepens: Nasdaq -2.4%, S&P 500 -1.5% on the day.",
        "U.S. jobs shrank by 6,000 in November; jobless rate 4.0%. Gold: $3,783 an ounce.",
    ), large=True)

    story(draw, (36, 758, 342, 946), MUTED, "UNITED STATES", "FIRST MILITARY EXECUTION IN 65 YEARS", (
        "Fort Hood shooter Nidal Hasan was executed by firing squad - the U.S. military's first execution since 1961.",
    ))
    story(draw, (358, 758, 664, 946), MUTED, "WAR AND SECURITY", "KYIV STRUCK; F-16 DOWN NEAR HORMUZ", (
        "MI6: Russia's war casualties top 1.6 million, for about 0.3% of Ukraine gained this year.",
        "A blast killed 5 at a Russian nuclear center; the downed U.S. pilot was rescued.",
    ))
    story(draw, (680, 758, 987, 946), GREEN, "SCIENCE AND HOPE", "CHINA TAPS AN ASTEROID", (
        "Tianwen-2 samples asteroid Kamo'oalewa, the smallest body ever sampled; samples return in 2027.",
        "A near-100%-effective HIV prevention shot reaches Zambia at $40 a year.",
        "CR450 finalized: the world's fastest train, 400 km/h.",
    ))

    draw.line((36, 961, 987, 961), fill=GRID)
    layout_text(draw, (36, 973, 988, 1000), [
        block("S&P 500 -1.5% - NASDAQ -2.4% - NIKKEI -2.7% - HANG SENG -1.2% - GOLD $3,783 - BRENT $91.63",
              21, BOLD, MUTED, max_lines=1),
    ], center=True)
    image.save(Path(__file__).with_name("entry.png"), optimize=True)


if __name__ == "__main__":
    main()
