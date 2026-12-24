from movie import FPS, SHOTS, GEMS

def cues(rng, zoom, snap, swish, beam, glass, click, spark, pop, sweep, burst, collect, metal):
    for start, span in SHOTS:
        a=start/FPS
        b=(start+span)/FPS
        snap(a,.8)
        sweep(a,.17,1290,360,.23,-.4)
        metal((a+b)/2,.6,.65)
        sweep(b,.17,1290,360,.15,-.4)
        pop(b,.2,-.4)
    metal(4,1.1,.15)
    sweep(4,.38,695,70,.17,-.2,True)
    for i in (192,384,450,528,654):
        zoom(i/FPS,.23)
    for i in (204,264,324,450,504,528):
        snap(i/FPS,1)
        glass(i/FPS,.21,.25)
    swish(6.8,2,.03,160,1430,.3)
    swish(8.8,2,.03,160,1430,-.3)
    spark(17.6,.45,.4)
    sweep(18.3,.23,230,1130,.18,-.25,True)
    for i in GEMS:
        collect(i/FPS,.09)
    pop(21.8,.28)
    for i in range(14):
        glass(21.8+i*.04,.19,rng.uniform(-.8,.8))
    return [48,78,120,264,324,396,420,528,654]
