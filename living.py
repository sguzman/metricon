"""Living Pulse pilot: continuous world and independent animated HUD."""
import argparse
import hashlib
import json
import math
import os
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from city import City
from art_assets import image_asset
from editorial import generate, canonical, LABELS
from produce import probe, run
from soundscape import write

W,H,FPS,DURATION=1280,720,30,48
FEED="Harbor City"
ACCENT=(79,223,209,255)
WHITE=(245,247,246,255)
MUTED=(190,207,219,255)
BEATS=((0,8,"Current conditions"),(8,23,"Watchlist comparison"),(23,35,"Activity gap"),(35,48,"Sources and limitations"))
FONT_DIR=Path(os.environ.get("METRICON_FONT_DIR","/usr/share/fonts/truetype/dejavu"))

def ease(x):
    x=max(0,min(1,x));return x*x*(3-2*x)

def data_for(obs,report,manifest):
    if manifest.get("series")!="pulse" or manifest.get("status")!="draft" or canonical(generate(obs,report,"pulse"))!=canonical(manifest):
        raise ValueError("matching fictional Pulse draft required")
    ev={e["id"]:e for e in manifest["evidence"]}
    rows=[]
    for seg in manifest["segments"]:
        if seg["role"]!="cohort": continue
        ids=seg["evidence_ids"]; entities={ev[i]["entity_id"] for i in ids}
        cohort={r["cohort"] for r in report["entities"] if r["kind"]=="channel" and r["id"] in entities}
        if len(cohort)!=1: raise ValueError("cohort ambiguity")
        rows.append(dict(label=LABELS[cohort.pop()],value=sum(ev[i]["delta"] for i in ids)/len(ids),
                         n=len(ids),evidence_ids=ids))
    if len(rows)!=3: raise ValueError("three watchlists required")
    return dict(rows=rows,gap=max(r["value"] for r in rows)-min(r["value"] for r in rows),
                as_of=manifest["as_of"],start=manifest["evidence"][0]["previous_at"],
                evidence_ids=list(ev))

def state(t):
    if not 0<=t<DURATION: raise ValueError("time out of range")
    idx=next(i for i,(a,b,_) in enumerate(BEATS) if a<=t<b)
    a,b,title=BEATS[idx];local=t-a
    entry=ease(local/.8);exit=ease((b-t)/.65) if idx<3 else 1
    return dict(index=idx,title=title,local=local,opacity=entry*exit,
                dx=round(-48*(1-entry)),bars=[ease((local-0.6-i*.35)/1.4) for i in range(3)])

class Renderer:
    def __init__(self,data):
        self.data=data;self.city=City()
        self.fonts={}
    def font(self,size,bold=False):
        key=(size,bold)
        if key not in self.fonts:
            self.fonts[key]=ImageFont.truetype(str(FONT_DIR/("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")),size)
        return self.fonts[key]
    def text(self,d,pos,s,size=26,color=WHITE,bold=False,anchor=None):
        f=self.font(size,bold)
        d.text(pos,s,font=f,fill=color,anchor=anchor)
    def hud(self,t):
        st=state(t); idx=st["index"];data=self.data
        layer=Image.new("RGBA",(W,H));d=ImageDraw.Draw(layer)
        # Stable header and footer. Clock/weather intentionally illustrative.
        d.rectangle((0,0,W,88),fill=(8,17,29,231))
        d.rectangle((38,25,43,62),fill=ACCENT)
        self.text(d,(57,22),"THE PULSE",31,ACCENT,True)
        self.text(d,(57,58),"YOUTUBE CONDITIONS / FICTIONAL",17,MUTED)
        self.text(d,(1240,24),FEED+"  /  21:40",28,WHITE,True,"ra")
        self.text(d,(1240,60),"RAIN  •  SIMULATED CITY FEED",18,MUTED,False,"ra")
        d.rectangle((0,649,W,H),fill=(8,17,29,236))
        self.text(d,(38,664),"SYNTHETIC WATCHLIST  /  "+data["as_of"].replace("T"," ").replace("Z"," UTC"),22,MUTED)
        self.text(d,(1240,664),f"{idx+1:02d} / 04",23,WHITE,True,"ra")
        d.rectangle((38,704,1242,709),fill=(66,87,104,255))
        d.rectangle((38,704,38+round(1204*t/DURATION),709),fill=ACCENT)
        # Content module never occupies the whole picture.
        panel=Image.new("RGBA",(730,510),(10,22,35,219))
        panel.alpha_composite(image_asset("ui/panel-frame.png").resize((730,510),Image.Resampling.NEAREST))
        p=ImageDraw.Draw(panel)
        p.rectangle((22,24,26,66),fill=ACCENT)
        self.text(p,(43,22),st["title"],34,WHITE,True)
        p.line((28,86,701,86),fill=(89,125,139,180),width=1)
        if idx==0:
            self.text(p,(32,121),"Three communities.",42,WHITE,True)
            self.text(p,(32,179),"Different currents.",42,ACCENT,True)
            self.text(p,(34,272),"24-hour view-count changes",29,MUTED)
            self.text(p,(34,320),"9 fictional channels / 3 watchlists",25,WHITE)
            self.text(p,(34,425),"An illustrative statistical broadcast",23,MUTED)
        elif idx==1:
            self.text(p,(30,101),"Average additional views per channel",25,MUTED)
            maximum=max(r["value"] for r in data["rows"]) or 1
            for i,row in enumerate(data["rows"]):
                y=151+101*i
                self.text(p,(30,y),row["label"],26,WHITE,True)
                self.text(p,(696,y),f"{row['value']:,.0f}",31,ACCENT,True,"ra")
                p.rounded_rectangle((30,y+38,590,y+60),radius=5,fill=(61,85,99,210))
                end=30+round(560*row["value"]/maximum*st["bars"][i])
                if end>30:p.rounded_rectangle((30,y+38,end,y+60),radius=5,fill=ACCENT)
                self.text(p,(696,y+39),f"n={row['n']}",19,MUTED,False,"ra")
            self.text(p,(30,476),"Same 24-hour window • selected sample",22,MUTED)
        elif idx==2:
            self.text(p,(32,125),f"{data['gap']:,.0f}",118,ACCENT,True)
            self.text(p,(38,263),"views per channel",34,WHITE,True)
            self.text(p,(38,326),"Highest minus lowest watchlist average.",26,MUTED)
            self.text(p,(38,374),"Not a ranking of entire communities.",26,WHITE)
            self.text(p,(38,444),"Differences in counts, not audience size.",23,MUTED)
        else:
            for y,s,size,color in ((118,"Deterministic fictional observations",29,WHITE),
                  (170,"Window start (UTC):",24,MUTED),(206,data["start"].replace("T"," ").replace("Z",""),25,WHITE),
                  (284,"Views are not unique viewers.",27,WHITE),
                  (332,"Selected sample; not representative.",26,WHITE),
                  (380,"No forecast or causal claim.",26,WHITE),
                  (447,"City, time and weather are simulated.",23,MUTED)):
                self.text(p,(32,y),s,size,color)
        panel.putalpha(panel.getchannel("A").point(lambda x:round(x*st["opacity"])))
        layer.alpha_composite(panel,(40+st["dx"],111))
        # Small persistent scene label, right side unobstructed.
        d.rounded_rectangle((1044,101,1240,141),radius=7,fill=(9,20,33,210))
        self.text(d,(1142,111),"NIGHT FEED",20,MUTED,True,"ma")
        return layer
    def frame(self,t):
        bg=self.city.draw(t).resize((W,H),Image.Resampling.NEAREST).convert("RGBA")
        return Image.alpha_composite(bg,self.hud(t)).convert("RGB")

def render(obs,report,manifest,out):
    data=data_for(obs,report,manifest)
    out=Path(out).resolve();out.mkdir(parents=True,exist_ok=True)
    renderer=Renderer(data)
    with tempfile.TemporaryDirectory(prefix="metricon-living-") as tmp:
        tmp=Path(tmp);music=tmp/"music.wav";audio=write(music,"morning",DURATION)
        video=out/"episode.mp4";log=tmp/"ffmpeg.log"
        args=["ffmpeg","-hide_banner","-loglevel","error","-y","-f","rawvideo","-pixel_format","rgb24",
              "-video_size",f"{W}x{H}","-framerate",str(FPS),"-i","pipe:0","-i",str(music),
              "-map","0:v:0","-map","1:a:0","-c:v","libx264","-threads","2","-preset","veryfast",
              "-crf","21","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-t",str(DURATION),"-movflags","+faststart",str(video)]
        with log.open("wb") as err:
            p=subprocess.Popen(args,stdin=subprocess.PIPE,stderr=err)
            try:
                for n in range(DURATION*FPS):
                    frame=renderer.frame(n/FPS)
                    p.stdin.write(frame.tobytes())
                p.stdin.close()
                if p.wait(): raise RuntimeError("FFmpeg failed")
            except BaseException:
                p.kill();p.wait();raise RuntimeError("render failed: "+log.read_text()[-3000:])
        media=probe(video)
        if abs(media["duration_seconds"]-DURATION)>.15 or abs(media["audio_duration_seconds"]-DURATION)>.15:
            raise ValueError("timeline mismatch")
        # Quantify motion in a HUD-free region during all four reading holds.
        motion=[]
        for a,b,_ in BEATS:
            t=(a+b)/2
            crop=(800,155,1280,640)
            x=renderer.frame(t).crop(crop).tobytes()
            y=renderer.frame(t+.5).crop(crop).tobytes()
            fraction=sum(i!=j for i,j in zip(x,y))/len(x)
            if fraction<.005: raise ValueError("background motion below threshold")
            motion.append(round(fraction,5))
        if audio["peak_dbfs"]>-2 or audio["rms_dbfs"]<-35: raise ValueError("soundtrack level out of range")
        for i,(a,b,title) in enumerate(BEATS):
            renderer.frame((a+b)/2).save(out/f"preview-{i+1}.png")
        renderer.frame(13).save(out/"thumbnail.png")
        timeline=[dict(start=a,end=b,title=title,evidence_ids=data["evidence_ids"] if i else [])
                  for i,(a,b,title) in enumerate(BEATS)]
        qa=dict(status="passed",human_review_required=True,publication_enabled=False,narration_enabled=False,
                city=FEED,weather="simulated rain",time="simulated 21:40",media=media,soundtrack=audio,
                background_channel_change_fraction=motion,continuous_world=True,
                observations_sha256=manifest["observations_sha256"],analysis_sha256=manifest["analysis_sha256"])
        for name,obj in (("qa",qa),("timeline",timeline),("evidence",data)):
            (out/f"{name}.json").write_text(json.dumps(obj,indent=2)+"\n")
        return qa

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("observations","analysis","manifest","output"):p.add_argument(name,type=Path)
    a=p.parse_args()
    print(json.dumps(render(*[json.loads(x.read_text()) for x in (a.observations,a.analysis,a.manifest)],a.output),indent=2))
if __name__=="__main__":main()
