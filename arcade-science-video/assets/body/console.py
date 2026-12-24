"""A pocket arcade with a red-haired field researcher and three skill keys."""
from world import *

INK="0d0b25"
CORAL="ff785f"
MINT="61ffc0"
AQUA="6decff"
VIOLET="c09eff"
TINT=[YELLOW,MINT,AQUA,"a3ff7e",YELLOW]
NAMES=['血管止血','白细胞追击','红细胞送氧','气道清灰','瞳孔调光']
KEYS=[('收缩','聚集','结网'),('锁定','追踪','吞噬'),('接氧','运送','卸氧'),('拦截','摆动','送走'),('变亮','缩小','放大')]
SAY=[
[('血管破了个小口','谁来堵住它？'),('受伤的血管收缩','流出的血少了'),('血小板黏在破口','越聚越多'),('纤维蛋白织成网','加固血小板团'),('血块堵住破口','血止住了！'),('血小板先堵','纤维蛋白加固')],
[('细菌闯进组织','谁能抓住它？'),('这种白细胞叫','中性粒细胞'),('它沿着化学信号','追上细菌'),('伸出“伪足”','把细菌包进去'),('细胞里的酶','帮忙分解细菌'),('这样吞掉细菌','叫作吞噬作用')],
[('你吸进的氧气','谁送去肌肉？'),('氧气从肺泡','进入血液'),('红细胞里的血红蛋白','带上氧气出发！'),('到了缺氧的肌肉','血红蛋白放开氧气'),('氧气进入肌肉细胞','帮它们释放能量'),('红细胞运氧','靠的是血红蛋白')],
[('吸进气管的灰尘','怎么清出去？'),('气道表面的黏液','先把灰尘黏住'),('黏液下面的“小刷子”','叫作纤毛'),('纤毛一起摆动','把黏液推向咽喉'),('灰尘到了咽喉','可被咽下或咳出'),('黏液负责黏','纤毛负责送')],
[('进了小黑屋','瞳孔怎么变大了？'),('开灯！看中间','黑色的孔就是瞳孔'),('光变强，瞳孔缩小','让光少进一点'),('灯一关，瞳孔放大','让更多光进来'),('谁在控制大小？','虹膜里的肌肉'),('遇亮缩小，遇暗放大','瞳孔调节进光量')]]
CUTS=[0,60,144,228,312,372]

def ring(x,y,r,c,w=1):
    p.d.ellipse((round(x-r),round(y-r),round(x+r),round(y+r)),outline='#'+c,width=w)

def burst(im,x,y,t,c,n=12):
    if 0<=t<18:
        u=t/18
        for i in range(n):
            a=i*2.4; r=(1-(1-u)**2)*(22+12*sin(i*7))
            xx=x+cos(a)*r; yy=y+sin(a)*r+6*u*u
            line(c if i%3 else WHITE,2 if t<9 else 1,xx,yy,xx+(1-u)*6*cos(a),yy+(1-u)*6*sin(a))
        if t<7: glow(im,x,y,18,c,.45*(1-t/7))

def tag(s,x,y,c=WHITE):
    label(s,x,y,min(15,230//len(s)),c,edge=1)

def arrow(x,y,angle,c):
    u,v=cos(angle),sin(angle)
    for w,col in [(5,INK),(3,c)]:
        line(col,w,x-u*6-v*5,y-v*6+u*5,x,y,x-u*6+v*5,y-v*6-u*5)

def eyes(x,y,f,kind=0):
    for s in (-1,1):
        a=x+5*s
        if kind==2 or f%83<3:
            line(INK,2,a-2,y+1,a,y-1,a+2,y+1)
        else:
            rect(INK,a-1,y-3,a+1,y+2)
            rect(WHITE,a-1,y-3,a,y-2)
            if kind==1:line(INK,2,a-3*s,y-2,a+2*s,y-5)
    line(INK,1,x-2,y+4,x,y+5,x+2,y+4)

def guide(im,t):
    # Original heroine: amber high ponytail, cyan flight goggles, white pilot jacket.
    age=min(t-a for a in CUTS if a<=t)
    v=sin(pi*clamp(age/15))
    x=47+round(3*v)
    y=396+round(1.6*sin(t*pi/12)-v*5)
    oval('0a0a24',x,457,34,5)
    for s in (-1,1):
        a=x+s*9
        line(INK,11,a,y+37,a+s*4,451)
        line('49417b',6,a,y+37,a+s*4,450)
        bevel(a+s*4-7,447,a+s*4+9,457,'197e98',ICE,3)
    for z,c in [(0,INK),(3,'9b3335'),(6,'eb5338'),(9,'ff9d39')]:
        a=x-22; b=y-10
        q=round(3*sin(t*.22))
        poly(c,a+9,b-9+z,a-8,b-14+z,a-22+z,b+1,a-18+z,b+20,a-23+z,b+32+q,a-4,b+22-z,a+2,b+7)
    oval(INK,x-21,y-18,9); oval(ICE,x-21,y-18,6)
    # Coat and satchel
    for r,c in [(0,INK),(3,'88bed7'),(5,'f1fbff')]:
        poly(c,x-17+r,y+14,x+13-r,y+14,x+22-r,y+44-r,x-25+r,y+44-r)
    rect('2a2259',x-6,y+19,x+6,y+42)
    line('f48528',3,x-12,y+22,x+7,y+39)
    bevel(x-21,y+31,x-6,y+45,'df6332',YELLOW,3)
    for r,c in [(25,INK),(22,'af332e'),(20,'fb7535')]:oval(c,x,y-1,r,r)
    for r,c in [(19,INK),(17,'f69b6d'),(15,'ffdfae')]:oval(c,x+4,y+4,r,r-1)
    for s in (-1,1):
        a=x+6+s*8
        if t%85 in (19,20,21) or t>345:
            line(INK,2,a-3,y+5,a,y+2,a+3,y+5)
        else:
            rect(INK,a-2,y,a+2,y+7)
            line('8160cf',2,a-1,y+6,a+1,y+6)
            rect(WHITE,a-2,y,a,y+2)
            line(INK,2,a-2,y,a+3*s,y-1)
        line("ff9473",2,a-1+s*4,y+9,a+1+s*4,y+9)
    line('873349',1,x+4,y+11,x+6,y+12,x+8,y+11)
    poly('b63e34',x-20,y-11,x-13,y+12,x-6,y-3,x+2,y,x+9,y-8,x+20,y-4,x+12,y-18)
    poly('ff7932',x-19,y-12,x-13,y+3,x-7,y-8,x-3,y-3,x+11,y-16)
    for a in (x-8,x+12):
        for r,c in [(11,INK),(9,'ffd046'),(7,'24678f'),(5,'22c4cb')]:
            oval(c,a,y-17,r,r-1)
        line('b0fffa',2,a-4,y-17,a,y-21,a+3,y-21)
    line(INK,8,x-10,y+20,x+14,y+18)
    line(ICE,4,x-10,y+19,x+14,y+17)
    lift=round(11*v+sin(t*.2)*2)
    for w,c in [(13,INK),(9,'d4f4ff')]:
        line(c,w,x+13,y+23,x+23,y+29,x+32,y+18-lift)
    oval(INK,x+32,y+17-lift,6);oval('ffb777',x+32,y+17-lift,4)
    line(INK,5,x+29,y+24-lift,x+39,y-6-lift)
    line(YELLOW,2,x+29,y+24-lift,x+39,y-6-lift)
    star(x+39,y-7-lift,7,YELLOW);glow(im,x+39,y-7-lift,8,YELLOW,.61)

def interface(im,k,t):
    idx=sum(t>=f for f in CUTS)-1
    tint=TINT[k]; age=t-CUTS[idx]
    # Upper status panel
    bevel(8,9,262,39,'1c1839','65529a')
    for i in range(3):heart(23+i*16,23,True)
    txt('人体小队',122,23,14,WHITE)
    txt('LV. 0'+str(k+1),219,23,13,tint,'mm',0,True)
    for n,s in enumerate(SAY[k][idx]):
        size=min(20+2*n+(2 if age<3 else 0),237//len(s))
        label(s,135,67+n*33,size,WHITE if not n else tint,edge=2)
    # Bottom status console
    grad('464073','14112c',353,480)
    line('9486c3',2,0,353,270,353)
    for x in range(0,270,6): line('272346',2,x,358,x+2,358)
    bevel(93,366,261,450,'181532','7366a5',6)
    active=min(2,max(0,idx-1))
    if t<60: top='任务启动'
    elif t<372:top=NAMES[k]
    else: top='任务完成！'
    label(top,177,383,16, tint if t>=372 else WHITE)
    for h,s in enumerate(KEYS[k]):
        x=126+h*51
        c=tint if idx>=1 and h<=active else '72669a'
        lit=idx>0 and h==active and idx<4
        y=406+int(lit and age<6)*3
        bevel(x-23,y,x+23,y+32,'392d5f' if not lit else tint,c if not lit else WHITE,5)
        txt(s,x,y+16,15,INK if lit else c if h<=active and idx else 'd1c9e3')
        if lit:poly(WHITE,x-4,y-7,x+4,y-7,x,y-2)
        if t>=372:star(x,y-5,3,YELLOW)
    guide(im,t)
    if t>=372:
        for j in range(3):
            if t>=372+j*6:
                x=108+j*26
                q=t-372-j*6
                star(x,137,8 if q<5 else 6,YELLOW)
                glow(im,x,137,10,YELLOW,.45)
                burst(im,x,137,q,YELLOW,6)
    for j in range(36):
        x=11+7*j
        rect(tint if t>=j*12 else '463b6e',x,465,x+4,468)
    if 372<=t<432:
        for i in range(21):
            x=(i*43+t)%275
            y=126+((i*71+t*2)%219)
            if abs(x-135)>76:star(x,y,2,[tint,PINK,ICE][i%3])
    return overlay(im,135,240,1)
