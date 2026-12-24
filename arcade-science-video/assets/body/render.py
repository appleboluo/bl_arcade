"""Render five episodes and an uninterrupted compilation using local assets."""
from pathlib import Path
import shutil, subprocess,sys,wave
from foley import mix_audio
from movie import *

root=Path(__file__).resolve().parent.parent
tools=shutil.which('ffmpeg') or str(Path.home()/'.local/bin/ffmpeg')
checks=root/'checks'
out=root/'成片'
series=out/'人体小队-五关合集.mp4'
def file(k):
    return out/f'{k+1:02d}-{NAMES[k]}.mp4'

def render(k):
    wav=checks/f'{k}.wav'
    mix_audio(wav,k)
    args=[tools,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','270x480','-r','30','-i','-',
          '-i',str(wav),'-vf','scale=1080:1920:flags=neighbor:out_color_matrix=bt709,format=yuv420p',
          '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','16',
          '-threads','4','-preset','veryfast','-c:a','aac','-b:a','256k','-movflags','+faststart',str(file(k))]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as enc:
        try:
            for f in range(frames):
                im=finish(frame(f,k),1)
                if f==[196,268,147,165,185][k]:
                    im.resize((1080,1920),Image.Resampling.NEAREST).save(out/(file(k).stem+'.png'))
                enc.stdin.write(im.tobytes())
        finally:
            enc.stdin.close()
        if enc.wait():raise RuntimeError('编码失败')
    print(file(k),flush=True)

def combine():
    with wave.open(str(checks/'series.wav'),'wb') as mix:
        mix.setparams((2,2,48000,0,'NONE',''))
        for i in range(5):
            with wave.open(str(checks/f'{i}.wav'),'rb') as part:
                mix.writeframes(part.readframes(part.getnframes()))
    paths=checks/'files.txt'
    paths.write_text(''.join(f"file '../成片/{file(k).name}'\nduration 14.4\n" for k in range(5)))
    subprocess.run([tools,'-v','error','-y','-f','concat','-safe','0','-i',str(paths),'-i',str(checks/'series.wav'),
       '-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',str(series)],check=True)
    print(series)

if __name__=='__main__':
    checks.mkdir(exist_ok=True); out.mkdir(exist_ok=True)
    if not Path(tools).is_file(): raise SystemExit('找不到 FFmpeg')
    for k in (range(5) if len(sys.argv)==1 else [int(a)-1 for a in sys.argv[1:]]):
        assert 0<=k<5
        render(k)
    if all(file(k).exists() for k in range(5)):combine()
