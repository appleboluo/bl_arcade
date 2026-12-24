from movie import *

def save(path):
    im = scenery(1, 0, 14)
    platform(-6, 96, 1, 1)
    platform(147, 285, 1, 2)
    gate(im, 179, 45, 60, True)
    for x, y in [(44, 173), (83, 155), (123, 165), (154, 193)]:
        glow(im, x, y, 10, "ec8522", 0.47)
        gem(x, y, 9)
    for x, y in [(31, 215), (165, 240), (236, 145), (87, 282)]:
        star(x, y, 4)
    for i in range(7):
        line(ICE if i%2 else WHITE, 1, 0, 216 + i*7, 27+4*i, 216+i*7)
    bg = canvas("010203")
    hero(bg, 62, 88, 6, "jump")
    sprite = bg.crop((20, 32, 85, 94)).resize((130,124), Image.Resampling.NEAREST)
    mask = Image.fromarray(np.any(np.asarray(sprite) != (1,2,3), axis=2))
    im = canvas(im)
    im.paste(sprite, (23, 162), mask)
    label("能量不够", 135, 72, 24, WHITE, edge=2)
    label("怎么穿墙？", 135, 111, 33, YELLOW, edge=2)
    trace(im, 19, 179, 224, .3, 258, 23, 131, 263)
    label("量子隧穿", 135, 334, 22, ICE, edge=2)
    hud(12, 1, 3, 0)
    joystick(12, 1, 1, 0)
    finish(overlay(im, 135, 240, 1)).save(path)
