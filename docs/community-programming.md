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

## Separate size tracks

| Level | Reported subscribers | Lifetime reported channel views |
|---|---|---|
| 0 | 0–999 | 0–99,999 |
| 1 | 1,000–9,999 | 100,000–999,999 |
| 2 | 10,000–99,999 | 1,000,000–9,999,999 |
| 3 | 100,000–999,999 | 10,000,000–99,999,999 |
| 4 | 1,000,000–9,999,999 | 100,000,000–999,999,999 |
| 5 | 10,000,000+ | 1,000,000,000+ |

These are proposed Metricon bands, not official YouTube awards. Subscriber
counts may be rounded or hidden. Unknown remains unknown. Lifetime views
reflect channel age, output and format as well as viewing; they do not count
unique people. Neither track determines creative quality. Show both separately.

The fictional milestone prototype starts at the first known level and confirms
an upward crossing after two consecutive known observations at or above the
new level. A missing value interrupts confirmation. It avoids repeated
celebrations after a dip and recovery. A crossing date is an observation date,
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
