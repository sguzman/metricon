"""Original procedural instrumental sketches; no samples, speech or external assets."""
import argparse
import math
import wave
from pathlib import Path

import numpy as np

RATE=44100
# Original 8-bar progressions and melodic phrases. MIDI note numbers, not imported works.
STYLES={
    "morning": dict(bpm=94, chords=((60,64,67,71),(57,60,64,67),(53,57,60,64),(55,59,62,65),
                                    (60,64,67,69),(52,55,59,62),(53,57,60,64),(55,59,62,69)),
                    bass=(36,33,41,43,36,40,41,43),
                    melody=((76,79,81),(79,76,72),(76,77,81),(79,74,71),
                            (76,79,84),(83,79,76),(81,77,76),(74,76,79)),
                    key=.8,pad=.55,lead=.65,drums=.8),
    "blue_hour": dict(bpm=76, chords=((57,60,64,67),(53,57,60,64),(60,64,67,74),(55,59,62,69),
                                     (57,60,64,71),(52,55,59,62),(53,57,60,67),(55,59,62,65)),
                      bass=(33,41,36,43,33,40,41,43),
                      melody=((76,72,71),(72,76,77),(79,76,74),(74,71,69),
                              (76,79,83),(79,74,71),(72,77,76),(74,71,69)),
                      key=.65,pad=.9,lead=.5,drums=.38),
    "coastal": dict(bpm=106, chords=((65,69,72,76),(62,65,69,72),(67,70,74,77),(60,64,67,74),
                                    (65,69,72,79),(62,65,69,76),(67,70,74,77),(60,64,67,76)),
                    bass=(41,38,43,36,41,38,43,36),
                    melody=((77,81,84),(81,77,76),(77,74,82),(79,76,72),
                            (81,84,79),(77,76,74),(77,82,81),(79,76,77)),
                    key=.85,pad=.4,lead=.7,drums=.95),
}

def hz(note):
    return 440.0*2**((note-69)/12)

def envelope(t,duration,attack,release):
    return np.minimum(1,t/attack)*np.minimum(1,np.maximum(0,(duration-t)/release))

def tone(note,duration,kind):
    t=np.arange(round(duration*RATE),dtype=np.float64)/RATE
    p=2*np.pi*hz(note)*t
    if kind=="keys":
        signal=(np.sin(p+0.55*np.exp(-t*5)*np.sin(2*p))+.16*np.sin(2*p)) * np.exp(-t*1.65)
        return signal*envelope(t,duration,.012,.24)
    if kind=="pad":
        signal=(np.sin(p)+.25*np.sin(p*1.003)+.2*np.sin(2*p))/1.45
        return signal*envelope(t,duration,.34,.46)
    if kind=="bass":
        return (np.sin(p)+.19*np.sin(2*p))*envelope(t,duration,.023,.16)*np.exp(-t*.7)
    signal=(np.sin(p+.10*np.sin(2*np.pi*4.2*t))+.12*np.sin(2*p))*np.exp(-t*1.25)
    return signal*envelope(t,duration,.035,.2)

def loop(style):
    spec=STYLES[style]
    beat=60/spec["bpm"]
    length=round(32*beat*RATE)
    mix=np.zeros((length,2),dtype=np.float64)
    rng=np.random.default_rng(82)
    def add(start,sig,gain,pan=0):
        i=(round(start*RATE)+np.arange(len(sig)))%length
        mix[i,0]+=sig*gain*math.sqrt((1-pan)/2)
        mix[i,1]+=sig*gain*math.sqrt((1+pan)/2)
    for bar,(chord,bass,melody) in enumerate(zip(spec["chords"],spec["bass"],spec["melody"])):
        origin=bar*4*beat
        for j,note in enumerate(chord):
            add(origin,tone(note,4.45*beat,"pad"),.044*spec["pad"],(-1)**j*.55)
            for timing in (.0,1.5,2.75):
                add(origin+(timing+j*.024)*beat,tone(note,1.25*beat,"keys"),.045*spec["key"],(-1)**j*.35)
        for timing,note in ((0,bass),(1.5,bass),(2.5,bass+7),(3.5,bass+12)):
            add(origin+timing*beat,tone(note,.85*beat,"bass"),.12)
        for timing,note in zip((.5,1.75,3.0),melody):
            sig=tone(note,.87*beat,"lead")
            add(origin+timing*beat,sig,.072*spec["lead"],.18)
            add(origin+(timing+.75)*beat,sig,.016*spec["lead"],-.45)
        for n in range(8):
            t=np.arange(round(.065*RATE))/RATE
            noise=rng.normal(0,1,len(t))
            noise=np.diff(noise,prepend=noise[0])
            hat=noise*np.exp(-t*67)*envelope(t,.065,.002,.014)
            add(origin+n*beat/2,hat,.009*spec["drums"]*(1 if n%2 else .55),.38)
        for timing in (0,2):
            t=np.arange(round(.19*RATE))/RATE
            kick=np.sin(2*np.pi*(48*t+1.5*(1-np.exp(-t*24))))*np.exp(-t*22)*envelope(t,.19,.004,.035)
            add(origin+timing*beat,kick,.075*spec["drums"])
        for timing in (1,3):
            t=np.arange(round(.105*RATE))/RATE
            snare=rng.normal(0,1,len(t))*np.exp(-t*43)*envelope(t,.105,.005,.02)
            add(origin+timing*beat,snare,.012*spec["drums"],-.25)
    # Circular delays keep repeats seamless; gently limit peaks before level normalization.
    mix+=.055*np.roll(mix,round(.17*RATE),axis=0)
    mix+=.035*np.roll(mix[:,::-1],round(.31*RATE),axis=0)
    mix=np.tanh(mix*1.4)
    mix*=.66/max(float(np.max(np.abs(mix))),1e-9)
    return mix

def soundtrack(style,seconds):
    if not math.isfinite(seconds) or not 2<=seconds<=300:
        raise ValueError("soundtrack duration must be 2–300 seconds")
    bed=loop(style)
    length=round(seconds*RATE)
    result=np.tile(bed,(math.ceil(length/len(bed)),1))[:length].copy()
    fade=min(round(.9*RATE),length//4)
    result[:fade]*=np.linspace(0,1,fade)[:,None]
    result[-fade:]*=np.linspace(1,0,fade)[:,None]
    return result

def write(path,style,seconds):
    result=soundtrack(style,seconds)
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    with wave.open(str(path),"wb") as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(RATE)
        w.writeframes(np.round(result*32767).astype("<i2").tobytes())
    return dict(style=style,seconds=len(result)/RATE,peak_dbfs=round(20*math.log10(np.max(np.abs(result))),2),
                rms_dbfs=round(20*math.log10(np.sqrt(np.mean(result**2))),2),
                source="original procedural composition, no samples or speech",approved_final=False)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("output",type=Path)
    p.add_argument("--style",choices=STYLES,default="morning")
    p.add_argument("--seconds",type=float,default=24)
    a=p.parse_args()
    print(write(a.output,a.style,a.seconds))

if __name__=="__main__": main()
