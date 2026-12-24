"""Nonmusical procedural stereo sound effects only, timed to the film."""

import wave
import numpy as np
from movie import LENGTH, FPS
from events import cues
from pathlib import Path

RATE = 48000


def mix_audio(wav):
    rng = np.random.default_rng(472)
    audio = np.zeros((round(RATE * LENGTH), 2))
    extra = 6.4 if LENGTH == 30.4 else 0

    def time(seconds):
        return np.arange(round(seconds * RATE)) / RATE

    def put(start, a, pan=0):
        i = round(start * RATE)
        n = min(len(a), len(audio) - i)
        audio[i : i + n, 0] += a[:n] * np.sqrt(1 - pan)
        audio[i : i + n, 1] += a[:n] * np.sqrt(1 + pan)

    def band(t, low, high):
        f = np.fft.rfftfreq(len(t), 1 / RATE)
        gain = np.minimum(1, (f / low) ** 2) / np.sqrt(1 + (f / high) ** 6)
        a = np.fft.irfft(np.fft.rfft(rng.normal(size=len(t))) * gain, n=len(t))
        return a / a.std()

    def swish(at, duration, peak, low, hi, pan=0):
        t = time(duration)
        put(at, peak * band(t, low, hi) * np.sin(np.pi * t / duration) ** 2, pan)

    def click(at, gain, pan=0.06):
        t = time(0.074)
        a = band(t, 1270, 4300) * np.exp(-230 * t) + band(t, 510, 1400) * np.exp(-95 * t) * 0.38
        put(at, gain * (1 - np.exp(-5800 * t)) * a, pan)

    def burst(at, dur, lo, hi, gain, pan=0, attack=0.001):
        v = time(dur)
        env = (1 - np.exp(-v / attack)) * np.exp(-v * 6 / dur)
        put(at, gain * band(v, lo, hi) * env, pan)

    def snap(at, weight=1, pan=0):
        # A spring compresses, the latch catches, the housing resonates.
        burst(at, 0.097, 190, 810, 0.16 * weight, pan)
        burst(at + 0.004, 0.04, 1400, 6100, 0.16 * weight, pan)
        burst(at + 0.033, 0.064, 710, 2750, 0.115 * weight, pan)
        burst(at + 0.048, 0.044, 1650, 6500, 0.047 * weight, pan)

    def glass(at, power, pan):
        # Tiny close-perspective droplet hitting the pane.
        power *= 0.77
        v = time(0.086)
        chirp = 990 + rng.uniform(-170, 170)
        tap = np.sin(2 * np.pi * chirp * (v + 8 * v * v))
        put(at, power * tap * np.exp(-v * 75) * (1 - np.exp(-v * 1900)), pan)
        burst(at + 0.003, 0.061, 880, 5800, 0.27 * power, pan)

    def pop(at, power, pan=0):
        # Pressure release, with a rapidly collapsing air pocket.
        v = time(0.125)
        pocket = np.sin(2 * np.pi * (125 * v + 6 * (1 - np.exp(-115 * v))))
        put(at, power * pocket * np.exp(-v * 39) * (1 - np.exp(-1600 * v)), pan)
        burst(at, 0.074, 540, 2600, 0.32 * power, pan)

    def zoom(at, span, weight=1, pan=0):
        swish(at - span * 0.78, span, 0.05 * weight, 285, 2590, pan)
        swish(at - span * 0.69, span, 0.081 * weight, 95, 560, pan)
        burst(at, 0.16, 100, 250, 0.095 * weight, pan)

    def spark(at, span, pan):
        v = time(span)
        fizz = band(v, 1800, 6300)
        mask = (
            np.interp(
                v,
                np.linspace(0, span, round(140 * span)),
                rng.uniform(0.0, 1, round(140 * span)),
            )
            ** 3
        )
        put(at, 0.079 * fizz * mask * np.exp(-v * 2 / span), pan)
        for offset in sorted(rng.uniform(0, span * 0.85, int(34 * span))):
            burst(at + offset, 0.023, 1500, 7400, 0.063 * (1 - offset / span), pan)

    def metal(at, force, pan):
        # Short inharmonic ring after a metal-on-metal impact.
        v = time(0.255)
        body = np.zeros_like(v)
        for hz, decay in [(843, 30), (1826, 24), (3071, 38), (4699, 32)]:
            body += np.sin(v * 2 * np.pi * hz) * np.exp(-v * decay)
        put(at, force * body * 0.068 * (1 - np.exp(-v * 2600)), pan)
        burst(at, 0.245, 87, 314, 0.214 * force, pan)
        burst(at, 0.094, 1370, 7210, 0.137 * force, pan)
        click(at + 0.038, 0.112 * force, pan)

    def beam(at, dur, power, pan):
        v = time(dur)
        z = v / dur
        a = band(v, 650, 4000) * 0.21 + np.sin(2 * np.pi * (1980 * v - 865 * v * z))
        put(at, a * power * np.minimum(1, 130 * v) * np.exp(-3.8 * z), pan)

    # UI and action effects only. The instrumental comes from the supplied Sound take.
    def sweep(at, duration, hz1, hz2, amplitude, pan=0, square=False):
        v = time(duration)
        phase = hz1 * v + (hz2 - hz1) * v * v / (2 * duration)
        wv = np.sin(2 * np.pi * phase)
        if square:
            wv = 0.68 * wv + 0.32 * np.sign(wv)
        env = (1 - np.exp(-1800 * v)) * np.maximum(0, 1 - v / duration) ** 1.4
        put(at, amplitude * wv * env, pan)

    def collect(at, pan):
        click(at, 0.116, pan)
        sweep(at, 0.099, 1070, 2740, 0.136, pan, True)
        burst(at, 0.049, 1700, 5800, 0.036, pan)

    accents = cues(rng, zoom, snap, swish, beam, glass, click, spark, pop, sweep, burst, collect, metal)
    t = time(LENGTH)
    audio = 0.57 * np.tanh(2.43 * audio)
    inst = Path(__file__).resolve().parent.parent / "arcade.wav"
    music = np.zeros_like(audio)
    if inst.is_file():
        with wave.open(str(inst)) as song:
            params = song.getparams()
            if params[:3] != (2, 2, RATE):
                raise ValueError("配乐需为 48 kHz 16 位立体声 PCM WAV")
            music = np.frombuffer(song.readframes(params.nframes), "<i2").reshape(-1, 2) / 32768
        if len(music) == RATE*24 and abs(extra-6.4)<.0001:
            # Replay the opening four bars of the original recording. Blend only the seam.
            n = round(extra*RATE)
            fade = round(.012*RATE)
            music = np.concatenate((music[:n], music))
            alpha = np.linspace(0,1,fade)[:,None]
            music[n:n+fade] = music[2*n:2*n+fade]*(1-alpha)+music[n:n+fade]*alpha
        if len(music)!=len(audio):
            raise ValueError("请提供与成片等长的配乐或使用随附录音")
    gain = np.interp(
        np.where(t<extra, t, t-extra),
        [
            0,
            6.3,
            6.43,
            12.71,
            12.81,
            14.38,
            15.3,
            16,
            16.9,
            17.21,
            17.39,
            17.6,
            18.1,
            21.78,
            21.96,
            23.65,
            24,
        ],
        [
            1.15,
            1.13,
            1.17,
            1.06,
            0.93,
            0.99,
            1.05,
            1.12,
            1.04,
            0.22,
            0.16,
            1.19,
            1.19,
            1.06,
            1.24,
            1.2,
            1.12,
        ],
    )
    for f in accents:
        a = f/FPS
        gain *= np.interp(t,[a-.04,a,a+.095,a+.237],[1,.59,.66,1])
    if extra > 0:
        gain *= np.interp(t,[6.31,6.42,11.39,11.47,11.7,12.76],[1,.89,.9,.54,.91,1])
    track = audio + music * 1.10 * gain[:, None]
    track = 0.92 * np.tanh(track * 1.21)
    track *= np.minimum(1, (LENGTH - t) / 0.018)[:, None]
    with wave.open(str(wav), "wb") as f:
        f.setparams((2, 2, RATE, 0, "NONE", ""))
        f.writeframes((track * 32767).astype("<i2").tobytes())
