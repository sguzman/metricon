# Community programming and coverage

This is a proposed editorial plan and a fictional-only prototype. Live use,
derived rankings, retention and publication require separate policy review and
authorization. The initial watchlist ceiling remains 60 channels / 300 videos.

## Communities

Start with three editorially curated English-language communities, 20 channel
slots each. Gaming and creative challenges covers game design, development,
challenge formats and creative play. Science, technology and education covers
visual explanations, experiments and technical education. Animation and
independent storytelling covers animation, short films and production diaries.
Membership is editorial, recorded with a reason and reviewed for overlap.
Assign a primary community for comparisons. Optional secondary tags can
provide context without double-counting. These are selected samples.

Candidate examples for discussion, not enrolled channels or current size
claims, include Game Maker's Toolkit, 3Blue1Brown, Steve Mould, Alan Becker
and Jaiden Animations. Add smaller creators through documented nominations and
periodic discovery, then review the fit and availability before enrollment.
Reserve room across size bands; no guaranteed slot based on popularity.

## Subscriber levels and independent view bands

Subscriber level is determined solely by the current reported subscriber count.
The proposed 20 levels use these boundaries. They are editorial choices,
not official YouTube awards.

| Subscriber level | Reported subscribers |
|---|---:|
| 0 | 0–99 |
| 1 | 100–249 |
| 2 | 250–499 |
| 3 | 500–999 |
| 4 | 1,000–2,499 |
| 5 | 2,500–4,999 |
| 6 | 5,000–9,999 |
| 7 | 10,000–24,999 |
| 8 | 25,000–49,999 |
| 9 | 50,000–99,999 |
| 10 | 100,000–249,999 |
| 11 | 250,000–499,999 |
| 12 | 500,000–999,999 |
| 13 | 1,000,000–2,499,999 |
| 14 | 2,500,000–4,999,999 |
| 15 | 5,000,000–9,999,999 |
| 16 | 10,000,000–24,999,999 |
| 17 | 25,000,000–49,999,999 |
| 18 | 50,000,000–99,999,999 |
| 19 | 100,000,000+ |

Lifetime channel views have their own count, leaderboard and optional view
band. View bands never affect subscriber level. The separate boundaries are
1,000, 10,000, 100,000, 1,000,000, 10,000,000, 100,000,000, 1,000,000,000, 10,000,000,000.
Both current measures may rise or fall as reported counts change. Unknown
counts remain unknown. Subscriber counts may be rounded or hidden.
Lifetime views reflect channel age, output and format and do not count unique
people. Neither measure determines creative quality.

The fictional milestone prototype starts at the first known subscriber level
and confirms an upward crossing after two consecutive observations at or
above the new level. Missing values interrupt confirmation. A high-water
mark avoids repeated celebrations after a dip and recovery. Current level
still reflects the latest count. A crossing date is an observation date,
not proof of the exact moment it happened.

## Rotation

Use a manually reviewed relevance score from 1 to 5 for each channel.
The prototype samples without replacement with deterministic daily weighted
randomness. Previously unfeatured channels take priority, with relevance
weighting the order within that group. Featured channels
have a seven-day cooldown. Selection is a candidate list for human review.
Record a feature in the ledger only after it actually appears. If a pool is
exhausted, leave the slot empty. Avoid silently relaxing the cooldown.

A future editorial ledger should record channel, community, episode, date,
format and selection reason. Review coverage by size and community, and
track channels never featured. A notable event can warrant separate editorial
review; no automatic exceptions are implemented.

## Boards and comparisons

Keep subscriber size, lifetime views and 24-hour view growth as separate
boards within each community. Compare only fresh common-window observations;
exclude missing and decreasing counts from growth boards. Equal values share
a rank. Display sample size, timestamp and coverage. Compare community median
daily view change alongside eligible channel counts. Compare similar size
bands where possible. Selected samples cannot establish platform-wide trends.

Run `python programming.py` for fictional boards, tiers, milestones and
rotation candidates. Run `python programming.py --season --html > preview.html`
for a standalone review page using a 60-channel fictional season.
Supply `--ledger path.json` with channel IDs mapped to
UTC feature timestamps to simulate cooldowns. Run `python -m unittest
test_programming` for the prototype tests. Relevance values in the fixture
are synthetic placeholders. No live channel list or live feature ledger is
created. The prototype does not publish or fetch data.

## Programming opportunities

The Pulse can summarize communities. Breakout Watch can feature an event.
Cultural Atlas can rotate community profiles. The Climb can highlight
size-band growth, The Charts can show scoped boards, and subscriber milestones
can become short recurring segments. The Forecast remains subject to
validation and rights review. Deep Current remains a parked longer format.
Avoid promising a showcase for every channel on a fixed schedule.

## Visual asset direction

Use generated pixel-art image assets throughout the programs for environments,
moving objects, characters, celebratory effects and broadcast decoration.
Code composes those assets and controls their timing. Do not draw replacement
illustrations with procedural primitives. Keep data labels, values and plotted
marks generated from the fixture so every number stays exact. The working
asset inventory and program mapping are in
[`pixel-art-inventory.md`](pixel-art-inventory.md).

## Six-week simulation and video

Run `python season_simulation.py` to simulate 42 days of fictional coverage.
The simulation keeps feature counts and last-featured timestamps. It prioritizes
less-featured eligible channels, then weights relevance within that group.
The ledger assumes every selected candidate is used. Actual editorial choices
can change coverage. Cooldowns still apply.

Run `python programming_video.py --audio-source existing-cleared-audio.mp4 output`
to render a fictional chart and subscriber-level segment. The renderer reuses
an existing audio track. Supply only audio cleared for the intended use.
The chart and milestone are sourced from the same fictional community.
Candidate research is recorded in [community-candidates.md](community-candidates.md).
