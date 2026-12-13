# Project state

Updated 2026-12-12. C00 complete. Verified main at 319238874d25482f1a13fa1c354ca902e0b41c55, non-truncated tree containing all 10 intended files, and parsed pilot configuration with every live capability disabled. No runtime code or tests yet. Repository initialized from empty; no existing files overwritten.

C01 triage complete: 15 repository roots and 13 README excerpts inspected; official policy and quotas rechecked; source feasibility decision and unsubmitted application draft recorded. No legacy payloads or code imported. See docs/c01-inventory.md, docs/c01-source-feasibility.md, docs/c01-application-draft.md. C01 commit e247f777 verified on main with all five changed files read back.

C02 complete: Python tests, CLI smoke and x86_64-linux nix flake check passed in CI run 49043849740. Lockfile artifact 16646478356 downloaded; ZIP SHA-256 matched reported digest 1c2c554d085105d354049a6fb073db8d7931567f73b632224f58db0a394581b7. Exact extracted lockfile persisted. Pinned persistence CI later passed in run 49045199045; aarch64 not built.

C03 complete: 22 Python tests and x86_64-linux Nix check passed in run 49048319149 on bdaf3c0; generated episode artifact 16648636504 downloaded, SHA-256 matched 46dc8bcbd93c0e4ac11eccc9f6e15b13e76f77884cbd48dba3461fbcf8482f7b, all three manifests parsed and narration inspected. Pulse has 9 evidence references / 7 segments; Breakout 1 / 5; Atlas 3 / 8. All draft; no publication. Pinned lockfile CI run 49045199045 also passed; aarch64 remains unverified.

C04 storyboard prototype complete: CI run 49053185677 passed; artifact 16650377152 downloaded and SHA-256 verified (f8d8aa42955d36a172536898f7de7fa572988aa16c38d24b406358a1ff77af2e). All nine SVG frames rasterized using CairoSVG at 400×225 and inspected in a 1200×675 montage. No obvious clipping or overlap; small footer text needs refinement for mobile. Browser motion interaction and font packaging not independently tested. The Upload Current remains provisional, not adopted.

C05 historical technical prototype verified: Python and x86_64-linux Nix jobs passed in CI run 49056068504 on 4343a86. Final artifact 16652175172 downloaded; ZIP SHA-256 matched c9f304921b736c1aaf41dd487dce8e9955598e27676a77a1aa83777bf287f909. Three videos verified: Pulse 64.116s, Breakout 54.134s, Atlas 66.138s; H.264/AAC, 1280×720, 30fps. 22/17/19 caption cues; burned captions and SRT sidecars. FFmpeg volume analysis: mean about -21dB, peaks -2.4 to -2.8dB. Contact sheet extracted and inspected; caption collisions corrected with a reserved lower band. These are fictional, synthetic-eSpeak prototypes, not channel-ready voice or published content.

## In progress — C05-R
Owner correction received: narration was not requested and is undecided; pleasant weather-channel-style instrumental soundscape is the desired default. The assistant had selected eSpeak without explicit approval. The existing narrated renderer and artifacts remain as historical verified technical evidence, superseded for creative QA. C06 held; no review of old videos required. Implement the bounded voice-free revision in docs/audio-direction.md, including reading-time pacing, self-contained on-screen explanations, rights-cleared original instrumental prototypes and three revised renders. Default renderer replaced by voice-free visual stories and three original procedural instrumental sketches; no speech dependencies in the current devshell or CI. Morning is a provisional shared audition track, not a final choice. Historical narrated source retained as inert archive. Runtime verification and artifact inspection pending. Next action: check CI, inspect all three revised videos and audition files, correct substantive faults, then request batched C06 QA. No final track or voice selected; no live or publishing authorization.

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
