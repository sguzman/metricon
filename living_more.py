"""M05: living Breakout and Atlas pilots; preserves the accepted Pulse renderer."""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from editorial import generate, canonical
from living import Renderer as PulseRenderer, W,H,FPS,WHITE,MUTED,ease
from environments import Coast,Morning
from art_assets import image_asset, framed_panel
from produce import probe
from soundscape import write

FORMATS={
    "breakout":dict(title="BREAKOUT WATCH",city="Amber Harbor",clock="18:25",weather="CLEAR DUSK",style="coastal",
                    accent=(255,194,108,255),panel_x=40,beats=((0,8,"Growth screen"),(8,23,"Before and after"),(23,36,"Read the percentage"),(36,49,"Sources and limits"))),
    "atlas":dict(title="CULTURAL ATLAS",city="Juniper Downtown",clock="08:10",weather="PARTLY CLOUDY",style="blue_hour",
                 accent=(190,181,255,255),panel_x=510,beats=((0,9,"Community focus"),(9,25,"Inside the watchlist"),(25,38,"Variation within sample"),(38,51,"Sources and limits")))
}

def data_for(obs,report,manifest):
    series=manifest.get("series")
    if series not in FORMATS or manifest.get("status")!="draft" or canonical(generate(obs,report,series))!=canonical(manifest):
        raise ValueError("matching fictional Breakout or Atlas draft required")
    ev=manifest["evidence"]
    result=dict(series=series,as_of=manifest["as_of"],start=ev[0]["previous_at"],
                evidence_ids=[e["id"] for e in ev])
    if series=="breakout":
        e=ev[0]
        result.update(entity=e["entity_id"],previous=e["previous"],current=e["value"],delta=e["delta"],percent=e["percent"])
    else:
        rows=[dict(label=e["entity_id"].replace("fiction-channel-","Channel "),value=e["delta"]) for e in ev]
        lo=min(r["value"] for r in rows);hi=max(r["value"] for r in rows)
        result.update(rows=rows,lo=lo,hi=hi,spread=hi-lo)
    return result

def state(series,t):
    beats=FORMATS[series]["beats"]
    if not 0<=t<beats[-1][1]:raise ValueError("time out of range")
    idx=next(i for i,(a,b,_) in enumerate(beats) if a<=t<b)
    a,b,title=beats[idx];local=t-a
    entry=ease(local/.8);exit=ease((b-t)/.65) if idx<3 else 1
    return dict(index=idx,title=title,opacity=entry*exit,offset=round(40*(1-entry)),
                bars=[ease((local-.6-i*.35)/1.4) for i in range(3)])

class Renderer(PulseRenderer):
    def __init__(self,data):
        self.data=data;self.series=data["series"];self.spec=FORMATS[self.series];self.fonts={}
        self.city=Coast() if self.series=="breakout" else Morning()
        self.duration=self.spec["beats"][-1][1]
    def hud(self,t):
        s=self.spec;v=self.data;st=state(self.series,t);idx=st["index"];accent=s["accent"]
        layer=Image.new("RGBA",(W,H))
        layer.alpha_composite(image_asset("ui/broadcast-rails.png"))
        d=ImageDraw.Draw(layer)
        self.text(d,(57,22),s["title"],31,accent,True)
        self.text(d,(57,58),"YOUTUBE CONDITIONS / FICTIONAL",17,MUTED)
        self.text(d,(1240,24),s["city"]+"  /  "+s["clock"],28,WHITE,True,"ra")
        self.text(d,(1240,60),s["weather"]+"  •  SIMULATED CITY FEED",18,MUTED,False,"ra")
        self.text(d,(38,664),"FICTIONAL  /  "+v["as_of"][:10]+" UTC",22,MUTED)
        self.text(d,(1240,664),f"{idx+1:02d} / 04",23,WHITE,True,"ra")
        d.rectangle((38,704,1242,709),fill=(66,87,104,255))
        d.rectangle((38,704,38+round(1204*t/self.duration),709),fill=accent)
        panel=Image.new("RGBA",(730,510))
        p=ImageDraw.Draw(panel)
        p.rectangle((22,24,26,66),fill=accent)
        self.text(p,(43,22),st["title"],34,WHITE,True)
        p.line((28,86,701,86),fill=(89,125,139,180),width=1)
        def label(x,y,copy,size=26,color=WHITE,bold=False,anchor=None):
            self.text(p,(x,y),copy,size,color,bold,anchor)
        def bar(y,name,value,maximum,i):
            label(32,y,name,27,WHITE,True);label(696,y,f"{value:,}",30,accent,True,"ra")
            p.rounded_rectangle((32,y+44,696,y+66),radius=5,fill=(61,85,99,210))
            end=32+round(664*value/maximum*st["bars"][i])
            if end>32:p.rounded_rectangle((32,y+44,end,y+66),radius=5,fill=accent)
        if idx==0:
            if self.series=="breakout":
                label(32,128,"One video.",54,WHITE,True);label(32,197,"A closer look at growth.",38,accent,True)
                label(32,295,"Crossed our fictional growth screen.",27,MUTED)
                label(32,350,v["entity"],27,WHITE)
            else:
                label(32,128,"Inside the animation",42,WHITE,True);label(32,185,"watchlist.",48,accent,True)
                label(32,295,f"{len(v['rows'])} fictional channels",31,WHITE)
                label(32,350,"One common 24-hour window.",27,MUTED)
            label(32,443,"Illustrative statistical broadcast",23,MUTED)
        elif idx==1:
            if self.series=="breakout":
                label(32,108,"View counts at two observations",25,MUTED)
                maximum=max(v["previous"],v["current"],1)
                bar(159,"Previous",v["previous"],maximum,0)
                bar(262,"Current",v["current"],maximum,1)
                label(32,386,f"+{v['delta']:,} views",39,accent,True)
                label(696,386,f"+{v['percent']:.1f}%",39,accent,True,"ra")
                label(32,470,"24-hour change • not unique viewers",22,MUTED)
            else:
                label(32,108,"Additional views per channel",25,MUTED)
                maximum=max(r["value"] for r in v["rows"]) or 1
                for i,r in enumerate(v["rows"]):bar(150+101*i,r["label"],r["value"],maximum,i)
                label(32,476,"Selected sample • common 24-hour window",22,MUTED)
        elif idx==2:
            if self.series=="breakout":
                label(32,116,f"+{v['percent']:.1f}%",102,accent,True)
                label(38,251,f"+{v['delta']:,} views from a small baseline",29,WHITE,True)
                label(38,322,"Absolute and relative changes differ.",27,MUTED)
                label(38,380,"Not proof of unusual historical growth.",26,WHITE)
            else:
                label(32,122,f"{v['lo']:,} – {v['hi']:,}",74,accent,True)
                label(38,246,f"{v['spread']:,} views spread",38,WHITE,True)
                label(38,322,"Variation inside this watchlist only.",27,MUTED)
                label(38,380,"Does not explain creative styles",26,WHITE)
                label(38,416,"or recommendation behavior.",26,WHITE)
        else:
            for y,copy,size,color in ((118,"Deterministic fictional observations",29,WHITE),
                  (170,"Window start (UTC):",24,MUTED),(206,v["start"].replace("T"," ").replace("Z",""),25,WHITE),
                  (284,"Views are not unique viewers.",27,WHITE),
                  (332,"Selected sample; not representative.",26,WHITE),
                  (380,"No forecast or causal claim.",26,WHITE),
                  (447,"City, time and weather are simulated.",23,MUTED)):
                label(32,y,copy,size,color)
        panel=framed_panel(panel,(10,22,35,226))
        if self.series=="atlas":
            # Leave the central street and approaching tram visible.
            panel=panel.resize((570,398),Image.Resampling.LANCZOS)
        panel.putalpha(panel.getchannel("A").point(lambda x:round(x*st["opacity"])))
        dx=st["offset"]*(-1 if self.series=="breakout" else 1)
        # Clamp to canvas, including during entry.
        if self.series=="atlas":
            layer.alpha_composite(panel,(max(0,24+dx),242))
        else:
            layer.alpha_composite(panel,(max(0,min(W-730,s["panel_x"]+dx)),111))
        return layer
    def motion_crop(self):
        return (800,155,1280,640) if self.series=="breakout" else (700,155,1280,680)

def render(obs,report,manifest,out):
    data=data_for(obs,report,manifest);renderer=Renderer(data);s=renderer.spec;duration=renderer.duration
    out=Path(out).resolve();out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="metricon-m05-") as tmp:
        tmp=Path(tmp);music=tmp/"music.wav";audio=write(music,s["style"],duration)
        video=out/"episode.mp4";log=tmp/"ffmpeg.log"
        args=["ffmpeg","-hide_banner","-loglevel","error","-y","-f","rawvideo","-pixel_format","rgb24",
              "-video_size",f"{W}x{H}","-framerate",str(FPS),"-i","pipe:0","-i",str(music),
              "-map","0:v:0","-map","1:a:0","-c:v","libx264","-threads","2","-preset","veryfast",
              "-crf","21","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-t",str(duration),"-movflags","+faststart",str(video)]
        with log.open("wb") as err:
            p=subprocess.Popen(args,stdin=subprocess.PIPE,stderr=err)
            try:
                for n in range(duration*FPS):p.stdin.write(renderer.frame(n/FPS).tobytes())
                p.stdin.close()
                if p.wait():raise RuntimeError("FFmpeg failed")
            except BaseException:
                p.kill();p.wait();raise RuntimeError("render failed: "+log.read_text()[-3000:])
        media=probe(video)
        if abs(media["duration_seconds"]-duration)>.15 or abs(media["audio_duration_seconds"]-duration)>.15:
            raise ValueError("timeline mismatch")
        motion=[]
        for i,(a,b,title) in enumerate(s["beats"]):
            t=(a+b)/2
            frame=renderer.frame(t);frame.save(out/f"preview-{i+1}.png")
            x=np.array(frame.crop(renderer.motion_crop()),dtype=np.int16)
            y=np.array(renderer.frame(t+.5).crop(renderer.motion_crop()),dtype=np.int16)
            fraction=float(np.mean(np.max(np.abs(x-y),axis=2)>8))
            if fraction<.005:raise ValueError("background movement below threshold")
            motion.append(round(fraction,5))
        renderer.frame(14).save(out/"thumbnail.png")
        if audio["peak_dbfs"]>-2 or audio["rms_dbfs"]<-35:raise ValueError("soundtrack level out of range")
        timeline=[dict(start=a,end=b,title=title,evidence_ids=data["evidence_ids"] if i else [])
                  for i,(a,b,title) in enumerate(s["beats"])]
        qa=dict(status="passed",series=data["series"],human_review_required=True,publication_enabled=False,narration_enabled=False,
                city=s["city"],weather=s["weather"],time=s["clock"],city_weather_time="simulated",
                media=media,soundtrack=audio,background_pixel_change_fraction=motion,
                motion_region=renderer.motion_crop(),continuous_world=True,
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
