"""Decode every frame, verify the compilation equals the five shots and inspect transient changes."""
import subprocess,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from render import file, series,checks,tools
import movie

def decode(path,n):
    def read(*args):
        return subprocess.check_output([tools,'-v','error','-xerror','-i',str(path),*args,'-'])
    audio=np.frombuffer(read('-vn','-f','f32le','-ac','2','-ar','48000'),'<f4')
    assert n*3200<=len(audio)<n*3200+4096 and abs(audio).max()<1,'音轨时长或峰值异常'
    rms=np.sqrt(np.mean(audio[:n*3200].reshape(n,-1)**2,axis=1))
    assert all(rms[j+o]>.007 for j in movie.selfcheck() for o in range(0,n,432)),'关键动作缺少声音'
    rgb=np.frombuffer(read('-an','-vf','scale=108:192:flags=area','-pix_fmt','rgb24','-fps_mode','passthrough','-f','rawvideo'),np.uint8).reshape((-1,192,108,3))
    assert len(rgb)==n and (rgb.std((1,2,3))>10).all(), '帧数或画面异常'
    print(path.name,n,'frames, audio peak',round(float(abs(audio).max()),3),flush=True)
    return rgb

def inspect(v):
    def sheet(ids,cols,name):
        im=Image.new('RGB',(cols*108,192*((len(ids)+cols-1)//cols)))
        for i,f in enumerate(ids):
            tile=Image.fromarray(v[f])
            ImageDraw.Draw(tile).text((2,173),str(f),fill='white',stroke_width=1,stroke_fill='black')
            im.paste(tile,(i%cols*108,i//cols*192))
        im.save(checks/name,quality=94)
    sheet([k*432+t for k in range(5) for t in (0,47,90,138,184,219,255,288,326,370,391,431)],12,'review.jpg')
    gray=np.frombuffer(subprocess.check_output([tools,'-v','error','-xerror','-i',str(series),'-an','-vf','scale=64:36:flags=area,format=gray','-fps_mode','passthrough','-f','rawvideo','-']),np.uint8).reshape(len(v),-1).astype(np.int16)
    diff=abs(np.diff(gray,axis=0))
    spike=(diff[:-1]+diff[1:]-abs(gray[2:]-gray[:-2])).mean(1)/2
    flagged=(np.flatnonzero(spike>1.8)+1).tolist()
    ids=sorted({j for i in flagged for j in range(max(i-2,0),min(len(v),i+3))})
    for i in range(0,len(ids),48):sheet(ids[i:i+48],8,'inspect-%02d.jpg'%(i//48))
    print('Potential transients:',flagged)
if __name__=='__main__':
    v=decode(series,2160)
    for k in range(5):
        assert np.array_equal(decode(file(k),432),v[k*432:(k+1)*432])
    inspect(v)
