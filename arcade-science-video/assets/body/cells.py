from console import *

@lru_cache(None)
def area(k):
    im=canvas(INK)
    a,b=[('471331','a02b44'),('311f62','53488e'),('401745','ab3e62'),('0b3853','08787f'),('171336','504483')][k]
    grad('100f2c',a,0,140)
    grad(a,b,140,320)
    grad(b,a,320,360)
    rng=random.Random(34)
    for j in range(62):
        x=rng.randrange(271); y=rng.randrange(130,343)
        if j%3==0: ring(x,y,rng.randint(5,24),a)
        else:star(x,y,1,b)
    if k in (1,3):
        for x in range(-12,305,24):
            y=137+9*sin(x*.067)
            for r,c in [(17,a),(15,b),(10,a)]:oval(c,x,y,r,r*.66)
    return im

def space(k,t):
    im=canvas(area(k))
    for i in range(33):
        x=(i*71+t*.23)%279
        y=134+(i*17-t*.38)%208
        c=['e77c7b','9488c2','ec7b8b','69b1bc','afa4d8'][k]
        line(c,1,x,y,x+1,y+1)
    return im

def red(x,y,r,f=0,face=False):
    for size,c,v in [(1,INK,0),(.94,'920e38',0),(.86,'e82740',-2),(.78,'ff4c4c',-3),(.56,'ff6957',-3),(.48,'bb1a3d',-2),(.36,'e93340',-1)]:
        oval(c,x,y+v*r/24,r*size,r*size*.72)
    line('ffb687',max(1,int(r/10)),x-r*.66,y-r*.37,x-r*.4,y-r*.55,x-r*.13,y-r*.58)
    if face:eyes(x,y+2,f)

def wall(y,flip,start,end,t):
    if start>=end:return
    rect('440e32',start,y-11,end,y+11)
    rect('d43857',start,y-9,end,y+9)
    for i in range(round(start)+1,round(end)-3,21):
        endx=min(i+19,end)
        rect('ff7470',i,y-8,endx,y+8)
        rect('af2a51',i,y+1,endx,y+5)
        if endx-i>=11:oval('873061',(i+endx)/2,y+1,5,3)
    line('ffb397',2,start,y+flip*8,end,y+flip*8)

def plate(x,y,f,sticky=False):
    if sticky:
        for j in range(6):
            a=j*pi/3+f*.05
            line(YELLOW,3,x,y,x+cos(a)*11,y+sin(a)*11)
    for r,c in [(9,INK),(7,'fe9f25'),(6,YELLOW)]:
        oval(c,x,y,r,r*.9)
    line(WHITE,2,x-4,y-3,x-1,y-5,x+3,y-4)
    for a in (-3,3):rect(INK,x+a,y-1,x+a+1,y+1)

def clot(t):
    im=space(0,t)
    v=ease(t,60,115)
    top=151+int(v*20); bottom=293-int(v*16)
    gap=44-round(v*12)
    a,b=135-gap,135+gap
    wall(top,1,-1,272,t)
    wall(bottom,-1,-1,a,t);wall(bottom,-1,b,272,t)
    for x in [a,b]:
        line('fe8669',4,x,bottom-8,x+4,bottom,x-2,bottom+6)
    # Cells move along a patent vessel, some escape before the plug seals.
    for j in range(8):
        x=(j*83+3.45*t-1.8*max(0,t-60))%338-32
        y=top+32+((j*31)%68)/68*(bottom-top-82)+5*sin(t*.07+j)
        red(x,y,13+j%3*3,t)
    for n in range(10):
        start=n*17+max(0,n-4)*9-23
        u=(t-start)/38
        if 0<=u<=1:
            x=135-61*(1-clamp(u*2.1))+(n%3-1)*15
            y=mix(223,374,u)
            red(x,y,10+n%3*2)
    if t<144:
        for z in (a,b):arrow(z,bottom+17+3*sin(t*.3),-pi/2,YELLOW)
        if t<60:tag('破口！',135,320,YELLOW)
        else:
            for x in (32,236):
                arrow(x,top-13,pi/2,ICE)
                arrow(x,bottom+14,-pi/2,ICE)
    targets=[(-29,0),(29,1),(-15,-3),(15,-3),(0,1),(-23,-14),(24,-14),(0,-14),(-10,9),(10,10)]
    for n,(dx,dy) in enumerate(targets):
        start=141+n*7
        if t<start:continue
        u=ease(t,start,start+26)
        x=mix(-16 if n%2==0 else 282,135+dx,u)
        y=mix(204,bottom+dy,u)-16*sin(pi*u)
        plate(x,y,t,u>.93)
        burst(im,x,y,t-start-26,YELLOW,6)
    if 144<=t<228:tag('血小板',135,316,YELLOW)
    if t>=228:
        for i in range(12):
            u=ease(t,228+4*i,249+4*i)
            if u==0:continue
            x=88+(i%6)*13
            if i<6:x+=24
            x2=x+(24 if i>=6 else -24)
            line('823c44',3,x,bottom-24,mix(x,x2,u),bottom-24+44*u)
            line('fff5ce',1,x,bottom-24,mix(x,x2,u),bottom-24+44*u)
        if t<312:tag('纤维蛋白网',135,320,WHITE)
        else:
            tag('止血成功',135,317,MINT)
            burst(im,135,bottom,t-312,MINT)
    return im

def germ(x,y,r,f):
    for j in range(10):
        a=j*.628+f*.03
        xx=x+r*1.3*cos(a); yy=y+r*sin(a)
        line(INK,4,x,y,xx,yy)
        line(MINT,2,x,y,xx,yy)
        oval('b8ff76',xx,yy,2)
    for z,c in [(1,INK),(.86,'20ad76'),(.72,'87f04a')]:
        oval(c,x,y,r*z*1.14,r*.85*z)
    line('e0ff88',2,x-r*.68,y-3,x-r*.48,y-7,x-r*.28,y-8)
    if r>10: eyes(x,y,f,1)

def white(im,x,y,t):
    # Keep one continuous membrane while the two lobes curl around the bacterium.
    v=ease(t,228,297)
    for z,c in [(3,INK),(0,'a4dbf8'),(-4,'ecffff')]:
        oval(c,x,y,39+z,39+z)
        for s in (-1,1):
            pts=[(x+15,y+s*21)]
            for i in range(1,18):
                u=i/17*v
                pts.append((x+20+75*u-14*u**4,y+s*(21+10*sin(u*pi)-21*u**6)))
            p.d.line([(int(a),int(b)) for a,b in pts],fill='#'+c,width=22+2*z,joint='curve')
            oval(c,*pts[-1],11+z)
        if v>.98:oval(c,x+55,y,27+z,31+z)
    for j in range(9):
        a=j*.698+t*.014
        oval('b3e9f0',x+cos(a)*30,y+sin(a)*30,3)
    for j in range(3):
        a=2.1+j*.84
        xx=x+cos(a)*17; yy=y+sin(a)*18
        oval('564b96',xx,yy,10);oval('8d7ce0',xx-1,yy-2,8)
        oval(VIOLET,xx-3,yy-5,3)
    eyes(x+9,y,t,2 if t>=312 else 0)

def chase(t):
    im=space(1,t)
    a=ease(t,144,225); b=ease(t,228,293)
    x=48+53*a+6*sin(t*.06)*(1-a)
    y=238+12*sin(t*.065)*(1-a)
    gx=196-40*b+18*sin(t*.09)*(1-a)
    gy=224+14*a+22*sin(t*.079)*(1-a)
    if t<228:
        for n in range(13):
            u=((n*10+t)%125)/125
            xx=mix(gx,x+36,u); yy=mix(gy,y,u)+11*sin(n*45+u*3)
            oval('7bfbe3',xx,yy,max(1,3-u*2.6))
        tag('细菌',gx,gy-39,MINT)
        if t>=60:
            rr=24+round(6*(1-ease(t,60,70))+2*sin(t*.19))
            for i in [-1,1]:
                for j in [-1,1]:
                    a,b=gx+i*rr,gy+j*rr
                    line(YELLOW,2,a-i*7,b,a,b,a,b-j*7)
    white(im,x,y,t)
    if t>=294:
        ring(gx,gy,22,'3896bc',2)
        oval('a8f5eb',gx,gy,20)
    if t<353:
        germ(gx,gy,16-13*ease(t,312,353),t)
    if 312<=t<372:
        for i in range(9):
            a=i*2.4+t*.1
            q=17-((t+i*9)%20)*.76
            oval('fda842',gx+q*cos(a),gy+q*sin(a),2)
    burst(im,gx,gy,t-353,YELLOW)
    if t<144:tag('白细胞',x+8,y+56,WHITE)
    elif t<228:tag('追踪中',x,y+59,YELLOW)
    elif t<312:tag('包围中',135,305,YELLOW)
    else:tag('分解中' if t<353 else '目标清除',135,305,ICE)
    return im

def oxygen(x,y,r=7):
    for s in (-1,1):
        for n,c in [(r,INK),(r-1,'1c9dcc'),(r-3,ICE)]:
            oval(c,x+s*r*.61,y,n)
        oval(WHITE,x+s*r*.61-1,y-2,1)

def carry(t):
    im=space(2,t)
    u=ease(t,151,238)
    # Alveolar pocket and muscle fibres slide by as the camera follows the cell.
    for i in range(5):
        x=32+i*54-u*310
        for r,c in [(47,'671a4b'),(44,'ec8090'),(38,'ffbfae'),(35,'944678')]:
            oval(c,x,129,r,45-r*.06+(.7*r-29))
    im.paste(area(2).crop((0,0,270,119)),(0,0))
    wall(184,1,-1,271,t);wall(291,-1,-1,271,t)
    for j in range(4):
        x=round(300-316*u)
        y=302+j*14
        rect('6d193c',x,y,x+312,y+13)
        rect('ff7968',x,y+2,x+312,y+11)
        for q in range(x,275,12):
            line('c03654',3,q,y+3,q+4,y+10)
    for j in range(3):
        red((j*125+2*t-u*270)%411-62,253+j*6,15)
    x=82+64*ease(t,0,112)+11*sin(t*.05)
    y=235+6*sin(t*.09)
    red(x,y,39,t,True)
    for i in range(4):
        a=i*pi*.5+.5+t*.032
        endx=x+32*cos(a); endy=y+22*sin(a)
        q=ease(t,56+i*12,98+i*12)
        v=ease(t,228+i*12,282+i*12)
        ox=mix(mix(42+i*55,endx,q),60+i*50,v)
        oy=mix(mix(143+6*sin(t*.09+i),endy,q),325,v)
        if t<282+i*12:
            oxygen(ox,oy)
        burst(im,endx,endy,t-98-i*12,ICE,6)
        burst(im,60+i*50,325,t-282-i*12,YELLOW,8)
    if t<60:tag('氧气',135,130,ICE)
    elif t<144: tag('肺泡',135,135,WHITE)
    if t<144:tag('红细胞',135,321,YELLOW)
    elif t<228:
        for j in range(3):arrow(202+15*j+3*sin(t*.24),225,0,ICE)
        tag('运氧中',135,321,ICE)
    else:
        tag('肌肉细胞',135,327,WHITE)
        if t<312:
            for x in (21,249):arrow(x,284,pi/2,YELLOW)
    if t>=312:
        for j in range(4):
            x=[27,65,204,242][j]; y=321+4*sin(t*.14+j)
            glow(im,x,y,16,YELLOW,.38)
            poly(YELLOW,x-3,y-12,x+6,y-12,x,y-2,x+7,y-3,x-5,y+12,x-2,y+2,x-9,y+2)
    return im
