"""Only nonmusical cues for collisions, pickups, the scanner and the UI."""
from movie import FPS,CUTS
def cues(k,rng,zoom,snap,swish,beam,glass,click,spark,pop,sweep,burst,collect,metal):
    snap(0,.7)
    sweep(.015,.165,370,1280,.125,-.06,True)
    for f in CUTS[1:]:
        a=f/FPS
        zoom(a,.17,.68)
        click(a,.145,.13)
        if f<312:
            sweep(a,.13,580,1870,.103,.15,True)
    if k==0:
        for f in (9,30,48,79,103,133):
            pop(f/FPS,.18,.01)
        swish(2,.77,.035,194,1304)
        for j in range(10):
            glass((167+7*j)/FPS,.17,.22 if j%2 else -.22)
        for j in range(6):
            snap((238+8*j)/FPS,.51,-.28+.1*j)
        spark(9.97,.36,.12)
    if k==1:
        beam(.26,.21,.086,.38)
        for f in (38,72,117,161,193):
            pop(f/FPS,.14,.28)
        for f in (155,179,204,239,264):
            swish(f/FPS,.4,.048,135,1900,.2)
        snap(9.79,.91)
        pop(9.84,.25,.2)
        for j in range(8):glass(10.55+j*.13,.11,rng.uniform(-.23,.29))
        spark(11.45,.39,.1)
    if k==2:
        swish(.09,1.57,.026,380,3300)
        for j in range(4):
            collect((98+12*j)/FPS,-.45+.3*j)
            glass((282+12*j)/FPS,.205,-.45+.3*j)
        swish(5.1,1.16,.052,170,1670,.32)
        spark(10.32,.52,.02)
    if k==3:
        swish(.06,.89,.037,360,2400)
        for j in range(4):pop((74+j*13)/FPS,.22,-.5+.31*j)
        for f in (151,174,201,224,242,260,278,296,314,332):
            swish(f/FPS,.27,.041,580,3140,.15)
        collect(11.24,.45)
    if k==4:
        for f in (60,228):
            snap(f/FPS,.84,.32)
            click(f/FPS+.064,.212,.22)
        for f in (17,104,246):
            swish(f/FPS,.52,.046,145,1700)
        beam(10.52,.32,.082,.05)
    pop(10.4,.19,.19)
    zoom(12.4,.18,.86)
    for j in range(3): collect(12.4+j*.2,-.28+.28*j)
    spark(12.87,.31,.2)
    return CUTS
