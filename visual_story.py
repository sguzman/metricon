"""Self-contained visual stories. No speech, no caption dependence."""
import math
import textwrap
from broadcast import text, rect, esc, COLORS, NAMES, FG, MUTED, BG, LABELS
from editorial import generate, canonical
from art_assets import png_data_uri

def reading_time(copy):
    return max(8,min(20,math.ceil(len(copy.split())/2.4+3)))

def wrap_copy(copy,width=49):
    lines=textwrap.wrap(copy,width=width,break_long_words=False,break_on_hyphens=False)
    if any(len(line)>width for line in lines) or len(lines)>6:
        raise ValueError("card text exceeds layout budget")
    return lines

def lines(copy,x,y,size=32,width=49,color=FG):
    return "".join(text(x,y+i*(size+12),line,size,color) for i,line in enumerate(wrap_copy(copy,width)))

def canvas(series,as_of,heading,description,body,index,total):
    accent=COLORS[series]
    scene={"pulse":"city-night","breakout":"coast-dusk","atlas":"town-morning"}[series]
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720" role="img">'
            +f'<title>{esc(heading)}</title><desc>{esc(description)}</desc>'
            +f'<image href="{png_data_uri(f"scenes/{scene}.png")}" width="1280" height="720" preserveAspectRatio="none"/>'
            +'<rect width="1280" height="720" fill="#101826" opacity=".62"/>'
            +f'<image href="{png_data_uri("ui/broadcast-rails.png")}" width="1280" height="720" preserveAspectRatio="none"/>'
            +'<g font-family="DejaVu Sans, sans-serif">'
            +rect(64,55,12,26,accent,3)+text(92,80,NAMES[series],28,accent,700)
            +text(1216,80,"FICTIONAL DEMO",25,FG,700,"end")+rect(64,106,1152,2,"#344155")
            +text(64,173,heading,43,FG,700)+body
            +rect(64,625,1152,2,"#344155")
            +text(64,666,"SYNTHETIC WATCHLIST  /  "+as_of.replace("T"," ").replace("Z"," UTC"),24,MUTED)
            +text(1216,666,f"{index}/{total}",24,FG,700,"end")
            +rect(64,689,1152,5,"#344155",2)+rect(64,689,1152*index/total,5,accent,2)
            +'</g></svg>')

def build(observations,report,manifest):
    expected=generate(observations,report,manifest["series"])
    if canonical(expected)!=canonical(manifest) or manifest["status"]!="draft":
        raise ValueError("only a matching fictional draft may render")
    series=manifest["series"];accent=COLORS[series]
    ev={e["id"]:e for e in manifest["evidence"]}
    entries=[]
    def add(title,copy,body,refs=(),duration=None):
        if any(x not in ev for x in refs): raise ValueError("unresolved evidence")
        entries.append(dict(title=title,copy=copy,body=body,evidence_ids=list(refs),
                            seconds=duration or reading_time(title+" "+copy)))
    def note(copy,y=540):
        return lines(copy,64,y,30,62,MUTED)
    def bars(rows,y=245):
        max_value=max(v for _,v,_ in rows) or 1
        body=""
        for i,(name,v,detail) in enumerate(rows):
            top=y+i*92
            body+=text(64,top+25,name,29,FG,700)
            if detail: body+=text(64,top+55,detail,23,MUTED)
            body+=rect(510,top,535,38,"#283547",4)+rect(510,top,535*v/max_value,38,accent,4)
            body+=text(1216,top+31,f"{v:,.0f}",36,FG,700,"end")
        return body

    openers={"pulse":("Current conditions","Three fictional communities. One common observation window."),
             "breakout":("Breakout watch","A fictional video crosses our growth screen."),
             "atlas":("Community focus","A closer look at three fictional animation channels.")}
    heading,copy=openers[series]
    add(heading,copy+" Synthetic data demonstration; not actual YouTube statistics.",
        lines(copy,64,285,47,39)+rect(64,440,780,3,accent)+text(64,506,"24-hour observation window",31,MUTED)
        +text(64,553,"Synthetic data demonstration",28,FG),duration=10)
    if series=="pulse":
        rows=[]
        for seg in manifest["segments"]:
            if seg["role"]!="cohort": continue
            refs=seg["evidence_ids"];ids={ev[k]["entity_id"] for k in refs}
            cohort={r["cohort"] for r in report["entities"] if r["kind"]=="channel" and r["id"] in ids}
            if len(cohort)!=1: raise ValueError("ambiguous cohort")
            rows.append((LABELS[cohort.pop()],sum(ev[k]["delta"] for k in refs)/len(refs),f"{len(refs)} channels"))
        refs=list(ev)
        add("Activity by watchlist","Average additional views per channel in 24 hours. "+"; ".join(f"{n}: {v:,.0f}, {d}" for n,v,d in rows),
            text(64,218,"Average additional views per channel",27,MUTED)+bars(rows)+note("Same 24-hour window; selected watchlists only.",570),refs,14)
        gap=max(v for _,v,_ in rows)-min(v for _,v,_ in rows)
        copy="Difference between highest and lowest watchlist averages. This compares selected channels, not entire communities."
        add("The activity gap",f"{gap:,.0f} views per channel. "+copy,
            text(64,340,f"{gap:,.0f}",116,accent,700)+text(64,403,"views per channel",37,FG)+lines(copy,64,490,32,60),refs)
    elif series=="breakout":
        e=next(iter(ev.values()));refs=list(ev)
        add("View-count movement",f"{e['entity_id']}: {e['previous']:,} to {e['value']:,} views in 24 hours.",
            text(64,217,e["entity_id"],27,MUTED)+bars([("Previous",e["previous"],None),("Current",e["value"],None)],245)
            +text(64,508,f"+{e['delta']:,} views     +{e['percent']:.1f}%",49,accent,700),refs,12)
        copy="A small starting count can make an increase look large in percentage terms. Crossing this screen is not proof of unusual historical growth."
        add("Put growth in perspective",copy,lines(copy,64,285,44,47),refs)
    else:
        refs=list(ev);rows=[(e["entity_id"].replace("fiction-channel-","Channel "),e["delta"],None) for e in ev.values()]
        add("Inside the animation watchlist","Additional views per fictional channel. "+"; ".join(f"{n}: {v:,}" for n,v,_ in rows),
            text(64,218,"Additional views in the common 24-hour window",27,MUTED)+bars(rows)+note("Three fictional channels; not the entire community.",570),refs,14)
        lo=min(v for _,v,_ in rows);hi=max(v for _,v,_ in rows)
        copy="The range describes variation inside the selected watchlist. It does not explain creative styles or recommendation behavior."
        add("Variation within the sample",f"{hi-lo:,} views spread, from {lo:,} to {hi:,}. "+copy,
            text(64,335,f"{lo:,} – {hi:,}",88,accent,700)+text(64,400,f"{hi-lo:,} views spread",38,FG)+lines(copy,64,485,32,60),refs)
    start=manifest["evidence"][0]["previous_at"].replace("T"," ").replace("Z"," UTC")
    copy="Source: deterministic fictional observations. Views are not unique viewers. This selected sample is not representative of YouTube. No forecast or causal claim."
    add("Sources and limitations",copy+" Window starts "+start,
        text(64,240,"Source: deterministic fictional observations",31,FG)
        +text(64,296,"Window start: "+start,28,MUTED)
        +lines("Views are not unique viewers. Selected sample; no platform-wide inference. No forecast or causal claim.",64,380,37,53),
        list(ev),12)
    for i,e in enumerate(entries,1):
        e["svg"]=canvas(series,manifest["as_of"],e["title"],e["copy"],e.pop("body"),i,len(entries))
    return entries

