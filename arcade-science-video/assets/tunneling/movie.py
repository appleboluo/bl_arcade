"""30.4 second original arcade replay, 30 fps. The unit of every cue is one frame."""

from replay import *

INSERT = 192
frames = 720 + INSERT
LENGTH = frames / FPS


def screen(f):
    return f if f < 192 else f + INSERT

HITS = [48, 84, 252, 288]
DASH = [42, 78, 114, 246, 282, 522]
PASS = [120, 528]
JUMPS = [
    (3, 39, 62),
    (140, 174, 78),
    (198, 234, 68),
    (315, 360, 82),
    (550, 586, 77),
    (592, 626, 57),
]
COINS = [
    9,
    15,
    21,
    27,
    33,
    146,
    152,
    158,
    164,
    170,
    204,
    210,
    216,
    222,
    228,
    556,
    562,
    568,
    574,
    580,
    598,
    604,
    610,
    616,
    622,
]
HEAL = [156, 180]


def pos(f):
    # x coordinates are in the level. Hold the camera on impact instead of scrolling backwards.
    stage = 1 if f < 192 else 2
    s = 0 if stage == 1 else 192
    hit = 48 if stage == 1 else 252
    success = 120 if stage == 1 else 528
    if f < hit:
        x = 143 + (f - hit) * 6
    elif f < hit + 36 or (stage == 1 and f < 120):
        d = (f - hit) % 36
        x = 143 - 82 * ease(d, 0, 14) + 82 * ease(d, 22, 36)
    elif f <= 314:
        x = 143 - 93 * ease(f, 288, 305)
    elif f < 480:
        x = 50 + 34 * ease(f, 315, 360)
    elif f < 528:
        x = 84 - 31 * ease(f, 480, 496) + 90 * ease(f, 514, 528)
    else:
        x = 143
    if f >= success:
        x = 143 + 64 * clamp((f - success) / 12) + 6 * max(0, f - success - 12)
        if f >= 630:
            x = min(x, 747)
    if f < success:
        cam = min(0, x - 72) if f < hit else 0
    else:
        cam = max(0, x - 207) + 126 * ease(f, success + 12, success + 45)
    if f >= 630:
        cam = min(cam, 622)
    y = 0
    for a, b, h in JUMPS:
        if a <= f <= b:
            u = (f - a) / (b - a)
            y = round(4 * h * u * (1 - u))
    for a in HITS:
        if a <= f < a + 17:
            u = (f - a) / 17
            y = round(4 * 35 * u * (1 - u))
    if f >= 654:
        y = round(44 * abs(sin((f - 654) * pi / 21)))
    return round(x), round(cam), FLOOR - y


def lives(f):
    return 3 - sum(a <= f for a in HITS) + sum(a <= f for a in HEAL)


def points(f):
    return (
        100 * sum(a <= f for a in COINS)
        + 500 * sum(a + 12 <= f for a in PASS)
        + 2000 * int(f >= 654)
    )


def button(f, events, n=6):
    return int(any(0 <= f - a < n for a in events))


def angle(f):
    if any(0 <= f - a <= 18 for a in HITS):
        return -0.8
    if 384 <= f < 480:
        return -1 if f < 432 else 1
    if 340 <= f < 510 or f >= 630:
        return 0
    return 1


def chest(f, x):
    y = FLOOR - 1
    bevel(x - 20, y - 26, x + 20, y, "a84938", "ffa83e")
    for i in [-14, 12]:
        rect("ffc647", x + i, y - 23, x + i + 3, y - 4)
    lift = round(19 * ease(f, 649, 654))
    bevel(x - 21, y - 38 - lift, x + 21, y - 20 - lift, "ad423f", "ffac28")
    rect("ffca40", x - 20, y - 26 - lift, x + 20, y - 22 - lift)
    rect("fff279", x - 5, y - 26 - lift, x + 5, y - 16 - lift)
    rect("60223e", x - 1, y - 23 - lift, x + 1, y - 19 - lift)
    if lift:
        glow(p.im, x, y - 31, 30, "ffbd31", 0.8)
    if f >= 654:
        for j in range(13):
            k = f - 654
            u = (k - j % 3 * 2) / 30
            if 0 <= u <= 1:
                gem(x + (j - 6) * 14 * u, y - 31 - (80 + (j * 47) % 93) * 4 * u * (1 - u), 5, k + j)


def pickup(im, f, cam):
    for i, a in enumerate(COINS):
        if (f < 192) != (a < 192) or (a > 540 and f < 534):
            continue
        if f > a + 15:
            continue
        x, _, y = pos(a)
        x -= cam
        y -= 23
        if not -12 < x < 283:
            continue
        if f < a:
            gem(x, y + round(sin((f + i * 4) * 0.21) * 2), 7, f + i * 2)
            if (f + i) % 27 == 0:
                star(x + 5, y - 8, 3)
        else:
            coinburst(im, x, y, f - a, YELLOW, 0.65)
    if 130 <= f < 192:
        for a in HEAL:
            x, _, y = pos(a)
            x -= cam
            y -= 43
            if f < a:
                heart(x, y, True, 2)
            else:
                coinburst(im, x, y, f - a, PINK)


def portal(f, x):
    for i in range(4):
        r = 23 - 4 * i
        p.d.ellipse(
            (x - r, 247 - i * 3, x + r, 310 + i * 3),
            fill=["#100f2a", "#4253a8", "#5effe4", "#332573"][i],
        )
    for i in range(6):
        star(x + 10 * cos(f * 0.13 + i), 275 + 21 * sin(f * 0.13 + i), 2, ICE)


def switch(f):
    h = 9 if f < 360 else 3
    bevel(59, 297 - h, 109, 305, "90707e", "eea148")
    rect("ffea5c" if f < 360 else "42f0bf", 67, 294 - h, 101, 296 - h)
    if 313 <= f < 350:
        arrow(84, 242 + round(3 * sin(f * 0.23)), YELLOW)


def play(f):
    stage = 1 if f < 192 else 2
    hit = 48 if stage == 1 else 252
    passed = 120 if stage == 1 else 528
    x, cam, fy = pos(f)
    hx = x - cam
    shake = next((f - a for a in HITS if 0 <= f - a < 6), None)
    if shake is not None:
        cam += [-4, 3, -2, 1, -1, 0][shake]
    im = scenery(stage, cam, f)
    # Spikes in gaps. Align every gap with a parabolic jump.
    gaps = [(-69, 12), (330, 412)] if stage == 1 else [(-137, -66), (334, 422), (577, 664)]
    start = -460
    for n, (lo, hi) in enumerate(gaps + [(1450, 1451)]):
        platform(start - cam, lo - cam, stage, n + stage * 40)
        for k in range(lo + 4, hi - 3, 10):
            a = k - cam
            if -8 < a < 278:
                poly("231334", a - 6, 344, a, 313, a + 6, 344)
                poly("d8d1dc", a - 4, 341, a, 316, a + 2, 341)
                line("ff7549", 1, a + 1, 331, a + 3, 340)
        start = hi
    if stage == 2 and 312 <= f < 518:
        switch(f)
    for i in range(26):
        a = (f + 7 * i) % 45
        xx = 11 * i - (cam // 2) % 12
        if a < 10:
            line("ffbc50" if stage == 2 else "9bfedc", 1, xx, 345 - a * 2, xx + 1, 345 - a * 2)
    # Squash on impact and flick the scarf back on each dash.
    hurt = any(0 <= f - a < 20 for a in HITS)
    jumping = any(a <= f < b for a, b, _ in JUMPS)
    dashing = any(0 <= f - a < 9 for a in DASH)
    pose = (
        "hurt"
        if hurt
        else "jump"
        if jumping
        else "dash"
        if dashing
        else "win"
        if f >= 654
        else "blink"
        if 630 <= f < 654
        else "run"
    )
    if not jumping:
        oval("19132b", hx, FLOOR - 1, 17, 2)
    if dashing or 509 <= f < 522:
        for i in range(13):
            a = hx - (i * 13 + f * 5) % 75
            b = fy - 6 - (i * 37) % 38
            line(ICE if i % 3 else WHITE, 1, a - 16, b, a, b)
        glow(im, hx, fy - 22, 35, ICE, 0.35)
    elif not hurt and not jumping and f < 635:
        for i in range(4):
            q = (f + i * 4) % 16
            oval(
                "ebcac3" if i % 2 else "8a7188",
                hx - 9 - q * 2,
                FLOOR - 4 - q * 0.45,
                max(0, 3 - q // 4),
            )
    if 502 <= f < 524:
        for i in range(14):
            a = 2.4 * i
            r = 16 + ((i * 9 - f * 3) % 44)
            x1 = hx + cos(a) * r
            y1 = fy - 22 + sin(a) * r
            line(ICE, 1, x1, y1, x1 + cos(a) * 6, y1 + sin(a) * 6)
        glow(im, hx, fy - 22, 28, ICE, 0.42)
    pickup(im, f, cam)
    if stage == 1 and f >= 132:
        portal(f, 538 - cam)
    if stage == 2 and f >= 576:
        chest(f, 803 - cam)
    if f < passed or f >= passed + 12:
        hero(im, hx, fy, f, pose)
    width = 30 if stage == 1 else 60 - round(30 * ease(f, 480, 491))
    if -80 <= 160 - cam < W + 20:
        gate(
            im,
            160 - cam,
            width,
            f,
            stage == 2,
            "shock" if f >= passed else "laugh" if hurt else "mad",
        )
    for a in HITS:
        coinburst(im, 157, FLOOR - 21, f - a, "ff9b50")
    if passed <= f < passed + 12:
        k = f - passed
        trace(im, f, 160,190,.3,269,22,86,round(157 + k*6))
        glow(im, 147 if k < 8 else 206, 271, 20, ICE, 0.47)
    coinburst(im, 201 - cam, FLOOR - 24, f - passed - 12, ICE, 1.4)
    if 120 <= f < 145 or 528 <= f < 553:
        for j in range(15):
            a = (f * 10 + j * 31) % 325
            b = 159 + j * 10
            if abs(a - hx) > 31:
                line("91fae8", 1, a, b, a - 17, b)
    if f in range(312, 384) and f >= 360:
        coinburst(im, 84, 290, f - 360, ICE, 1.42)
    if 145 <= f < 182 or 550 <= f < 626 or f < 38 or 204 <= f < 230:
        taken = [a for a in COINS if 0 <= f - a < 10]
        if taken:
            label("+100", hx, fy - 63 - round((f - taken[-1]) * 1.55), 12, GOLD, True)
    if f >= 654:
        for j in range(52):
            x = (j * 73 + f) % W
            y = 48 + (j * 29 + (f - 654) * (j % 3 + 2)) % 304
            line([ICE, PINK, YELLOW][j % 3], 2, x, y, x + (j % 5) - 2, y + 4)
    # A tight impact cut, preserving the status bar and controller in screen space.
    if any(a <= f < a + 12 for a in HITS):
        view = im.crop((27, 93, 249, 354)).resize((270, 319), Image.Resampling.NEAREST)
        im.paste(view, (0, 44))
    if 636 <= f < 654:
        label("A", 179, 226, 18, GOLD, True)
        arrow(179, 243 + round(2 * sin(f * 0.35)), WHITE)
    if hurt:
        a = max(k for k in HITS if k<=f)
        label("-1", 94, 173 - round((f-a)*1.4), 20, PINK, True, 2)
    if f < 48:
        banner("你是一颗电子", "能穿墙吗？")
    elif f < 120:
        banner("翻墙需要 2 格能量", "你只有 1 格", ICE)
        battery(56,200,1,ICE)
        battery(184 if shake is not None else 175,138,2,YELLOW)
    elif f < 192:
        banner("能量没变，墙也没破", "怎么穿过去的？")
    elif f < 252:
        banner("刚才那一幕叫", "量子隧穿", ICE)
        if f >= 217:
            label("墙厚 × 2", 190-cam,138,15,YELLOW)
    elif f < 312:
        banner("墙越厚，传出的波越弱", "穿过去的机会越小")
        if 264 <= f < 288 or f >= 300:
            trace(im,f,160,220,.6,228,20,111,252)
    elif f < 384:
        banner("只剩一颗心了", "踩开关，换条路！" if f<360 else "换路成功！", ICE)
    elif f < 528:
        banner("薄墙更容易穿", "也不能保证成功！")
    elif f < 588:
        banner("穿过去了！", "这次运气真好", ICE)
    elif f < 654:
        banner("能量不够翻过墙", "电子仍有机会穿过去")
    else:
        label("STAGE CLEAR", 135, 75, 22, YELLOW, True, 2)
        label("这就是量子隧穿", 135, 118, 25, ICE, edge=2)
        label("+2000", 135, 159, 18, WHITE, True)
    if 556<=f<630:
        label("连击 × " + str(sum(540<a<=f for a in COINS)),135,334,16,YELLOW)
    return im


def choice(f):
    im = scenery(2, 0, f)
    im = canvas(Image.blend(im, Image.new("RGB", (W, H), "#100c2b"), 0.63))
    banner("能量相同，墙一样高", "你选哪一堵？" if f<432 else "选薄墙！", ICE)
    for j, x in enumerate([72, 198]):
        selected = j == int(f >= 432)
        border = YELLOW if selected else "605583"
        bevel(x - 57, 139, x + 57, 310, "211937", border, 8)
        w = 54 if j == 0 else 27
        # Use a small portrait of each in-game gate.
        tmp = canvas("211937")
        gate(tmp, 135 - w // 2, w, f, True, "mad" if j == 0 else "laugh")
        tile = tmp.crop((91, 145, 179, 304)).resize((46, 83), Image.Resampling.NEAREST)
        im = canvas(im)
        im.paste(tile, (x - 23, 176))
        label("厚墙" if j == 0 else "薄墙", x, 160, 16, WHITE)
        odds = transmission(.6 if j==0 else .3)
        label("?" if f<432 else f"{odds:.2%}", x, 282, 18, PINK if j == 0 else ICE, True)
        if selected:
            arrow(x, 121 + round(3 * sin(f * 0.38)), YELLOW)
            for side in [-1, 1]:
                star(x + side * 51, 149 + round(8 * sin(f * 0.2)), 3)
    label("本关穿过的概率", 135, 334, 16, WHITE if f < 432 else YELLOW)
    if f >= 458:
        coinburst(im, 198, 271, f - 458, YELLOW, 1.35)
    return im


def frame(f):
    if 192 <= f < 192+INSERT:
        im = scanner(f-192)
        hud(f,1,lives(191),points(191))
        joystick(f,0,0,int(f<200))
        return overlay(im,135,240,1)
    if f>=192+INSERT:
        f -= INSERT
    im = choice(f) if 384 <= f < 480 else play(f)
    hud(f, 1 if f < 192 else 2, lives(f), points(f))
    joystick(f, angle(f), button(f, DASH + [458, 650], 8), button(f, [a for a, _, _ in JUMPS], 8))
    return overlay(im, 135, 240, 1)


def selfcheck():
    assert all(lives(i)-lives(i-1)==-1 for i in HITS)
    assert lives(719)==1 and points(719)==5500
    assert [f"{transmission(w):.2%}" for w in (.6,.3)] == ['0.85%', '16.90%']
    return [screen(j) for j in HITS+COINS+HEAL]+[344]
