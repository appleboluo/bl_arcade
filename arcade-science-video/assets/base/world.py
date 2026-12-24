"""Original side-scroller art. Static tiles are cached, effects and sprites animate per frame."""

from pixels import *
import pixels as p
from PIL import ImageChops

NAVY = "100e29"
ICE = "6efff3"
YELLOW = "ffe269"
WHITE = "fffbdc"
PINK = "ff537d"
FLOOR = 302


def label(s, x, y, n, c=WHITE, lat=False, edge=1):
    txt(s, x + 1, y + 2, n, NAVY, "mm", edge + 1, lat)
    txt(s, x, y, n, c, "mm", edge, lat)


def bevel(x, y, x2, y2, c, b, r=4):
    for z, k in [(0, NAVY), (2, b), (3, c)]:
        a = max(1, r - z)
        poly(
            k,
            x + z,
            y + z + a,
            x + z + a,
            y + z,
            x2 - z - a,
            y + z,
            x2 - z,
            y + z + a,
            x2 - z,
            y2 - z - a,
            x2 - z - a,
            y2 - z,
            x + z + a,
            y2 - z,
            x + z,
            y2 - z - a,
        )


def star(x, y, r, c=WHITE):
    line(c, 1, x - r, y, x + r, y)
    line(c, 1, x, y - r - 1, x, y + r + 1)
    if r > 3:
        oval(c, x, y, 1)


def heart(x, y, lit=True, u=1):
    for j, row in enumerate(
        ["01100110", "12211221", "12322221", "12222221", "01222210", "00122100", "00011000"]
    ):
        for i, v in enumerate(row):
            if v == "0":
                continue
            col = (
                [NAVY, "a82758", "ff4267", "fff5bd"]
                if lit
                else [NAVY, "5e5376", "27223d", "544c65"]
            )[int(v)]
            rect(col, x + (i - 4) * u, y + (j - 3) * u, x + (i - 3) * u - 1, y + (j - 2) * u - 1)


def gem(x, y, r=7, k=0):
    a = max(2, round(r * (0.4 + 0.6 * abs(cos(k * 0.17)))))
    for w, h, c in [
        (a + 1, r + 3, "54203e"),
        (a, r + 2, "ff9c1c"),
        (0.78 * a, r, "fff683"),
        (0.48 * a, r * 0.73, "ffb52f"),
    ]:
        poly(c, x - w, y, x, y - h, x + w, y, x, y + h)
    line("fffbe1", 1, x - a * 0.7, y - 1, x, y - r + 1, x + 0.4 * a, y - 0.4 * r)
    line("fffed5", 1, x, y - r * 0.5, x, y + 1)


def sky(stage):
    im = canvas(NAVY)
    r = random.Random(stage + 71)
    if stage == 1:
        grad("130f3e", "664594", 0, 170)
        grad("664594", "ffa09c", 170, 273)
        grad("715591", "3374a4", 273, 368)
    else:
        grad("180d36", "842859", 0, 156)
        grad("842859", "ff803e", 156, 279)
        grad("cf3731", "482039", 279, 366)
    for _ in range(134):
        x = r.randrange(270)
        y = r.randrange(198)
        if r.random() < 0.9:
            line("c89db0", 1, x, y, x, y)
        else:
            star(x, y, 1, "ffeabc")
    # Ringed planet
    x, y = 194, 121
    glow(im, x, y, 58, "ffb863", 0.35)
    for rad, c in [(39, "ffae67"), (37, "ffe999"), (34, "ffbf75")]:
        oval(c, x, y, rad)
    for j in range(16):
        v = r.randint(-27, 29)
        w = sqrt(32**2 - v * v)
        line("ff9970", r.randint(1, 4), x - w, y + v, x + w, y + v)
    for dy, c in [(1, "aa5987"), (0, "ffca86"), (-2, "fff2a0")]:
        line(
            c,
            2,
            x - 37,
            y + 1,
            x - 63,
            y + 18 + dy,
            x - 53,
            y + 21 + dy,
            x - 11,
            y + 13 + dy,
            x + 28,
            y,
            x + 61,
            y - 16 + dy,
            x + 61,
            y - 20 + dy,
            x + 39,
            y - 18,
        )
    for i in range(30):
        x = r.randrange(265)
        y = r.randrange(152, 220)
        for j in range(4):
            oval("df8a9e" if stage == 1 else "e76451", x + j * 7, y - j % 2, 8 + j, 2 + j % 2)
    for j in range(3):
        col = ["865996", "553e80", "30285e"][j] if stage == 1 else ["be4855", "84304d", "502244"][j]
        for x in range(-9, 304, 18):
            v = round(203 + 18 * j + 24 * sin(x * 0.047 + j * 2.7) + r.random() * 29)
            if stage == 1:
                poly(
                    col,
                    x - 22,
                    282,
                    x - 15,
                    v + 32,
                    x - 6,
                    v,
                    x + 6,
                    v - 5,
                    x + 12,
                    v + 13,
                    x + 21,
                    282,
                )
                line(["a776ab", "785096", "444078"][j], 2, x - 13, v + 29, x - 6, v, x + 6, v - 5)
            else:
                poly(col, x - 23, 285, x, v - 12, x + 14, v + 25, x + 28, 285)
                line("eb7147", 1, x - 9, v + 26, x, v - 12, x + 4, v)
    for j in range(320):
        x = r.randrange(W)
        y = r.randrange(282, 366)
        line(
            r.choice(
                ["fb9c8a", "aa6a98", "66417a"] if stage == 1 else ["ffcd53", "f74a26", "ff8922"]
            ),
            1,
            x,
            y,
            x + r.randrange(3, 24),
            y,
        )
    return im


SKIES = [None, sky(1), sky(2)]


def scenery(stage, cam, f):
    im = canvas(SKIES[stage])
    hot = stage == 2
    for i in range(33):
        x = (41 * i - cam * 0.08) % 285 - 10
        y = 51 + ((i * 43 - f * 0.08) % 153)
        if (f + i * 13) % 45 < 5:
            star(x, y, 2)
    for i in range(6):
        x = ((i * 99 - cam * 0.28) % 594) - 125
        if x > 300 or x < -50:
            continue
        y = 170 + i * 71 % 97
        # Distant ruined towers and suspension bridges
        shade = "35214a" if hot else "29265c"
        lit = "a14047" if hot else "644882"
        line(shade, 2, x, y + 40, x + 26, y + 51, x + 53, y + 56, x + 80, y + 51, x + 108, y + 27)
        for j in range(4):
            b = x + j * 8
            h = y - 5 * (j % 2)
            rect(shade, b, h, b + 7, 285)
            line(lit, 1, b, h, b, h + 8)
        rect(shade, x - 3, y + 13, x + 34, y + 18)
        for j in range(3):
            rect("fc9c52" if hot else "b287c6", x + 7 + j * 9, y + 25, x + 9 + j * 9, y + 32)
        if i % 2 == 0:
            line(shade, 2, x + 15, y, x + 15, y - 24)
            poly(
                "eb5971",
                x + 15,
                y - 23,
                x + 32,
                y - 21 + sin(f * 0.2) * 2,
                x + 27,
                y - 16,
                x + 32,
                y - 11,
                x + 15,
                y - 13,
            )
        if not hot and y < 242:
            rect("428bb2", x + 12, y + 47, x + 20, 289)
            for j in range(7):
                yy = y + 47 + (9 * j + 2 * f) % max(1, 241 - y)
                line("83dfe4", 1, x + 13 + j % 6, yy, x + 13 + j % 6, yy + 4)
    for i in range(60):
        x = (37 * i - cam * 0.55 - f * 0.14) % 280 - 5
        y = 352 - ((29 * i + f * (0.64 if hot else 0.27)) % 187)
        c = ("ffbe48" if hot else "88fff3") if i % 4 == 0 else ("ed7246" if hot else "7490b1")
        line(c, 1, x, y, x + 1, y + 1)
    for x in range(0, 270, 5):
        y = round(348 + 3 * sin((x + f * 1.8) * 0.11))
        rect("fa541f" if hot else "127799", x, y, x + 5, 366)
        line("ffed73" if hot else "9effee", 2, x, y, x + 5, y)
    return im


def platform(x, u, stage, n):
    if x > W + 5 or u < -4:
        return
    r = random.Random(n + 785)
    c = (
        ["41f1cf", "159f9c", "154460", "232047", "464076", "1c1735"]
        if stage == 1
        else ["ffce60", "e46629", "772941", "321934", "632947", "1c142e"]
    )
    y = FLOOR
    rect(c[5], x, y, u, y + 66)
    for i in range(int(x), int(u), 17):
        for j in range(3):
            v = y + 9 + 16 * j
            a = i + (j % 2) * 6
            if a > u - 2:
                continue
            rect(c[3], a, v, min(u, a + 15), v + 14)
            line(c[4], 1, a, v + 8, a, v + 2, a + 2, v, min(u, a + 12), v)
            for _ in range(2):
                b = a + r.randint(2, 12)
                d = v + r.randint(3, 12)
                if b < u - 1:
                    line(c[4], 1, b, d, b + 2, d)
        if r.random() < 0.3 and i + 5 < u:
            v = y + 15 + r.randint(2, 25)
            poly(c[1], i + 3, v - 3, i + 6, v, i + 3, v + 4, i, v)
            rect(c[0], i + 2, v - 1, i + 3, v)
    rect(c[2], x, y, u, y + 8)
    rect(c[1], x, y, u, y + 4)
    line(c[0], 2, x, y, u, y)
    for a in range(int(x) + 3, int(u) - 3, 6):
        v = r.randint(4, 16)
        line(c[1], 3, a, y + 3, a, y + v)
        if r.random() < 0.31:
            line(c[0], 1, a, y, a + 1, y - r.randint(2, 6))
            line(c[1], 2, a, y, a - 3, y - 3)


def gate(im, x, w, f, hot, face="mad"):
    # Iron guardian. Width is readable even in the overhead cap.
    y = FLOOR
    u = x + w
    red = "ed3f59" if hot else "ba4688"
    light = "ff995e" if hot else "fb9cdc"
    dark = "73203f" if hot else "5b2767"
    rect("140f2b", x - 2, 171, u + 2, y - 1)
    for j in range(7):
        v = y - 18 * (j + 1)
        rect(dark, x, v, u, v + 15)
        line(red, 2, x + 1, v + 10, x + 1, v + 1, u - 5, v + 1)
        line(light, 1, x + 1, v + 1, x + 7, v + 1)
        for a in range(x + 9 + j % 2 * 11, u - 4, 21):
            line("291333", 2, a, v, a, v + 15)
        for a in range(x + 4, u - 4, 8):
            line(red, 1, a, v + 8, a + 2, v + 8)
    for a in (x + 2, u - 2):
        line(light, 1, a, 179, a, y - 2)
    for i in range(3):
        v = y - ((i * 37 + f * 1.1) % 112)
        line("ffd679", 1, x + 2, v, x + 2, v - 6)
    m = round((x + u) / 2)
    for a in [x + 1, u - 1]:
        poly(NAVY, a - 6, 172, a, 147, a + 7, 172)
        poly("f9c86b", a - 4, 169, a, 151, a + 3, 169)
        line("fff1be", 1, a - 3, 167, a, 154)
    bevel(x - 6, 164, u + 6, 206, dark, red, 6)
    line(light, 2, x - 1, 168, u, 168)
    bevel(m - 17, 171, m + 17, 194, "180e2c", "341536", 4)
    for s in (-1, 1):
        a = m + s * 8
        if face == "laugh":
            line(YELLOW, 2, a - 4, 184, a, 180, a + 4, 184)
        elif face == "shock":
            oval("fff5c3", a, 182, 4, 6)
            rect(NAVY, a - 1, 180, a + 1, 184)
        else:
            poly("ffbf3c", a - 5 * s, 183, a + 5 * s, 178, a + 4 * s, 186, a - 3 * s, 186)
            line("fffbd4", 1, a - 2 * s, 184, a + 4 * s, 181)
        poly("fff6ca", m + s * 5, 194, m + s * 10, 194, m + s * 8, 200)
    if face == "shock":
        txt("!?", m, 139, 20, WHITE, "mm", 2, True)
    for i in range(5):
        a = x + (17 * i + f * 0.16) % w
        b = FLOOR - (f + i * 26) % 93
        rect(light, a, b, a + 1, b + 1)


def coinburst(im, x, y, f, c=YELLOW, power=1):
    if not 0 <= f < 16:
        return
    k = f / 16
    for i in range(13):
        a = i * 2.4
        v = power * (11 + ((i * 53) % 30))
        dx = v * cos(a)
        dy = v * sin(a)
        b = x + dx * k
        h = y + dy * k + 14 * k * k
        line(
            c if i % 2 else WHITE,
            2 if k < 0.55 else 1,
            b,
            h,
            b + (1 - k) * dx * 0.2,
            h + (1 - k) * dy * 0.2,
        )
    if k < 0.5:
        glow(im, x, y, 17, c, 0.43 * (1 - 2 * k))


GOLD = YELLOW
