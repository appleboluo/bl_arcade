"""A 14-second reel for use under the presenter's voice."""
from render import *
import movie,foley
from events import cues
from tempfile import TemporaryDirectory

def demo():
    starts=[144,228,228,228,144]
    takes=[]
    with TemporaryDirectory() as d:
        for k,start in enumerate(starts):
            path=Path(d)/f'{k}.wav'
            foley.mix_audio(path,k,fx_only=True)
            with wave.open(str(path),'rb') as w:
                w.setpos(start*1600)
                fx=np.frombuffer(w.readframes(84*1600),'<i2').reshape(-1,2)/32768
            fx[:100]*=np.linspace(0,1,100)[:,None]
            fx[-900:]*=np.linspace(1,0,900)[:,None]
            takes.append(fx)
    track=np.concatenate(takes)
    if (root/'arcade.wav').is_file():
        with wave.open(str(root/'arcade.wav'),'rb') as w:
            track+=np.frombuffer(w.readframes(len(track)),'<i2').reshape(-1,2)/32768
    track=np.tanh(track*1.12)*.92
    track[-12000:]*=np.linspace(1,0,12000)[:,None]
    wav=checks/'demo.wav'
    with wave.open(str(wav),'wb') as w:
        w.setparams((2,2,48000,0,'NONE',''))
        w.writeframes((track*32767).astype('<i2').tobytes())
    target=out/'14秒-五个案例快剪.mp4'
    args=[tools,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','270x480','-r','30','-i','-', '-i',str(wav),
       '-vf','scale=1080:1920:flags=neighbor:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','4','-crf','16','-preset','veryfast','-c:a','aac','-b:a','256k','-movflags','+faststart',str(target)]
    txts=[('血管破了个小口','血小板赶来封堵'),('白细胞伸出伪足','一口吞掉细菌'),('红细胞运来的氧气','在肌肉里卸货'),('纤毛推着黏液','把灰尘送到咽喉'),('遇到强光','瞳孔自动缩小')]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as enc:
        for k,start in enumerate(starts):
            SAY[k][CUTS.index(start)]=txts[k]
            for t in range(start,start+84):
                enc.stdin.write(finish(movie.frame(t,k),1).tobytes())
        enc.stdin.close()
        if enc.wait():raise RuntimeError('demo failed')
if __name__=='__main__':
    checks.mkdir(exist_ok=True); out.mkdir(exist_ok=True)
    demo()
