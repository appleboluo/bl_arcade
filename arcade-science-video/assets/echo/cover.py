from movie import *

def save(path):
    im = scenery(1,0,36)
    platform(0,275,1,1)
    gate(im,210,36,55,False)
    hero(im,56,298,48,'jump')
    for x in (93,135,177):
        pulse(im,x,246,1,ICE)
    title('听到回声','怎么知道墙有多远？')
    counter('回声测距')
    hud(0,1,3,0)
    joystick(0,0,1,0,'发声')
    finish(overlay(im,135,240,1)).save(path)
