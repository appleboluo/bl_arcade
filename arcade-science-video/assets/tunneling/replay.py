"""Replay the successful dash through the in-game scanner."""
from hero import *

K = 5.12317  # 1 eV electron, rectangular barrier height 2 eV, widths in nm.


def transmission(d):
    return float(1 / np.cosh(K * d) ** 2)


def banner(top, bottom, color=YELLOW):
    for i, (s, c) in enumerate(((top, WHITE), (bottom, color))):
        size = min(20 + 3*i, 237 // len(s))
        assert font(size, False).getlength(s) < 245
        label(s, 135, 71 + 35*i, size, c, edge=2)


def battery(x, y, cells, c):
    bevel(x-24, y-8, x+22, y+8, '151033', 'c0c0da', 3)
    rect('dfe8fa', x+22, y-3, x+24, y+3)
    for i in range(2):
        a = x-19+19*i
        rect(c if cells>i else '48415a', a, y-3, a+16, y+3)
        if cells > i:
            line(WHITE, 1, a, y-3, a+16, y-3)


def trace(im, t, l, r, width, y, h, begin, end):
    # Display a schematic incident wave and the decaying magnitude in the barrier.
    # Its exit amplitude is sqrt(T). The scanner reveals the drawing, not a trajectory.
    if end <= begin:
        return
    a = sqrt(transmission(width))
    xx = np.arange(begin, end+1)
    u = np.clip((xx-l)/(r-l),0,1)
    env = h*a**u
    phase = (np.minimum(0, xx-l)+np.maximum(0, xx-r))*0.141 - t*0.19
    amp = env*np.cos(phase)
    if r - l == 45:
        band = im.copy()
        brush = ImageDraw.Draw(band)
        brush.polygon(list(zip(xx.tolist(), (y-env).astype(int).tolist()))+
                      list(zip(xx.tolist(), (y+env).astype(int).tolist()))[::-1], fill='#10ccdc')
        im.paste(Image.blend(im,band,.17))
    for i in range(len(xx)):
        x = int(xx[i])
        v = round(env[i])
        if x%4==0:
            for side in (-1,1):
                oval('54bebf',x,y+side*v,1)
    pts = list(zip(xx.tolist(),np.rint(y-amp).astype(int).tolist()))
    for w,c in [(6,'14325b'),(4,'0299ba'),(2,ICE)]:
        p.d.line(pts, fill='#'+c, width=w)
    for x,yy in pts[::9]:
        glow(im,x,yy,6,'1adbcf',0.33)
    if end < 233:
        x,yy = pts[-1]
        glow(im,x,yy,10,ICE,0.5)
        oval(WHITE,x,yy,2)


def arrow(x, y, c):
    for i in [-6, 0, 6]:
        line(c, 2, x - 4, y + i, x, y + i + 4, x + 4, y + i)


def scanner(t):
    im = scenery(1, 0, t+120)
    im = canvas(Image.blend(im,Image.new('RGB',im.size,'#0c1237'),.66))
    platform(-1,271,1,41)
    for x in range(7,267,13):
        line('28335a',1,x,131,x,298)
    for y in range(132,300,13):
        line('28335a',1,6,y,264,y)
    gate(im,113,45,t,False,'mad' if t<152 else 'shock')
    for x in (9,260):
        d = 1 if x==9 else -1
        line(ICE,2,x,147,x,133,x+d*12,133)
        line(ICE,2,x,284,x,298,x+d*12,298)
    if t < 152:
        label('势垒',135,148,14,YELLOW)
    if t<60:
        banner('电子也有波的性质','波越强，越可能测到它',ICE)
    elif t<120:
        banner('波能伸进墙里','越往里，波就越弱')
    else:
        banner('墙那头仍有波','就有机会测到电子',ICE)
    # The scanning visor is revealed by the B button. A detector on the right clicks.
    ready = t>=152
    for x in (203,243):
        s = 1 if x==203 else -1
        color = YELLOW if ready else '83a0bf'
        for y, k in [(210,1),(281,-1)]:
            line(color,2,x+9*s,y,x,y,x,y+9*k)
    if not ready:
        y = 213 + (t*2)%66
        line('4773a2',1,205,y,241,y)
    if t < 18:
        hero(im,43,295,t,'dash')
        glow(im,43,273,24,ICE,t/27)
    if t<152:
        end=round(np.interp(t,[0,18,50,60,106,114,141],[24,50,112,113,158,158,233]))
        trace(im,t,113,158,.3,249,35,16,end)
        if 60<=t<120:
            x = min(158,end)
            line('ffce58',1,x,210,x,291)
            poly(YELLOW,x-4,211,x+4,211,x,217)
        if t>=120:
            arrow(190,199+round(2*sin(t*.32)),YELLOW)
    else:
        hero(im,224,277,t,'win')
        coinburst(im,224,254,t-152,ICE,1.4)
        label('发现电子！',219,185,14,YELLOW)
    bevel(13,315,256,350,'101932','567d99',5)
    poly(ICE,24,333,31,327,31,339)
    poly(ICE,31,333,38,327,38,339)
    label('穿墙回放',79,332,15,WHITE)
    for j in range(20):
        x=126+6*j
        rect(ICE if j*192<=t*20 else '314868',x,327,x+3,338)
    return im
