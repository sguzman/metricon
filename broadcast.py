"""Deterministic 16:9 broadcast storyboards, fictional fixtures only."""
import argparse
import html
import json
from pathlib import Path
from editorial import generate, canonical, LABELS, digest
from art_assets import png_data_uri

W,H=1280,720
BG,FG,MUTED="#101826","#F5F3EB","#A6B4C7"
COLORS={"pulse":"#43D9CF","breakout":"#F5B94C","atlas":"#B4A1F8"}
NAMES={"pulse":"THE PULSE","breakout":"BREAKOUT WATCH","atlas":"CULTURAL ATLAS"}

def esc(s):
    return html.escape(str(s),quote=True)

def text(x,y,s,size=32,color=FG,weight=400,anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{esc(s)}</text>'

def rect(x,y,w,h,fill,rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'

def frame(series,as_of,title,desc,body,index):
    accent=COLORS[series]
    scene={"pulse":"city-night","breakout":"coast-dusk","atlas":"town-morning"}[series]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title description">'
            f'<title id="title">{esc(title)}</title><desc id="description">{esc(desc)}</desc>'
            +f'<image href="{png_data_uri(f"scenes/{scene}.png")}" width="{W}" height="{H}" preserveAspectRatio="none"/>'
            +f'<rect width="{W}" height="{H}" fill="{BG}" opacity=".62"/>'
            +f'<image href="{png_data_uri("ui/broadcast-rails.png")}" width="{W}" height="{H}" preserveAspectRatio="none"/>'
            +rect(64,62,12,26,accent,3)
            +'<g font-family="DejaVu Sans, sans-serif">'
            +text(92,86,NAMES[series],27,accent,700)
            +text(1216,86,"FICTIONAL DEMO",24,FG,700,"end")
            +rect(64,110,1152,2,"#344155")
            +body+rect(64,628,1152,2,"#344155")
            +text(64,663,"SYNTHETIC WATCHLIST  /  "+as_of.replace("T"," ").replace("Z"," UTC"),23,MUTED)
            +text(1216,663,f"{index:02d} / 03",23,MUTED,400,"end")+'</g></svg>')

def build(observations,report,manifest):
    series=manifest["series"]
    expected=generate(observations,report,series)
    if canonical(expected)!=canonical(manifest) or manifest["status"]!="draft":
        raise ValueError("only matching fictional draft manifests can be rendered")
    end=manifest["as_of"]; accent=COLORS[series]
    ev={e["id"]:e for e in manifest["evidence"]}
    titles={"pulse":("Three communities.","Different currents."),
            "breakout":("One video.","A closer look at growth."),
            "atlas":("Inside the animation","watchlist.")}
    a,b=titles[series]
    body=text(64,256,a,76,FG,700)+text(64,354,b,70,accent,700)
    body+=text(68,410,"A statistical story from a fictional sample",31,MUTED)
    # Decorative bands are not data: no chart axes or values.
    for i in range(4):
        body+=rect(68+i*30,414+i*7,420+i*90,6,accent if i==0 else "#344155",4)
    cards=[frame(series,end,manifest["title"],manifest["segments"][0]["narration"],body,1)]

    if series=="pulse":
        rows=[]
        for seg in manifest["segments"]:
            if seg["role"]!="cohort": continue
            es=[ev[k] for k in seg["evidence_ids"]]
            ids={e["entity_id"] for e in es}
            cohorts={r["cohort"] for r in report["entities"] if r["id"] in ids and r["kind"]=="channel"}
            if len(cohorts)!=1: raise ValueError("ambiguous cohort")
            rows.append((LABELS[cohorts.pop()],sum(e["delta"] for e in es)/len(es),len(es)))
        label="Average additional views per channel"
    elif series=="atlas":
        rows=[(e["entity_id"].replace("fiction-channel-","Channel "),e["delta"],None) for e in manifest["evidence"]]
        label="Additional views per fictional channel"
    else:
        e=manifest["evidence"][0]
        body=text(64,145,"A 24-hour view-count change",48,FG,700)
        body+=text(64,200,e["entity_id"],32,MUTED)
        rows=[("Previous",e["previous"],None),("Current",e["value"],None)]
        scale=max(v for _,v,_ in rows) or 1
        for i,(name,v,_) in enumerate(rows):
            y=235+i*85
            body+=text(64,y+34,name,30)+rect(320,y,710*v/scale,42,accent if i else "#627286",5)
            body+=text(1216,y+35,f"{v:,}",36,FG,700,"end")
        body+=text(64,405,f"+{e['delta']:,} views  /  +{e['percent']:.1f}%",40,accent,700)
        label=None
    if label:
        if not 1<=len(rows)<=6: raise ValueError("visual template supports at most six rows")
        body=text(64,155,label,42,FG,700)
        scale=max(v for _,v,_ in rows) or 1
        for i,(name,v,n) in enumerate(rows):
            y=165+i*(225//len(rows))
            body+=text(64,y+28,name,30,FG,700)
            if n is not None: body+=text(64,y+61,f"n = {n}",23,MUTED)
            body+=rect(510,y+2,550*v/scale,38,accent,5)+text(1216,y+32,f"{v:,.0f}",36,FG,700,"end")
        body+=text(64,410,"Common 24-hour window  /  zero-based bars",24,MUTED)
    desc="; ".join(f"{name}: {v:,.1f} views"+(f", {n} channels" if n is not None else "") for name,v,n in rows)
    cards.append(frame(series,end,"Statistical evidence",desc,body,2))
    start=manifest["evidence"][0]["previous_at"]
    body=text(64,170,"Read the numbers in context.",48,FG,700)
    for i,line in enumerate(["Source: Metricon deterministic fictional observations",
                            "Window start: "+start.replace("T"," ").replace("Z"," UTC"),
                            f"Evidence records: {len(ev)}  /  human review required",
                            "Views are not unique viewers.",
                            "Selected sample; no platform-wide inference."]):
        body+=text(64,245+i*42,line,28,FG if i<3 else MUTED)
    # Analysis fingerprint remains in metadata and machine-readable evidence.
    cards.append(frame(series,end,"Source and limitations",manifest["segments"][-1]["narration"],body,3))
    return cards

def write_storyboard(out, observations,report,manifest):
    cards=build(observations,report,manifest)
    out.mkdir(parents=True,exist_ok=True)
    for i,svg in enumerate(cards,1):
        (out/f"{i:02d}.svg").write_text(svg,encoding="utf-8")
    # Local browser-only motion study. No network, no autoplay; reduced motion respected.
    (out/"index.html").write_text("""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Metricon fictional storyboard</title><style>
body{background:#101826;color:#F5F3EB;font:1rem sans-serif;margin:0 auto;max-width:1280px;padding:16px}
img{width:100%;height:auto;display:block}button{font:inherit;padding:.6em;margin:.4em}
button:focus-visible{outline:3px solid #43D9CF}img.enter{animation:enter .35s ease-out}
@keyframes enter{from{opacity:.3;transform:translateY(6px)}to{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){img.enter{animation:none}}
</style><h1>Fictional storyboard</h1><img id="frame" src="01.svg" alt="Opening card">
<button id="prev">Previous</button><button id="next">Next</button><p id="status" aria-live="polite">1 / 3</p>
<script>let i=0;const names=["Opening card","Statistical evidence card","Source and limitations card"];
const img=document.getElementById("frame");function show(){img.classList.remove("enter");void img.offsetWidth;
img.src="0"+(i+1)+".svg";img.alt=names[i];img.classList.add("enter");document.getElementById("status").textContent=(i+1)+" / 3";}
document.getElementById("prev").onclick=()=>{i=(i+2)%3;show()};document.getElementById("next").onclick=()=>{i=(i+1)%3;show()};
</script></html>""",encoding="utf-8")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("observations","analysis","manifest","output"):
        p.add_argument(name,type=Path)
    a=p.parse_args()
    try:
        write_storyboard(a.output,*[json.loads(x.read_text()) for x in (a.observations,a.analysis,a.manifest)])
    except (ValueError,TypeError,KeyError,AttributeError,OSError) as exc:
        p.exit(2,f"error: {exc}\n")

if __name__=="__main__": main()

