"""Build local audit review pages from the existing fictional engine."""
from pathlib import Path
import argparse
import html
from metricon import fixture, analyze
from editorial import generate, LABELS

AS_OF = "2026-01-04T00:00:00Z"
CSS = """
*{box-sizing:border-box}body{margin:0;background:#101826;color:#f5f3eb;font:17px/1.55 system-ui,sans-serif}a{color:#43d9cf}
header,main,footer{max-width:1120px;margin:auto;padding:24px 32px}header{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;border-bottom:1px solid #35495f}
nav a{margin-right:16px}h1{font-size:42px;line-height:1.15;margin:12px 0}h2{font-size:23px;margin:8px 0}
.muted,small{color:#b2c0cf}.tag{font-size:14px;font-weight:700;letter-spacing:.1em;color:#43d9cf}
.notice{border:1px solid #987944;background:#382f24;padding:12px 18px;border-radius:9px;color:#ffe1a9;margin:18px 0}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:20px 0}.panel{background:#182638;border:1px solid #35495f;border-radius:12px;padding:20px}
.num{font-size:36px;font-weight:700;color:#43d9cf}.bar{height:12px;background:#304359;border-radius:3px;overflow:hidden}.fill{height:100%;background:#43d9cf}
footer{border-top:1px solid #35495f;font-size:14px}.legal{max-width:920px}
@media(max-width:700px){.grid{grid-template-columns:1fr}header,main,footer{padding:18px}h1{font-size:32px}}
"""
def page(title,body,legal=False):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)} · Metricon</title><style>{CSS}</style></head><body>
<header><div><strong>METRICON</strong><div class="muted">Independent YouTube activity observatory</div></div><nav><a href="index.html">Overview</a><a href="dashboard.html">Analytics demo</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></nav></header>
<main class="{'legal' if legal else ''}">{body}</main>
<footer>Independent prototype; not affiliated with YouTube or Google. <a href="https://www.youtube.com/t/terms">YouTube Terms</a> · <a href="https://policies.google.com/privacy">Google Privacy Policy</a> · <a href="https://github.com/sguzman/metricon">Source repository</a></footer></body></html>"""

def build(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    obs=fixture();report=analyze(obs,AS_OF)
    manifests={s:generate(obs,report,s) for s in ("pulse","breakout","atlas")}
    assert all(m["status"]=="draft" for m in manifests.values())
    v=manifests["breakout"]["evidence"][0]
    atlas=manifests["atlas"]["evidence"];lo=min(e["delta"] for e in atlas);hi=max(e["delta"] for e in atlas)
    rows=sorted(report["cohorts"],key=lambda r:-r["mean_channel_view_delta_per_day"])
    top=max(r["mean_channel_view_delta_per_day"] for r in rows)
    bars="".join(f'<p>{html.escape(LABELS[r["cohort"]])} <strong>{r["mean_channel_view_delta_per_day"]:,.0f}</strong> · n={r["eligible_channels"]}</p><div class="bar"><div class="fill" style="width:{100*r["mean_channel_view_delta_per_day"]/top:.1f}%"></div></div>' for r in rows)
    notice='<div class="notice"><strong>FICTIONAL DATA / REVIEW DEMO</strong> — no YouTube API requests, live statistics, account access or uploads.</div>'
    home=f"""<div class="tag">REVIEW PROTOTYPE</div><h1>The weather report for YouTube.</h1><p class="muted">Metricon is the engineering project for an independent audiovisual publication about creator activity and creative communities.</p>{notice}
<div class="grid"><section class="panel"><h2>The Pulse</h2><p>Compare current activity across disclosed watchlists.</p></section><section class="panel"><h2>Breakout Watch</h2><p>Explain notable video growth with observed counts and independent calculations.</p></section><section class="panel"><h2>Cultural Atlas</h2><p>Explore variation within selected creative communities.</p></section></div><h2>Review the working fictional analytics</h2><p><a href="dashboard.html">Open the analytics demonstration</a> · <a href="privacy.html">Privacy notice</a> · <a href="terms.html">Terms of use</a></p><p class="muted">The production collector and publication capabilities remain disabled. This review surface is not a live API client.</p>"""
    attribution = '<section class="panel" style="margin-top:24px"><p class="muted">Planned data source (live integration disabled)</p><a href="https://www.youtube.com/" style="display:inline-block;background:white;padding:12px 20px;border-radius:4px"><img src="youtube-api-attribution.png" alt="Developed with YouTube" style="height:36px;width:auto;display:block"></a><p class="muted">Review data are fictional; this link identifies the planned platform, not a live data feed.</p></section>' if (out/"youtube-api-attribution.png").is_file() else ""
    home += attribution
    dash=f"""<div class="tag">ANALYTICS / INDEPENDENT CALCULATIONS</div><h1>Selected watchlist activity</h1>{notice}<p class="muted">As of {AS_OF} · matched 24-hour comparison · synthetic fixture</p>
<div class="grid"><section class="panel"><div class="muted">Observed channels</div><div class="num">{sum(r["observed_channels"] for r in rows)}</div></section><section class="panel"><div class="muted">Breakout view change</div><div class="num">+{v["delta"]:,}</div><small>{v["previous"]:,} → {v["value"]:,} views</small></section><section class="panel"><div class="muted">Animation sample range</div><div class="num">{lo:,}–{hi:,}</div><small>Additional views per channel</small></section></div>
<section class="panel"><h2>Average additional views per channel</h2>{bars}<p class="muted">Calculated independently from fictional observations. Counts are not unique viewers; selected watchlists are not platform-wide estimates.</p></section>"""
    privacy="""<div class="tag">PROTOTYPE POLICY · 15 DECEMBER 2026</div><h1>Privacy notice</h1><p>This prototype uses only fictional observations. It does not access YouTube API Services, Google account credentials, viewer information or private analytics. No live collection, sale of data, tracking scripts or publication is implemented in this demo.</p><h2>Proposed future use</h2><p>Subject to authorization, the collector would access necessary public identifiers, counts and minimal metadata via YouTube API Services. Proposed trial retention is seven days; longer statistical history requires permission. No public API payload archive is planned.</p><h2>Deletion and access</h2><p>The mock database implements access-time expiration and deletion. Production revocation, backup and export deletion are not yet implemented. For privacy, correction or deletion requests, contact <a href="mailto:guzmansalv@gmail.com">guzmansalv@gmail.com</a>. Please do not send credentials. No live data exists to delete in this demo.</p><h2>Related policies</h2><p><a href="https://policies.google.com/privacy">Google Privacy Policy</a> · <a href="https://developers.google.com/youtube/terms/api-services-terms-of-service">YouTube API Services Terms</a>. This public demonstration is hosted by GitHub; see <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a> for its processing of visitor information. Metricon adds no analytics scripts or cookies. Contact correspondence is used to respond to requests. The proposed future controls described above are not deployed live controls.</p>"""
    terms="""<div class="tag">PROTOTYPE POLICY · 15 DECEMBER 2026</div><h1>Terms of use</h1><p>Metricon is an independent experimental project. The review demo contains fictional information, not statements about real creators. No live service, sign-in or paid subscription is offered.</p><h2>YouTube terms</h2><p>Use of this demonstration is subject to these terms. Users of any future YouTube API client must also agree to the <a href="https://www.youtube.com/t/terms">YouTube Terms of Service</a>. The client must comply with the applicable API terms and policies. Metricon is not affiliated with YouTube or Google.</p><h2>Use and limitations</h2><p>Independent analytics are not official YouTube statistics. Coverage is limited; future estimates are not guarantees. Do not use the service for harassment or unlawful purposes. Third-party rights remain with their owners.</p><p>Operated by the independent Metricon project maintainer. Contact: <a href="mailto:guzmansalv@gmail.com">guzmansalv@gmail.com</a>. These terms describe the fictional review prototype only, effective 15 December 2026. Any live service requires a separate policy update.</p>"""
    for name,title,body,legal in (("index","Overview",home,False),("dashboard","Analytics demo",dash,False),("privacy","Privacy notice",privacy,True),("terms","Terms of use",terms,True)):
        (out/(name+".html")).write_text(page(title,body,legal),encoding="utf-8")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("output",type=Path);build(p.parse_args().output)
