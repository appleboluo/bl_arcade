from world import *


def hero(im, x, y, f, pose="run", face=1):
    # The little ion cat, with an independent scarf, helmet, boots and eye display.
    x = round(x)
    y = round(y)
    floor = pose == "run"
    hurt = pose == "hurt"
    dash = pose == "dash"
    jump = pose == "jump"
    win = pose == "win"
    blink = pose == "blink" or f % 87 in [84, 85]
    swing = round(6 * sin(f * 0.58)) if floor else (7 if jump or dash else 3)
    if floor:
        y -= int(abs(swing) > 0.5) * 2
    if hurt:
        y += 3
    if dash:
        y += 5

    def a(i):
        return x + face * i

    def box(c, l, v, r, b):
        p1, p2 = sorted([a(l), a(r)])
        rect(c, p1, y + v, p2, y + b)

    def shape(c, *pts):
        poly(c, *[a(p) if i % 2 == 0 else p + y for i, p in enumerate(pts)])

    def bar(c, w, *pts):
        line(c, w, *[a(p) if i % 2 == 0 else p + y for i, p in enumerate(pts)])

    # Tail and legs
    h = -9 + round(sin(f * 0.35) * 3)
    for c, w in [(NAVY, 7), ("0998b3", 4), ("86f8e6", 1)]:
        bar(c, w, -5, -7, -13, -5, -20, h, -22, h - 6)
    bar("fff5bf", 3, -22, h - 6, -22, h - 4)
    for s in (-1, 1):
        b = round(s * swing) + s * 4
        v = -4 if (floor and s * cos(f * 0.58) > 0) or (jump and s < 0) else -1
        bar(NAVY, 7, s * 4, -11, b, v - 2)
        box(NAVY, b - 4, v - 5, b + 6, v + 1)
        box("2866ac", b - 3, v - 4, b + 4, v - 1)
        box("c8f9fd", b, v - 4, b + 4, v - 3)
        box("66c8e6", b - 3, v - 1, b + 5, v)
    box(NAVY, -10, -21, 9, -7)
    box("187fa8", -8, -20, 7, -7)
    box("9debe1", 0, -18, 6, -9)
    box("fff6d8", 1, -16, 6, -13)
    for s in (-1, 1):
        b = s * 10 - swing // 2
        v = -26 if win or jump else -11
        bar(NAVY, 8, s * 6, -16, b, v)
        bar("239cb7", 4, s * 6, -16, b, v)
        box(NAVY, b - 3, v - 3, b + 3, v + 3)
        box("ffac45", b - 2, v - 2, b + 2, v + 2)
        box("fff190", b, v - 2, b + 2, v)
    for shift, w, color in [(0, 8, NAVY), (0, 5, "ed3045"), (-1, 2, "ff9262")]:
        pts = []
        for i in range(10):
            pts.extend(
                [
                    -5 - i * (4 if dash else 3),
                    -18 - round(sin(f * 0.36 - i * 0.55) * 3) - i // 3 + shift,
                ]
            )
        bar(color, w, *pts)
    box(NAVY, -11, -23, 11, -17)
    box("fc5141", -10, -22, 10, -19)
    box("ffbb5e", 2, -21, 10, -20)
    # Two triangular ears and a white trim around the dark visor.
    for s in (-1, 1):
        shape(NAVY, s * 16, -31, s * 15, -51, s * 2, -39)
        shape("26c1cc", s * 14, -32, s * 13, -47, s * 4, -38)
        shape("ffae7e", s * 12, -37, s * 12, -44, s * 7, -38)
        bar(ICE, 1, s * 14, -40, s * 14, -46)
    shape(NAVY, -17, -35, -12, -42, 10, -42, 17, -36, 18, -24, 12, -18, -10, -18, -17, -23)
    shape("0c809e", -15, -34, -11, -40, 10, -40, 15, -35, 16, -24, 11, -20, -10, -20, -15, -24)
    shape("35e0da", -15, -34, -10, -40, 10, -40, 15, -34, 12, -27, -14, -27)
    bar("e3fff4", 2, -13, -34, -10, -39, 7, -39)
    shape("07243e", -8, -31, -4, -35, 12, -35, 16, -31, 16, -24, 12, -21, -6, -21, -10, -24)
    bar("005778", 1, -8, -30, -4, -34, 10, -34)
    box("ffd860", -1, -39, 6, -37)
    box(NAVY, -18, -32, -12, -24)
    box("d7fcf3", -16, -31, -12, -26)
    box("39a5bf", -16, -30, -14, -27)
    for b in [-2, 10]:
        if hurt:
            bar(PINK, 2, b - 2, -30, b + 2, -26)
            bar(PINK, 2, b - 2, -26, b + 2, -30)
        elif win:
            bar("ffe063", 2, b - 3, -27, b, -30, b + 3, -27)
        elif blink:
            box(ICE, b - 2, -28, b + 2, -27)
        else:
            box(ICE, b - 1, -31, b + 1, -26)
            box(WHITE, b - 1, -31, b, -30)
    box("fc877b", -7, -25, -4, -25)
    box("fc877b", 11, -25, 14, -25)
    if win:
        bar(ICE, 1, 2, -26, 4, -24, 6, -26)
    else:
        box(WHITE, 3, -26, 5, -26)
    if hurt:
        for i in range(3):
            ang = f * 0.24 + i * 2.094
            star(x + round(cos(ang) * 19), y - 55 + round(sin(ang) * 5), 3, YELLOW)


def joystick(f, axis, a, b, action="冲刺"):
    rect(NAVY, 0, 363, W, H)
    grad("414568", "15182f", 366, 480)
    line("9695bd", 2, 0, 366, W, 366)
    for x in range(0, W, 7):
        line("252844", 2, x, 371, x + 3, 371)
    for x in [10, 259]:
        for y in [381, 467]:
            oval("100d29", x, y, 4)
            oval("6c6993", x, y - 1, 3)
            line("262743", 1, x - 2, y, x + 2, y - 2)
    for i in range(4):
        oval(NAVY, 53, 428 + i * 2, 32, 11)
    oval("72779a", 53, 426, 31, 11)
    oval("16162f", 53, 426, 26, 9)
    oval("3a3854", 53, 425, 21, 7)
    oval("12122a", 53, 424, 16, 5)
    x = 53 + round(13 * axis)
    y = 395 + abs(round(4 * axis))
    for c, w in [(NAVY, 13), ("7993a8", 8), ("f6fedc", 3)]:
        line(c, w, 53, 424, x, y)
    for c, dx, dy, r in [
        (NAVY, 0, 0, 17),
        ("176897", 0, -1, 15),
        ("18cfcf", 0, -4, 12),
        ("89fff2", -3, -7, 8),
        ("ffffff", -6, -9, 4),
    ]:
        oval(c, x + dx, y + dy, r)
    for x, y, text, g, key, cols in [
        (166, 415, "B", b, "跳跃", ["4178ef", "223b9d", "88d8fb"]),
        (220, 399, "A", a, action, ["ff535e", "a22857", "ffac81"]),
    ]:
        oval(NAVY, x, y + 7, 22, 16)
        oval("777ca2", x, y + 5, 20, 15)
        oval(NAVY, x, y + 4, 19, 14)
        if g:
            glow(p.im, x, y, 27, cols[0], 0.4)
        q = y + round(g * 6)
        oval(cols[1], x, y + 4, 17, 12)
        oval(cols[0], x, q - 2, 17, 12)
        line(cols[2], 2, x - 14, q - 8, x - 8, q - 12, x + 7, q - 12)
        txt(text, x, q - 3, 14, WHITE, "mm", 1, True)
        txt(key, x, y + 30, 11, "d8dffb")
    for i in range(4):
        line("0a0d24", 3, 103 + i * 6, 412, 106 + i * 6, 426)
        line("656381", 1, 105 + i * 6, 412, 108 + i * 6, 426)
    line("0d1226", 2, 24, 459, 242, 459)


def hud(f, stage, hp, score):
    bevel(8, 10, 262, 43, "1f1e42", "615d82")
    for i in range(3):
        heart(25 + i * 20, 25, hp > i, 2)
    txt("STAGE", 129, 20, 8, "aea8d2", "mm", 0, True)
    txt("0" + str(stage), 129, 33, 12, WHITE, "mm", 0, True)
    gem(185, 26, 6)
    txt(f"{score:05d}", 224, 26, 14, YELLOW, "mm", 0, True)
