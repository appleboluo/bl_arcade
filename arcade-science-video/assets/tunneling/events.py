from movie import INSERT, HITS, PASS, COINS, HEAL, DASH, JUMPS, FPS, screen


def cues(rng, zoom, snap, swish, beam, glass, click, spark, pop, sweep, burst, collect, metal):
    # Hold the game clock for the scanner. Its effects use output time.

    zoom(6.4,.24,.95)
    snap(6.4,.9,-.22)
    swish(6.5,.52,.067,240,4100,-.5)
    beam(6.95,.28,.082,-.41)
    glass(6.4+50/FPS,.19,-.12)
    click(8.4,.20)
    swish(8.4,1.55,.024,710,2700)
    spark(8.45,.52,0)
    glass(6.4+106/FPS,.2,.12)
    beam(10.4,.32,.084,.26)
    click(10.4,.11,.31)
    detected = 6.4 + 152/FPS
    pop(detected,.294,.55)
    glass(detected+.033,.26,.40)
    spark(detected,.32,.46)
    # Shift gameplay cues to make room for the 6.4 s scanner cut.
    def shift(fn):
        return lambda at, *args: fn(at + (INSERT/FPS if at >= 6.2 else 0), *args)
    zoom, snap, swish, beam, glass, click, spark, pop, sweep, burst, collect, metal = map(
        shift, (zoom, snap, swish, beam, glass, click, spark, pop, sweep, burst, collect, metal))
    for a, b, _ in JUMPS:
        t = a / FPS
        click(t, 0.188, 0.14)
        sweep(t, 0.23, 230, 1130, 0.186, -0.25, True)
        swish(t, 0.137, 0.027, 450, 3200, -0.28)
        burst(b / FPS, 0.117, 84, 440, 0.129)
        snap(b / FPS, 0.41, 0.03)
    for j, a in enumerate(COINS):
        collect(a / FPS, -0.34 + 0.13 * (j % 5))
    for a in DASH:
        t = a / FPS
        snap(t, 0.66, 0.28)
        beam(t, 0.17, 0.127, -0.2)
        swish(t, 0.21, 0.058, 110, 1480, 0.38)
    for a in HITS:
        t = a / FPS
        metal(t, 1.11, 0.1)
        burst(t, 0.207, 62, 170, 0.13)
        sweep(t + 0.039, 0.342, 720, 68, 0.171, -0.13, True)
        click(t + 0.17, 0.12, -0.28)
        burst(t + 17 / FPS, 0.145, 118, 540, 0.119, -0.48)
    for a in PASS:
        t = a / FPS
        burst(t, 0.184, 112, 600, 0.13)
        spark(t, 0.356, 0.21)
        swish(t, 0.38, 0.049, 450, 4300, 0.34)
        sweep(t, 0.38, 136, 2400, 0.135, 0.27, True)
        pop(t + 0.4, 0.292, 0.55)
        glass(t + 0.435, 0.26, 0.4)
    for a in HEAL:
        glass(a / FPS, 0.29, 0.21)
        sweep(a / FPS, 0.164, 490, 1570, 0.156, 0.16)
    zoom(6.4, 0.21, 0.9)
    sweep(6.4, 0.24, 1200, 80, 0.134)
    snap(10.45, 0.6)
    metal(12, 0.82, -0.22)
    sweep(12.01, 0.197, 315, 1300, 0.146, -0.17, True)
    spark(12.16, 0.25, -0.15)
    zoom(12.8, 0.21, 0.92)
    for a, side in [(384, -0.52), (432, 0.52), (458, 0.43)]:
        snap(a / FPS, 0.82, side)
        sweep(a / FPS, 0.095, 465, 1540, 0.209, side, True)
    pop(458 / FPS, 0.286)
    burst(16, 0.37, 65, 268, 0.127)
    metal(491 / FPS, 0.91, 0.2)
    spark(16.16, 0.27, 0.06)
    sweep(16.72, 0.55, 192, 975, 0.129, -0.21)
    swish(16.73, 0.54, 0.045, 205, 1070, -0.21)
    click(21.2, 0.09, 0.23)
    snap(650 / FPS, 0.74, 0.4)
    metal(21.8, 0.84, 0.39)
    pop(21.83, 0.263, 0.3)
    for j in range(15):
        at = 21.83 + j * 0.039 + rng.uniform(0, 0.025)
        glass(at, 0.2, rng.uniform(-0.75, 0.75))
    for a in (675, 696, 717):
        burst(a / FPS, 0.095, 87, 480, 0.073, -0.2)
    return [screen(f) for f in HITS + PASS + [360, 458, 654]]
