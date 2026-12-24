"""Five 14.4-second arcade shorts. The only time unit here is a frame at 30 fps."""
from cells import *
frames=432
LENGTH=frames/FPS

def dust(x,y,n,t):
    r=9+n%3
    for i in range(8):
        a=i*pi/4+t*.018
        oval(INK,x+.68*r*cos(a),y+.68*r*sin(a),5)
        oval('956645',x+.64*r*cos(a),y+.64*r*sin(a),4)
    oval('cc8f4a',x,y,r-2)
    eyes(x,y,t,1)

def sweep(t):
    im=space(3,t)
    off=round(2.4*max(0,t-228))
    # A longitudinal view, throat to the right.
    for i in range(-1,14):
        x=i*23
        for q,c in [(13,INK),(11,'217e9d'),(9,'5fc7c2')]:
            oval(c,x,329,q,36)
        oval('16698c',x,331,6,13)
        line('acf3e2',2,x+6,320,x+5,312)
    for j in range(-5,52):
        x=6*j
        phase=t*(.14 if t<228 else .24)-j*.48
        a=sin(phase)
        b=cos(phase)
        for w,c in [(5,'0e4d6f'),(3,'4ee6c8'),(1,'acfff0')]:
            line(c,w,x,306,x+3*a,287,x+9*a,271+3*b,x+14*a,258+3*b)
    for i in range(-1,274,2):
        y=234+3*sin((i-off)*.071+t*.06)
        line('158e88',3,i,y,i,259)
        line('4adfb5',3,i,y,i,251)
        line('c1ffca',3,i,y,i,y+2)
    for i in range(18):
        oval('b9ffd8',(16*i+off)%280,240+i*17%12,1+i%2)
    for i in range(4):
        x=26+62*i
        v=ease(t,i*12,74+i*13)
        y=mix(132+18*sin(i*31+t*.05),239,v)
        if v<1:x+=13*sin(t*.12+i)
        dust(x+off,y+3*sin(x*.071+t*.06),i,t)
        burst(im,x,y,t-(74+i*13),MINT,7)
    if t<60:
        tag('灰尘',135,205,YELLOW)
    elif t<144:
        tag('黏液',135,193,MINT);arrow(135,217,pi/2,MINT)
    elif t<228:
        bevel(88,302,181,338,'133152','61f0db')
        tag('纤毛',135,319,ICE)
        arrow(135,288,-pi/2,YELLOW)
    else:
        tag('咽喉方向',189,168,YELLOW)
        for j in range(6):
            arrow(67+28*j+(t%12),204,0,YELLOW if j%3 else WHITE)
        if t>=312: tag('继续清扫',134,320,WHITE)
    return im

def pupil(t):
    im=space(4,t)
    bright=ease(t,60,78)-ease(t,228,246)
    r=round(31+9*ease(t,0,43)-25*ease(t,96,178)+25*ease(t,241,298))
    x,y=135,232
    if bright>0:glow(im,135,211,135,'ffa95a',bright*.30)
    for j in range(18):
        a=j*pi/9
        u=104+5*sin(t*.18+2*j)
        if sin(a)<-.77 or sin(a)>.77: continue
        line('ffc871' if bright>.5 else '967cdc',2,x+u*cos(a),y+u*sin(a),x+(u+12)*cos(a),y+(u+12)*sin(a))
    # Lids, sclera, coloured iris and a contracting pupil.
    for h,c in [(80,INK),(76,'bf5476'),(68,'683561'),(65,'98adcd'),(60,'f6fffe')]:
        pts=[]
        for s in (1,-1):
            for i in range(-108,109,3):
                dx=i*s; dy=round(s*h*(1-(i/108)**2)**.86)
                pts.extend([x+dx,y+dy])
        poly(c,*pts)
    for rad,c in [(61,INK),(58,'116898'),(54,'36b6d1'),(49,'2493ac'),(45,'39dbcd')]:
        oval(c,x,y,rad)
    for i in range(112):
        a=i*pi/56
        m=54-i*43%9
        line(('57fcdf','158bad','4989c1','29c0bb')[i%4],1+i%2,x+(r+1)*cos(a),y+(r+1)*sin(a),x+m*cos(a),y+m*sin(a))
    for rad,c in [(r+3,'7bfff2'),(r+1,'154764'),(r,'130f31'),(r-3,'0b0a21')]:
        oval(c,x,y,rad)
    oval(WHITE,117,206,8); oval(WHITE,129,201,3)
    oval('ade2fc',157,254,4)
    if t<60 or t>=228:
        oval(YELLOW,32,149,13);oval('413560',37,145,12)
        star(47,136,4)
        tag('暗处',77,148,WHITE)
    else:
        oval(YELLOW,32,149,9)
        for j in range(8):
            a=j*pi/4
            line(YELLOW,2,32+12*cos(a),149+12*sin(a),32+17*cos(a),149+17*sin(a))
        tag('亮处',77,148,YELLOW)
    if 312<=t<372:
        ring(135,y,56,YELLOW,3); tag('虹膜',135,324,YELLOW);arrow(135,298,-pi/2,YELLOW)
    elif t<144:
        tag('瞳孔',135,323,ICE)
        line(INK,3,135,305,135,239+r//2)
        line(YELLOW,1,135,305,135,239+r//2)
        arrow(135,237+r//2,-pi/2,YELLOW)
    else:
        for s in (-1,1):
            arrow(135+s*(r+13),y,0 if (s>0)==(t>=228) else pi,YELLOW)
        tag('进光减少' if t<228 else '进光增加',135,324,YELLOW)
    return im

SCENES=[clot,chase,carry,sweep,pupil]
def frame(t,k):
    im=SCENES[k](t)
    # Tighter view for the key action, keeping the HUD at a fixed scale.
    if k in (0,1,3) and 144<=t<372:
        scale=(1.28 if k==1 else 1.16) if t<228 else (1.32 if k==1 else 1.14)
        if t>=312: scale=1.08
        h=232/scale
        u=min(352-h,max(120,(246 if k!=0 else 254)-h/2))
        w=270/scale
        box=(135-w/2,u,135+w/2,u+h)
        im.paste(im.resize((270,232),Image.Resampling.NEAREST,box),(0,120))
    return interface(im,k,t)

def selfcheck():
    assert len(SCENES)==len(NAMES)==len(SAY)==len(KEYS)==5
    assert all(len(s)==len(CUTS) for s in SAY)
    return CUTS
