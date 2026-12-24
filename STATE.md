# Project state

Updated 2026-12-12. C00 complete. Verified main at 319238874d25482f1a13fa1c354ca902e0b41c55, non-truncated tree containing all 10 intended files, and parsed pilot configuration with every live capability disabled. No runtime code or tests yet. Repository initialized from empty; no existing files overwritten.

C01 triage complete: 15 repository roots and 13 README excerpts inspected; official policy and quotas rechecked; source feasibility decision and unsubmitted application draft recorded. No legacy payloads or code imported. See docs/c01-inventory.md, docs/c01-source-feasibility.md, docs/c01-application-draft.md. C01 commit e247f777 verified on main with all five changed files read back.

C02 complete: Python tests, CLI smoke and x86_64-linux nix flake check passed in CI run 49043849740. Lockfile artifact 16646478356 downloaded; ZIP SHA-256 matched reported digest 1c2c554d085105d354049a6fb073db8d7931567f73b632224f58db0a394581b7. Exact extracted lockfile persisted. Pinned persistence CI later passed in run 49045199045; aarch64 not built.

C03 complete: 22 Python tests and x86_64-linux Nix check passed in run 49048319149 on bdaf3c0; generated episode artifact 16648636504 downloaded, SHA-256 matched 46dc8bcbd93c0e4ac11eccc9f6e15b13e76f77884cbd48dba3461fbcf8482f7b, all three manifests parsed and narration inspected. Pulse has 9 evidence references / 7 segments; Breakout 1 / 5; Atlas 3 / 8. All draft; no publication. Pinned lockfile CI run 49045199045 also passed; aarch64 remains unverified.

C04 storyboard prototype complete: CI run 49053185677 passed; artifact 16650377152 downloaded and SHA-256 verified (f8d8aa42955d36a172536898f7de7fa572988aa16c38d24b406358a1ff77af2e). All nine SVG frames rasterized using CairoSVG at 400×225 and inspected in a 1200×675 montage. No obvious clipping or overlap; small footer text needs refinement for mobile. Browser motion interaction and font packaging not independently tested. The Upload Current remains provisional, not adopted.

C05 historical technical prototype verified: Python and x86_64-linux Nix jobs passed in CI run 49056068504 on 4343a86. Final artifact 16652175172 downloaded; ZIP SHA-256 matched c9f304921b736c1aaf41dd487dce8e9955598e27676a77a1aa83777bf287f909. Three videos verified: Pulse 64.116s, Breakout 54.134s, Atlas 66.138s; H.264/AAC, 1280×720, 30fps. 22/17/19 caption cues; burned captions and SRT sidecars. FFmpeg volume analysis: mean about -21dB, peaks -2.4 to -2.8dB. Contact sheet extracted and inspected; caption collisions corrected with a reserved lower band. These are fictional, synthetic-eSpeak prototypes, not channel-ready voice or published content.

## C05-R verified
Python and x86_64-linux Nix CI both passed in run 49063915017 on 764fd4b. All 33 tests passed. Video artifact 16654714164 SHA-256 939df702f5de3a5fc5e4b6ea486d1a9416219dc5515edc7151cb039eac1b8bb5 and auditions artifact 16655241993 SHA-256 d838ea59ef9336215c38ea743bf51b97dd6b8eb9ee042a46987d3d12e71b14c2 were downloaded and digests matched. Independently probed all six media files: Pulse 48s, Breakout 49s, Atlas 51s; each H.264 1280x720 30fps plus stereo AAC of matching duration; all three M4A auditions 24s stereo AAC. Decoded mean volumes -16.3 dBFS (videos), -16.4 to -16.5 dBFS (auditions); sample peaks -3.6 dBFS for all six. Extracted video midpoint frames for all four scenes per pilot, assembled and visually inspected a 1280x612 contact sheet: no obvious overlap/clipping at sampled frames; visible evidence, source/limitations and fictional labels. No speech generation active. Subjective sound quality, mobile readability, full-length editing feel and final track selection remain owner QA; no claim of listening evaluation. ARM64 untested.

## C05-R2 tranche A — verified and creative direction accepted
Python and x86_64-linux Nix CI passed in run 49125301163 on 5e1cecc; 38 tests passed. Artifact 16680728166 (4,543,197 bytes) downloaded, SHA-256 verified: 283b2f8fa929ee64b6ab1915908d657673f3c825a5fac67e5f54f1d19fb77d6b. Independently probed MP4: 48 seconds, 1440 frames, H.264 1280x720 at 30fps, stereo AAC 48 seconds. Decoded audio mean -16.3 dBFS, peak -3.6 dBFS. Original Morning Current preserved, no speech. Independently decoded pairs of frames 0.5 seconds apart at 4, 15.5, 29, 41.5 seconds. In unobstructed right-hand city region x800–1279/y155–639, percentage of pixels with maximum RGB channel difference >8: 3.11%, 5.42%, 3.69%, 7.90%. This confirms actual encoded background changes in each sampled hold, not aesthetic quality. Inspected four renderer preview frames: legible sampled HUD, no obvious overlap, exact fixture values 960/560/160 and gap 800, source/coverage and simulated city/time/weather labels visible. Simple procedural city art, one persistent camera view and left-hand HUD panel remain limitations; full-motion aesthetic and mobile readability require owner review. ARM64 unverified.

Owner liked prior instrumental sketches but rejected slideshow presentation. M01–M04 implemented and technically verified for one flagship Pulse pilot. At tranche A close, M02 Coastal Dusk and Bright Morning Downtown were design-only. Owner review, 2026-12-13: enthusiastically accepted the living animated backdrop with a separate HUD information layer as the desired visual grammar. Owner noted the Pulse prototype does not yet show all desired information, and recognized the distinct programming targets as the way to broaden coverage. This approves the flagship creative direction and releases M05, not final content coverage, a public brand, a specific final soundtrack, real-data permissions, or publication.

## M05 — technically verified; owner reviewed
M05 bounded expansion: preserve the accepted Pulse pilot; implement Coastal Dusk and Bright Morning Downtown as distinct continuously animated environments; adapt the HUD to the existing evidence-linked Breakout Watch and Cultural Atlas manifests. Use the existing original instrumental tracks provisionally, no narration. Render and verify those two pilots and batch creative QA. Keep all city/time/weather labels simulated and all observations fictional. Do not add new editorial series, live data acquisition, actual forecasts, or publishing in M05. The broader programming slate remains queued/gated as previously defined. Implementation: environments.py and living_more.py provide Coastal Dusk/Breakout (Coastal Air) and Morning Downtown/Atlas (Blue Hour); original Pulse code unchanged. See docs/m05-expanded-living.md. Initial CI run 49131188241 failed the motion gate (42/43 Python tests passed; exposed background change 0.247%, threshold 0.5%; rendering skipped). Strengthened cloud/water movement, morning depth drift, wind-driven flags and foliage animation; retained threshold and added diagnostic context. Run 49132641696 on e248711: Python and x86_64-linux Nix passed, 43 tests passed. Artifact 16683976862 downloaded; SHA-256 matched 09216143eefdacc9fd8aafffb02a0984cd1206e10be32c033382472936754f51. Independently probed both MP4s: Breakout 49s/1470 frames, Atlas 51s/1530 frames, H.264 1280x720 30fps and matching stereo AAC duration. Decoded midpoint pairs 0.5s apart in unobstructed city regions: Breakout 3.486%, 3.626%, 4.327%, 2.987%; Atlas 9.890%, 11.581%, 4.018%, 1.239% of pixels changed by >8 RGB levels. All eight exceed unchanged 0.5% threshold. Inspected 16 decoded frames in contact sheet: no obvious overlap, correct numerical values and fictional/simulated labels visible. Audio synthesis reports peak -3.61 dBFS; subjective listening and full motion quality not independently evaluated. Simple procedural art and fixed panel compositions remain limitations. ARM64 unverified. 

## C06 fixed-camera correction — technically verified
Owner review 2026-12-13: enthusiastically accepted Breakout and Atlas visuals/music and the living HUD grammar; broader information coverage is expected in later programming targets. Rejected parallax/camera motion: buildings must not move. Fixed viewpoint for every environment, architecture, skyline, mountains, roads, rails, poles and tree trunks stationary; birds, people, vehicles, boats, water, clouds, precipitation, wind-driven foliage/flags, lights and HUD may move independently. No zoom, pan, drift or parallax. Preserve accepted palettes, songs, HUD, evidence and pacing.
CI run 49137588952 on 3b9b784: Python and x86_64-linux Nix passed, 46 tests. Camera-transform source regression and stationary anchor pixel regression passed, along with independent ambient motion checks. Downloaded artifacts 16685902742 (Pulse) and 16685778441 (expanded), both SHA-256 matched the CI metadata (bd8300225632f0961701e142506dc52d2faacc7f5ae4cc056c830f5c8bfc0e44 and 95fb4647257bb20d36ed421e7adfb16962870849bd40f167b4b773d73d385c7c respectively). Independently decoded all three MP4s: 48/49/51 seconds, 1440/1470/1530 frames, matching H.264 and stereo AAC durations. Exposed-region pixel changes >8 RGB levels at midpoint pairs 0.5s apart: Pulse 3.129/5.431/3.820/7.959%, Breakout 3.455/3.662/4.369/2.988%, Atlas 2.811/1.488/4.405/1.366%. All twelve exceed 0.5%. Visually inspected 12 decoded midpoint frames in a contact sheet, buildings retain positions, HUD values and disclosures visible. This is sampled verification, not exhaustive frame analysis or subjective listening. Soundtrack, HUD and editorial code unchanged; cyclists added to Morning. ARM64 remains unverified.

## C06 — fictional audiovisual prototype accepted
Owner review 2026-12-13: accepted the corrected stationary-camera visuals and overall audiovisual direction. Minor defect: morning-city bicycles look poor and riders are not recognizable. Queue a localized bicycle/rider sprite correction for the next visual maintenance pass; not a blocker for fictional prototype acceptance. No approval of live data acquisition, final brand, license, upload or launch.
## In progress — C07-A permission readiness
Owner authorized continuation; official policies rechecked and bounded preparatory roadmap recorded in docs/c07-readiness.md. A01 complete. A02 implemented: offline-only SQLite acquisition contract, persistent mock quotas, seven-day expiry, cascade deletion, null normalization and fail-closed configuration. See docs/c07-a02-storage.md. Verified CI run 49146438024 on 85e836d: all 60 Python tests passed, including 14 acquisition tests; x86_64-linux Nix full pipeline passed. No live requests or credentials. ARM64 unverified. A02 complete. A03 draft evidence pack prepared in docs/c07-a03-evidence.md, including seven-program formulas, retention and privacy proposals, synthetic screenshot artifact references and unresolved controls. A04 authorized for project setup and application preparation. Batch 1 owner instructions issued: dedicated Google Cloud project and YouTube Data API v3 enablement only. Owner screenshots confirm dedicated project Metricon (metricon-observatory) created, YouTube Data API v3 enabled. API page crop does not show project selector; reconfirm selected project before key creation. Batch 2: inspect actual quotas, create standard API key restricted to YouTube Data API v3 only, no service account binding. Keep key in owner's password vault; no chat/Git or API calls. Application/IP restriction to be set when collector host/egress is established; do not use key before that review. No billing, extra quota, application submission or collection. Batch 2 owner screenshots and confirmation: general queries 10,000/day; search 100/day; video batch get stats 10,000/day; uploads 100/day. Per-minute quotas shown: general 1,800,000; search 100; video batch get stats 600; uploads 100; general per-user 180,000. Standard key named Metricon Collector created, restricted to YouTube Data API v3, unbound to service account; application restriction None pending host review. Owner confirmed storage in password vault; secret not supplied to assistant or repository. Key not tested. No actual requests or extra quota. Batch 3: obtain nonsecret numeric Cloud project number and inspect official audit form. Official form https://support.google.com/youtube/contact/yt_api_form requires project number, primary access URL, public privacy policy URL, applicant contact details and review demo or end-to-end screencast for an internal tool. Request-type choices shown are additional quota audit or requested re-audit; neither currently accurately describes our request. Do not misrepresent request or submit; determine proper amendment-only route with owner reviewing form. Privacy policy and demo evidence require further preparation. Owner confirmed Cloud project number 924882857135 and audit form Section 1 screenshot. Request options are quota increase or requested re-audit; neither literally matches current situation. Official developer policies and derived-metrics policy rechecked 2026-12-13: standard quota-extension form is expressly the analytics amendment route; Section 5 Analytics & Reporting accepts amendment terms. Prepare truthful application via that route, inspect subsequent sections before selecting a final request type or submitting. No quota increase assumed or requested yet. Owner requires durable watchlist and statistical state to avoid repeated search/discovery. See docs/c07-watchlist-persistence.md and docs/c07-a04-setup.md. All live flags remain false. Application submission, credentials, actual collection and publication still require separate authorization and applicable permission.

## Decisions
- User chose Metricon as repository name only; public channel name unset.
- User wants YouTube's current conditions, predictions, activity, subcultures, breakout stories, fastest climbers, possible leaderboards.
- Proposed English-first scope, 60-channel cap, three initial communities, editorial series, visual palette, cadence and Python/FFmpeg/Nix direction are reversible draft defaults, not final owner approvals.
- General media project and GitHub template idea parked.
- License undecided; public visibility is not an open-source license.
- No live data acquisition, paid services, publication, credential changes or schedule active. No policy amendment approved. Fictional narrated video artifacts exist as historical technical evidence; no real metrics.
- Music-first soundscape is owner-directed. Spoken narration remains undecided and off by default; any future voice is subject to owner approval.

## Resume instructions
Read README, charter, roadmap, data policy and this file. Do not start live collection or publication by interpreting "continue" as approval of a gated action. Record completed, pending, blocked and unverified work; include evidence links and next action. Keep secrets, real API payloads and private creator data out of Git.

## 2026-12-15 A04 recovery
User wants to finish account/form tasks with minimal human QA and unreliable connection; no session-dependent steps. Official form rechecked. Field-by-field recovery worksheet at docs/c07-a04-form-worksheet.md; privacy and terms drafts at docs/c07-privacy-draft.md and docs/c07-terms-draft.md. Required public notice/contact, reviewable homepage and accurate evidence remain outstanding. User has not submitted; no live capabilities enabled. Next: finalize evidence and contact, then one submission pass; don't ask for repeat screenshots of known fields.

## 2026-12-15 — Section 5 settings complete
Owner confirms project count, usage volume and four endpoints selected. No repeated screenshot needed. Section 5 uploads remain outstanding; other sections not confirmed. Repository has Pages disabled. Next: produce reviewable fictional analytics demonstration, public privacy notice/contact and terms, genuine evidence screenshots. No submission or live collection yet. Do not request further form navigation until materials are ready.

Review-site source committed in aeb74299: four linked local pages generated from actual fictional fixture analysis, including draft privacy and terms. Screenshot workflow added; verification pending. Local browser screenshots are not evidence of deployed public URLs. Public hosting and confirmed privacy contact still missing; no API calls, publication or form submission. Next verify workflow then finish public review materials.

## Review demo verified; hosting preparation
CI run 49606491912 passed; artifact 16912091223 downloaded and archive SHA-256 matched 11a666831d0c49dd0f8c08fbd5aae4a401758340a0ecd37d0ac2039771e5ac09. Contains four HTML pages and four local browser screenshots. Local evidence is not a public deployed site. Added manual-dispatch GitHub Pages workflow, isolated from normal CI and all live data. Pages currently disabled; owner must enable Actions as Pages source. A monitored privacy contact and owner confirmation of actual prototype terms are still required before submission-ready pages. No Google form changes, submission, real collection or production launch. Batch these two owner decisions together; no aesthetic QA.

## Public review deployment
Owner explicitly supplied public privacy contact guzmansalv@gmail.com and enabled GitHub Actions Pages source; repository has_pages=true verified. Prototype-only privacy/terms updated with contact, hosting disclosure and scope; future live-policy controls remain unimplemented. Deployment triggered by scoped push, with post-deployment Chromium screenshots and printed terms PDF. Browser chrome absent in automated evidence; if explicitly required by Google, actual address-bar screenshots will still be needed. No live collection, account changes or Google submission. Next check deployment and evidence job, verify public URLs and package files. Do not ask for repeat form settings.

## 2026-12-15 — Public review evidence verified
Deployment/evidence CI 49653363183 and local review CI 49653362812 passed on fa916617. Public review URLs: https://sguzman.github.io/metricon/ ; https://sguzman.github.io/metricon/privacy.html ; https://sguzman.github.io/metricon/terms.html ; https://sguzman.github.io/metricon/dashboard.html . Evidence ZIP https://github.com/sguzman/metricon/actions/runs/49653363183/artifacts/16933995668 (535928 bytes, SHA-256 a247a3f79d5565af8d503b3b0735263e9da26d532a391698254cde95b09416e6), downloaded and hash verified. Actual 1440x1000 Chromium screenshots index.png, privacy.png, dashboard.png, terms.png and one-page terms.pdf inspected; no obvious clipping, fictional labels and privacy contact visible. Browser chrome absent; homepage names YouTube in text but does not display official logo. If Google insists on address bar or official branding evidence, additional compliant captures/branding review needed. No live client or actual API operations claimed. Owner can now upload the four evidence files and complete remaining form fields using worksheet, accurately disclose synthetic prototype, review attestations personally, and submit only if truthful and required fields satisfied. Section 2–4 completion not confirmed. Section 6 may require supplementary materials; no fabricated evidence. No actual submission or permissions confirmed. Live flags remain false.

## 2026-12-22 — Offline maintenance and forecasting
Owner submitted the Google form; the acknowledgment offered withdrawal only if upload advice solved the issue. No withdrawal or approval recorded. Google review remains pending.
Owner authorized the three offline tasks. Revised the morning bicycle/rider sprite, added one-step walk-forward forecasts and empirical interval evaluation, and added playlistItems.list to the mock quota bucket. See docs/offline-forecast-and-maintenance.md. Local targeted tests passed. Full local discovery used an import-only CairoSVG stub because this environment lacks CairoSVG; require the normal Nix CI check for full dependency verification. Live collection and publishing remain disabled. The gated C07 trial and later campaigns remain pending.

### Fixture integration follow-up
The previous forecast tests used hand-written sequences. Added forecast_fixture.py and integration tests against the built-in fictional observations: 18 entities, 45 metric series. The four-day fixture supports only a small walk-forward sample. Missing subscriber counts remain missing. No live data used. Run python forecast_fixture.py to inspect the report. CI verification follows.

### Fictional forecast CI verification
Commit c1b79ec adds explicit generation of forecast-evaluation.json to the
Nix check output. GitHub Actions run 51169127902: Nix job completed
successfully, exercising the built-in fictional fixture and full media check.
The separate Python job was still installing media tools at last inspection.
No live data, publication or Google permission changes. Four daily observations
per entity are sufficient for integration smoke tests only.

Both Nix and Python jobs in run 51169127902 subsequently completed successfully.
The Python job finished media rendering after its dependency installation.
The fictional forecast integration is verified in both jobs.


## 2026-12-23 — Fictional video review renders

Rendered fresh local copies of Pulse (48s), Breakout (49s), and Atlas (51s)
from the built-in fictional fixture and matching evidence-linked drafts.
All three encoded files probed as 1280×720, 30fps H.264 with stereo AAC.
Decoded contact sheets were inspected for layout and visible disclosures.
Audio mean was -16.3 to -16.4 dBFS, peak -3.6 dBFS. The renderers' motion
checks passed. Sampled inspection does not establish subjective quality
throughout each clip; owner viewing is still needed.

43 targeted local tests passed. Full dependency verification remains the
Nix CI check. The fictional review data bundle includes observations,
analysis, editorial drafts and forecast evaluation. No yt-dlp, live API
requests, uploads or publication were used. Google approval remains pending.
Reproduce with the existing `metricon.py`, `editorial.py`, `living.py` and
`living_more.py` commands in the Nix development shell.


## 2026-12-23 — Community programming prototype

Owner accepted the fictional video direction and requested relevance-weighted
channel rotation, community boards, community comparisons, separate subscriber
and lifetime-view sizing, and subscriber level milestones.

Implemented `programming.py`, `test_programming.py` and
`docs/community-programming.md`. The 60-channel synthetic season exercises
three communities of 20, separate boards, subscriber milestones and a
relevance-weighted rotation prioritizing never-featured channels. A seven-day
cooldown and explicit feature ledger prevent immediate repeats. Generate a
standalone preview with `python programming.py --season --html`.

54 targeted local tests passed, including full-season coverage and rotation
without repeats. The full Nix/CI verification for these changes has not yet
been confirmed. The proposed bands and real channel enrollment remain
subject to owner review. No live data, upload, or scheduling enabled.

Next offline work remains available. Integrate the new boards and milestone
segments into fictional episode renders, and test the rotation ledger across
multiple simulated weeks. Live derived metrics and retention remain subject
to the applicable permission gate.

## 2026-12-23 — Independent measures revision

Owner requested more subscriber levels and separation of lifetime views from
subscriber level. The offline prototype now proposes 20 subscriber levels
(0–19), with current level computed solely from subscriber count. Lifetime
views have a separate raw value, leaderboard and optional view bands. Both
current values may decrease; missing values remain unknown. Confirmed
subscriber milestones retain a high-water mark to avoid repeated celebrations.

Updated programming.py, test_programming.py and docs/community-programming.md.
55 targeted local tests passed, including an independent view decrease.
All three files were read back from GitHub. Full Nix/CI verification for this
revision remains unconfirmed. The precise proposed boundaries await owner
preference. No live collection or publication enabled.

## 2026-12-23 — Six-week rotation and chart video

Implemented `season_simulation.py` and tests. A 42-day fictional run used
one candidate per community per day, assuming all candidates were used.
All 60 channels received 2–3 features and there were zero seven-day cooldown
violations. Rotation prioritizes the least-featured eligible channels, then
weights relevance. This is simulated coverage, not actual publication.

Rendered a 32-second fictional chart and subscriber-level segment with
`programming_video.py`, reusing an existing instrumental track. Encoded output
verified as 1280×720, 30 fps H.264/stereo AAC, 32 seconds. Sampled decoded frames
were inspected. The chart and milestone share the science community.
Subjective full-motion review remains with the owner.

Added a sourced 15-channel candidate review list in
`docs/community-candidates.md`. These are not enrolled channels. Further
curation should include smaller creators and review the proposed roster.
59 targeted local tests passed. All changed source files were read back from
GitHub. Full CI for these changes remains unconfirmed.

Next offline work: integrate the chart and milestone segments into the existing
episode templates, and continue balanced candidate curation. No live data,
uploads or scheduling enabled.

## 2026-12-24 — Level-up animation and expanded community map

Added a brief pixel confetti and pop animation to the confirmed subscriber
level-up. Rendered and decoded the updated 32-second Charts video; the
celebration is visible in the encoded frame. Replaced the saved review video.
Full targeted local suite passed: 60 tests.

Added docs/community-landscape.md based on recent YouTube Culture & Trends
reports. It maps gaming/creative play, science/learning, making/craft,
animation, fandom/video essays, music and sports creator culture. It separates
stable primary cohorts from temporary trend clusters. Added nine further
research candidates, for 24 candidate examples total, and linked both
community research documents from README. Candidate review remains open.
No live channel metrics gathered and none of these channels are enrolled.

The six-week fictional coverage simulation and Charts video remain verified.
Full remote CI for the latest commits is not confirmed. Next: expand smaller
creator nominations, refine cohort/tag assignments, and connect simulated
coverage history to the editorial planning interface.

## 2026-12-24 — Fireworks level-up revision

Replaced the weak confetti with a larger animated pixel fireworks display
around the level-up badge. Rendered and decoded a frame from the updated
32-second H.264/AAC video; visible radial fireworks occupy the open skyline.
Three targeted local programming-video tests passed. The saved review video
was replaced, and the renderer/test changes were pushed.

Sound generation was attempted through Sound, but the tool rejected the
settings before submitting a clip because description mode was supplied
without a transcript. Its current instructions say not to retry after a task
error. No fireworks sound was generated. The video retains its existing
instrumental audio. Tell the owner clearly; do not claim a fireworks sound.
