"""Default voice-free, music-first fictional pilot renderer."""
import argparse
import json
import math
import shutil
import subprocess
import tempfile
from pathlib import Path
import cairosvg
from visual_story import build
from soundscape import STYLES, write

FPS=30
WIDTH,HEIGHT=1280,720

def run(args,cwd=None):
    result=subprocess.run([str(x) for x in args],cwd=cwd,text=True,capture_output=True)
    if result.returncode: raise RuntimeError(f"command failed: {args[0]}\n{result.stderr[-3000:]}")
    return result.stdout

def probe(path):
    doc=json.loads(run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",path]))
    streams=doc["streams"]
    v=[x for x in streams if x.get("codec_type")=="video"]
    a=[x for x in streams if x.get("codec_type")=="audio"]
    if len(v)!=1 or len(a)!=1: raise ValueError("expected one video and one music stream")
    if (v[0]["codec_name"],v[0]["width"],v[0]["height"],v[0]["r_frame_rate"])!=("h264",WIDTH,HEIGHT,"30/1"):
        raise ValueError("unexpected video encoding")
    if a[0]["codec_name"]!="aac" or a[0]["channels"]!=2: raise ValueError("unexpected music encoding")
    duration=float(doc["format"]["duration"])
    if not math.isfinite(duration) or duration<=1: raise ValueError("invalid duration")
    return dict(duration_seconds=duration,video_codec="h264",audio_codec="aac",width=WIDTH,height=HEIGHT,
                fps=FPS,audio_channels=2,audio_duration_seconds=float(a[0]["duration"]))

def render(observations,report,manifest,out_dir,style="morning"):
    scenes=build(observations,report,manifest)
    if style not in STYLES: raise ValueError("unknown original soundtrack")
    out=Path(out_dir).resolve()
    out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="metricon-music-") as tmp:
        work=Path(tmp);clips=[];timeline=[];offset=0
        for i,scene in enumerate(scenes):
            png=work/f"card-{i}.png"
            cairosvg.svg2png(bytestring=scene["svg"].encode(),write_to=str(png),output_width=WIDTH,output_height=HEIGHT)
            if i==0: shutil.copy2(png,out/"thumbnail.png")
            clip=work/f"clip-{i}.mp4";duration=scene["seconds"]
            # Restrained transitions; no zoom/crop that could hide chart labels.
            vf=f"fade=t=in:st=0:d=0.32:color=0x101826,fade=t=out:st={duration-.32:.2f}:d=0.32:color=0x101826"
            run(["ffmpeg","-hide_banner","-loglevel","error","-y","-loop","1","-framerate",FPS,"-i",png,
                 "-t",duration,"-vf",vf,"-an","-r",FPS,"-c:v","libx264","-threads","2","-preset","veryfast",
                 "-crf","23","-pix_fmt","yuv420p",clip])
            clips.append(clip)
            (out/f"card-{i+1:02d}.svg").write_text(scene["svg"],encoding="utf-8")
            timeline.append(dict(title=scene["title"],screen_copy=scene["copy"],evidence_ids=scene["evidence_ids"],
                                 start_seconds=offset,duration_seconds=duration))
            offset+=duration
        playlist=work/"concat.txt"
        playlist.write_text("".join(f"file '{p.name}'\n" for p in clips),encoding="utf-8")
        music=work/"music.wav";audio=write(music,style,offset)
        video=out/"episode.mp4"
        run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",playlist,
             "-i",music,"-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","160k",
             "-t",offset,"-movflags","+faststart",video])
        media=probe(video)
        if abs(media["duration_seconds"]-offset)>.15 or abs(media["audio_duration_seconds"]-offset)>.15:
            raise ValueError("audio/video duration mismatch")
        if audio["peak_dbfs"]>-2 or audio["rms_dbfs"]<-35:
            raise ValueError("music amplitude outside prototype headroom bounds")
        qa=dict(status="passed",fictional_fixture=True,narration_enabled=False,publication_enabled=False,
                human_review_required=True,scenes=len(scenes),timeline_seconds=offset,media=media,
                soundtrack=audio,checks=["matching evidence","H.264/AAC","1280x720 30fps",
                "single continuous instrumental track","reading-time scene durations"])
        (out/"qa.json").write_text(json.dumps(qa,indent=2,sort_keys=True)+"\n",encoding="utf-8")
        (out/"timeline.json").write_text(json.dumps(timeline,indent=2)+"\n",encoding="utf-8")
        metadata=dict(title=manifest["title"],series=manifest["series"],as_of=manifest["as_of"],
            disclosure="Synthetic fictional observations, not actual YouTube statistics.",
            observations_sha256=manifest["observations_sha256"],analysis_sha256=manifest["analysis_sha256"],
            audio_mode="instrumental_music",narration_enabled=False,soundtrack_style=style,final_music_approved=False,
            publication_enabled=False,video_file="episode.mp4",thumbnail_file="thumbnail.png",
            video_duration_seconds=media["duration_seconds"])
        (out/"metadata.json").write_text(json.dumps(metadata,indent=2,sort_keys=True)+"\n",encoding="utf-8")
        return qa

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("observations","analysis","manifest","output"): p.add_argument(name,type=Path)
    p.add_argument("--style",choices=STYLES,default="morning")
    a=p.parse_args()
    try:
        print(json.dumps(render(*[json.loads(x.read_text()) for x in (a.observations,a.analysis,a.manifest)],a.output,a.style),indent=2))
    except (ValueError,RuntimeError,TypeError,KeyError,OSError,AttributeError) as exc:
        p.exit(2,f"render error: {exc}\n")
if __name__=="__main__": main()
