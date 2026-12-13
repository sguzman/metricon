"""Render a fictional episode locally; never uploads or fetches data."""
import argparse
import json
import math
import shutil
import subprocess
import tempfile
import textwrap
import wave
from datetime import timedelta
from pathlib import Path

import cairosvg
from broadcast import build as build_storyboard
from editorial import canonical, generate
from metricon import utc

FPS=30
WIDTH,HEIGHT=1280,720
VOICE_RATE=155
PAD_SECONDS=0.65

def command(name):
    path=shutil.which(name)
    if path: return path
    raise RuntimeError(f"required local executable not found: {name}")

def run(args,cwd=None):
    result=subprocess.run([str(x) for x in args],cwd=cwd,text=True,capture_output=True)
    if result.returncode:
        raise RuntimeError(f"command failed ({result.returncode}): {' '.join(map(str,args))}\n{result.stderr[-3000:]}")
    return result.stdout

def wav_duration(path):
    with wave.open(str(path),"rb") as w:
        if w.getnframes()==0 or w.getframerate()==0: raise ValueError("empty narration audio")
        return w.getnframes()/w.getframerate()

def srt_time(seconds):
    ms=max(0,round(seconds*1000))
    h,ms=divmod(ms,3_600_000);m,ms=divmod(ms,60_000);s,ms=divmod(ms,1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def caption_cues(narration,duration,chunk_words=8):
    words=narration.split()
    if not words: raise ValueError("empty narration")
    chunks=[" ".join(words[i:i+chunk_words]) for i in range(0,len(words),chunk_words)]
    total=len(words)
    cues=[];consumed=0
    for chunk in chunks:
        count=len(chunk.split())
        start=duration*consumed/total
        consumed+=count
        end=duration*consumed/total
        lines=textwrap.wrap(chunk,width=42,break_long_words=False,break_on_hyphens=False)
        cues.append((start,end,"\n".join(lines)))
    return cues

def srt_document(cues,offset=0):
    blocks=[]
    for i,(start,end,caption) in enumerate(cues,1):
        blocks.append(f"{i}\n{srt_time(start+offset)} --> {srt_time(end+offset)}\n{caption}")
    return "\n\n".join(blocks)+"\n"

def caption_safe_svg(svg):
    marker='<rect x="64" y="628" width="1152" height="2" rx="0" fill="#344155"/>'
    panel='<rect x="48" y="430" width="1184" height="186" rx="12" fill="#0B111B" opacity="0.97"/><rect x="64" y="430" width="1152" height="2" rx="0" fill="#344155"/>'
    if marker not in svg: raise ValueError("storyboard footer anchor missing")
    return svg.replace(marker,panel+marker,1)

def scene_for(role):
    if role in ("lead","disclosure"): return 0
    if role=="limitations": return 2
    return 1

def probe(path,ffprobe):
    data=json.loads(run([ffprobe,"-v","error","-show_streams","-show_format","-of","json",path]))
    streams=data.get("streams",[])
    video=next((x for x in streams if x.get("codec_type")=="video"),None)
    audio=next((x for x in streams if x.get("codec_type")=="audio"),None)
    if not video or not audio: raise ValueError("render must contain both video and audio")
    if (video.get("codec_name")!="h264" or video.get("width")!=WIDTH or video.get("height")!=HEIGHT or video.get("r_frame_rate")!="30/1"):
        raise ValueError("unexpected video codec or dimensions")
    if audio.get("codec_name")!="aac": raise ValueError("unexpected audio codec")
    duration=float(data["format"]["duration"])
    if not math.isfinite(duration) or duration<=1: raise ValueError("invalid output duration")
    return dict(duration_seconds=round(duration,3),video_codec=video["codec_name"],
                audio_codec=audio["codec_name"],width=video["width"],height=video["height"],
                frame_rate=video.get("r_frame_rate"))

def render(observations,report,manifest,out_dir):
    # Recompute the story from the observations; refuse tampered or non-fictional manifests.
    expected=generate(observations,report,manifest["series"])
    if canonical(expected)!=canonical(manifest) or manifest.get("status")!="draft":
        raise ValueError("manifest is not a matching fictional draft")
    ffmpeg=command("ffmpeg");ffprobe=command("ffprobe")
    tts=shutil.which("espeak-ng") or shutil.which("espeak")
    if not tts: raise RuntimeError("required local executable not found: espeak-ng or espeak")
    out_dir=Path(out_dir).resolve();out_dir.mkdir(parents=True,exist_ok=True)
    work=Path(tempfile.mkdtemp(prefix="metricon-render-"))
    try:
        svgs=[caption_safe_svg(svg) for svg in build_storyboard(observations,report,manifest)]
        pngs=[]
        for i,svg in enumerate(svgs):
            png=work/f"frame-{i+1}.png"
            cairosvg.svg2png(bytestring=svg.encode("utf-8"),write_to=str(png),output_width=WIDTH,output_height=HEIGHT)
            pngs.append(png)
        clip_paths=[];global_cues=[];offset=0.0;segment_durations=[]
        for i,segment in enumerate(manifest["segments"]):
            narration=" ".join(segment["narration"].split())
            if len(narration)>700: raise ValueError("narration segment exceeds 700 characters")
            voice=work/f"voice-{i:03d}.wav"
            run([tts,"-v","en-us","-s",str(VOICE_RATE),"-a","150","-w",voice,narration])
            spoken=wav_duration(voice)
            duration=spoken+PAD_SECONDS
            cues=caption_cues(narration,spoken,7)
            local_cues=[(a,b+0.42,c) for a,b,c in cues]
            global_cues.extend((a+offset,b+offset,c) for a,b,c in local_cues)
            caption=work/f"caption-{i:03d}.srt"
            caption.write_text(srt_document(local_cues),encoding="utf-8")
            frame=pngs[scene_for(segment["role"])]
            clip=work/f"clip-{i:03d}.mp4"
            fade=min(0.18,duration/5)
            video_filter=("zoompan=z='min(zoom+0.00022,1.025)':d=1:s=1280x720:fps=30,"
                          f"fade=t=in:st=0:d={fade:.3f},"
                          f"fade=t=out:st={duration-fade:.3f}:d={fade:.3f},"
                          f"subtitles=caption-{i:03d}.srt:force_style='FontName=DejaVu Sans,FontSize=22,PrimaryColour=&H00EBF3F5,OutlineColour=&H00182610,BorderStyle=3,Outline=1,Shadow=0,MarginV=34,Alignment=2'")
            audio_filter=f"apad=pad_dur={PAD_SECONDS},afade=t=out:st={duration-fade:.3f}:d={fade:.3f},aresample=48000"
            run([ffmpeg,"-hide_banner","-loglevel","error","-y",
                 "-loop","1","-framerate",str(FPS),"-i",frame,"-i",voice,
                 "-vf",video_filter,"-af",audio_filter,"-t",f"{duration:.3f}",
                 "-r",str(FPS),"-c:v","libx264","-preset","veryfast","-crf","23",
                 "-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-ar","48000","-ac","2",
                 "-movflags","+faststart",clip],cwd=work)
            clip_paths.append(clip);segment_durations.append(round(duration,3));offset+=duration
        concat=work/"concat.txt"
        concat.write_text("".join(f"file '{p.name}'\n" for p in clip_paths),encoding="utf-8")
        video=out_dir/"episode.mp4"
        run([ffmpeg,"-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",concat,
             "-c","copy","-movflags","+faststart",video],cwd=work)
        # Global sidecar captions are timed against the concatenated episode.
        captions=out_dir/"captions.srt"
        captions.write_text(srt_document(global_cues),encoding="utf-8")
        shutil.copy2(pngs[0],out_dir/"thumbnail.png")
        media=probe(video,ffprobe)
        expected_duration=sum(segment_durations)
        if abs(media["duration_seconds"]-expected_duration)>max(1.0,len(clip_paths)*0.08):
            raise ValueError("concatenated duration differs from scene timeline")
        qa=dict(status="passed",fictional_fixture=True,publication_enabled=False,
                human_review_required=True,segments=len(clip_paths),caption_cues=len(global_cues),
                segment_durations_seconds=segment_durations,expected_duration_seconds=round(expected_duration,3),
                media=media,checks=["H.264 video","AAC narration audio","1280x720","30 fps target",
                "burned-in captions","dedicated caption safe-area band","SRT sidecar","scene fade transitions","fictional disclosure","source/limitations scene"])
        (out_dir/"qa.json").write_text(json.dumps(qa,indent=2,sort_keys=True)+"\n",encoding="utf-8")
        metadata=dict(title=manifest["title"],series=manifest["series"],as_of=manifest["as_of"],
            disclosure="Fictional synthetic demonstration; not actual YouTube data.",
            narration="Offline eSpeak synthetic voice; provisional QA voice, not final channel voice.",
            observations_sha256=manifest["observations_sha256"],analysis_sha256=manifest["analysis_sha256"],
            video_file="episode.mp4",captions_file="captions.srt",thumbnail_file="thumbnail.png",
            video_duration_seconds=media["duration_seconds"],rendering="FFmpeg H.264/AAC; 1280x720; 30 fps")
        (out_dir/"metadata.json").write_text(json.dumps(metadata,indent=2,sort_keys=True)+"\n",encoding="utf-8")
        return qa
    finally:
        shutil.rmtree(work,ignore_errors=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("observations",type=Path);p.add_argument("analysis",type=Path)
    p.add_argument("manifest",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args()
    try:
        result=render(json.loads(a.observations.read_text()),json.loads(a.analysis.read_text()),
                      json.loads(a.manifest.read_text()),a.output)
        print(json.dumps(result,indent=2,sort_keys=True))
    except (ValueError,TypeError,KeyError,AttributeError,OSError,RuntimeError,subprocess.SubprocessError) as exc:
        p.exit(2,f"render error: {exc}\n")

if __name__=="__main__": main()
