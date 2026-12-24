"""Full-stream checks and grouped candidate frames for visual review."""
import subprocess
import numpy as np
from PIL import Image, ImageDraw
from render import root, filename, movie, tools

def read(*args):
    return subprocess.check_output([tools, "-v", "error", "-xerror", "-i", str(root/filename), *args, "-"])

def check():
    n = movie.frames
    audio = np.frombuffer(read("-vn","-f","f32le","-ac","2","-ar","48000"),"<f4")
    assert n*3200 <= len(audio) < n*3200+4096 and abs(audio).max() < 1, "音轨时长或峰值异常"
    rms = np.sqrt(np.mean(audio[:n*3200].reshape(n,-1)**2,axis=1))
    assert all(rms[j]>.008 for j in movie.selfcheck()), "关键动作缺少声音"
    v = np.frombuffer(read("-an","-vf","scale=162:288:flags=area","-pix_fmt","rgb24","-fps_mode","passthrough","-f","rawvideo"),np.uint8).reshape((-1,288,162,3))
    assert len(v)==n and (v.std((1,2,3))>10).all(), "帧数或画面异常"
    def sheet(ids, name):
        cols = 6
        im = Image.new('RGB',(cols*162,288*((len(ids)+cols-1)//cols)))
        for i,f in enumerate(ids):
            cell = Image.fromarray(v[f])
            ImageDraw.Draw(cell).text((7,266),str(f),fill='white',stroke_width=1,stroke_fill='black')
            im.paste(cell,(i%cols*162,i//cols*288))
        im.save(root/'checks'/name,quality=95)
    sheet(np.linspace(0,n-1,36,dtype=int).tolist(),'review.jpg')
    gray = np.frombuffer(read("-an","-vf","scale=64:36:flags=area,format=gray","-fps_mode","passthrough","-f","rawvideo"),np.uint8).reshape(n,-1).astype(np.int16)
    diff = abs(np.diff(gray, axis=0))
    spike = (diff[:-1]+diff[1:]-abs(gray[2:]-gray[:-2])).mean(1)/2
    flagged = (np.flatnonzero(spike>1.8)+1).tolist()
    ids = sorted({k for f in flagged for k in range(max(f-2,0),min(f+3,n))})
    for i in range(0,len(ids),36):
        sheet(ids[i:i+36], 'inspect-%02d.jpg'%(i//36))
    print(f"{n} 帧，音频峰值 {np.max(abs(audio)):.3f}，需复看帧 {flagged}，本次复核图 {(len(ids)+35)//36} 张")
if __name__ == '__main__':
    check()
