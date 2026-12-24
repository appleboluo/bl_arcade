"""Render a self-contained arcade animation."""

from pathlib import Path
import shutil, subprocess
from pixels import W, H, FPS, finish
from foley import mix_audio
import movie

root = Path(__file__).resolve().parent.parent
tools = shutil.which("ffmpeg") or str(Path.home() / ".local/bin/ffmpeg")
filename = "video.mp4"


def render(scene, filename):
    cache = root / "checks"
    cache.mkdir(exist_ok=True)
    wav = cache / (scene.__name__ + ".wav")
    if not Path(tools).is_file():
        raise SystemExit("请安装支持 libx264 的 FFmpeg 并放入 PATH")
    mix_audio(wav)
    out = root / filename
    args = [
        tools,
        "-v",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{W * 4}x{H * 4}",
        "-r",
        str(FPS),
        "-i",
        "-",
        "-i",
        str(wav),
        "-vf",
        "scale=out_color_matrix=bt709,format=yuv420p",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-c:v",
        "libx264",
        "-threads",
        "5",
        "-crf",
        "16",
        "-preset",
        "veryfast",
        "-c:a",
        "aac",
        "-b:a",
        "256k",
        "-movflags",
        "+faststart",
        str(out),
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as encoder:
        try:
            for f in range(scene.frames):
                im = finish(scene.frame(f))
                assert im.size == (1080, 1920)
                encoder.stdin.write(im.tobytes())
        finally:
            encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg export failed")
    import cover
    cover.save(root / "cover.png")
    print(out, flush=True)


if __name__ == "__main__":
    render(movie, filename)
