"""Echo-ranging arcade. Level inputs are idealized, static air and a flat reflector."""
from hero import *

frames = 720
LENGTH = frames / FPS
SPEED = 340
SHOTS = [(48,30),(396,24)]
GEMS = [549,558,567,576,585,594,603,612,621,630]

def distance(span):
    return round(SPEED*span/FPS/2)

def selfcheck():
    assert [distance(b) for _,b in SHOTS] == [170,136]
    return [48,78,120,396,420,528,654]+GEMS

def title(top, bottom, c=YELLOW):
    for i,s in enumerate([top,bottom]):
        size = min(19+3*i, 237//len(s))
        assert font(size,False).getlength(s)<=245
        label(s,135,72+i*35,size,c if i else WHITE,edge=2)

def pulse(im, x, y, sign, color):
    glow(im,x,y,18,color,.33)
    for k in range(3):
        u=x+sign*k*6
        r=9+5*k
        line(NAVY,5,u-sign*6,y-r,u,y-4,u,y+4,u-sign*6,y+r)
        line(color,2,u-sign*6,y-r,u,y-4,u,y+4,u-sign*6,y+r)

def counter(s,c=ICE):
    bevel(18,314,252,352,'161437','827599')
    label(s,135,333,16,c)

def frame(f):
    second = f>=384
    replay = 192<=f<384
    t,span = SHOTS[int(second)]
    d = distance(span)
    wall = 222 if not second else 190
    stage = 1+int(second)
    run = min(425,max(0,(f-540)*4))
    im = scenery(stage,run,f)
    platform(-run,750-run,stage,stage)
    earned = sum(i<=f for i in GEMS)
    if f<540:
        if f>=528:
            wall += (f-528)*10
        if wall<270:
            gate(im,wall,29,f,second,'laugh' if 120<=f<192 else 'mad')
        x = min(45,-14+f*3)
        if 120<=f<145:
            x -= round(21*sin((f-120)*pi/25))
        y = FLOOR - round(29*sin((f-120)*pi/25)) if 120<=f<145 else FLOOR
        hero(im,x,y,f,'hurt' if 120<=f<145 else 'dash' if t<=f<t+8 else 'run')
        if replay:
            u = clamp((f-204)/120)
            for k,c in [(0,ICE),(1,YELLOW)]:
                v = clamp(2*u-k)
                y0 = 205+37*k
                a,b = (62,wall-6) if not k else (wall-6,62)
                for px in range(62,wall-5,6):
                    line('7b71a3',1,px,y0,px+2,y0)
                x0 = round(mix(a,b,v))
                if v>0:
                    line(c,3,a,y0,x0,y0)
                    s = 1 if k==0 else -1
                    poly(c,x0+s*4,y0,x0-s*5,y0-6,x0-s*5,y0+6)
                    label(('去' if not k else '回')+f' {round(v*d)} 米',138,y0-15,14,c)
                    if v<1:
                        pulse(im,x0,y0,s,c)
            counter("慢放回看   "+str(round(2*u*d))+" 米")
        elif f<528:
            k=f-t
            if 0<=k<=span:
                u=k/span
                pulse(im,65+(wall-72)*(1-abs(2*u-1)),246,1 if u<.5 else -1,ICE if u<.5 else YELLOW)
            for at,xx,c in [(t,60,ICE),(t+span//2,wall,YELLOW),(t+span,60,YELLOW)]:
                coinburst(im,xx,246,f-at,c,.75)
            count = min(span,max(0,k))/FPS
            counter('回声计时   %.2f 秒'%count)
    else:
        for j,a in enumerate(GEMS):
            gx=57+(a-540)*4-run
            gy=270-round(38*sin(j*pi/9))
            if f<a:
                gem(gx,gy,7,f)
            else:
                coinburst(im,gx,gy,f-a,YELLOW)
        jump = 38*sin(pi*clamp((f-549)/81))
        if f>=654:
            jump=41*abs(sin((f-654)*pi/23))
        hero(im,57+min(63,max(0,(f-646)*4)),FLOOR-round(jump),f,'win' if f>=654 else 'jump' if jump>0 else 'run')
        counter('连击 × '+str(earned) if f<654 else '通关奖励  +2000', ICE if f<654 else YELLOW)
        for j in range(24):
            if f>=654:
                star((j*83+f)%270,137+((j*47+f*2)%152),2,[YELLOW,PINK,ICE][j%3])
    if f<48:
        title('看不出墙有多远？','按 A 发声！')
    elif f<78:
        title('声波出发！','等它弹回来',ICE)
    elif f<120:
        title('回声正好用了 1 秒','墙在 340 米外？')
    elif f<192:
        title('答错，扣一颗心！','怎么多算了一倍？',PINK)
        if f<145:
            label('−1',66,182,24,PINK)
    elif f<264:
        title('这关声速每秒 340 米','声音先跑到墙边',ICE)
    elif f<330:
        title('碰到墙又反弹回来','1 秒跑了个来回')
    elif f<384:
        title('单程只有一半','340 ÷ 2 = 170 米',ICE)
    elif f<450:
        title('第二关，声速不变','这次回声用时 0.8 秒' if f>=420 else '再测一次！')
    elif f<528:
        title('0.8 秒跑了 272 米','墙有多远？')
        for j,n in enumerate((272,136)):
            cx=75+120*j
            color=YELLOW if j==int(f>=504) else '978ab3'
            bevel(cx-54,169,cx+54,233,'151733',color)
            label(f'{n} 米',cx,201,20,color)
    elif f<588:
        title('选对了，开门！','272 ÷ 2 = 136 米',ICE)
    elif f<654:
        title('声速乘以往返时间','得到来回的总路程')
    else:
        title('回声测距通关！','单程距离要除以 2',ICE)
    hud(f,stage,3-int(f>=120),earned*100+2000*int(f>=654))
    joystick(f,1 if f>=504 or f<20 else -1 if 450<=f<504 else 0,
             int(any(a<=f<a+7 for a in [48,120,396,528])),int(549<=f<556), '发声' if f<450 and not 78<=f<192 else '确认')
    return overlay(im,135,240,1)
