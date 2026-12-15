# A04 — Audit form recovery worksheet (2026-12-15)
Official form: https://support.google.com/youtube/contact/yt_api_form
Policy: https://developers.google.com/youtube/terms/derived-metrics-policy
No session-dependent state assumed. Do not store personal address, contact email, credentials or attestation answers in public Git.

## Section 1
Initial audit option provisionally selected (not re-audit). The form explicitly allows default quota in Section 5 and the official policy directs amendment applicants here. State clearly that this is amendment-only with no quota increase. If the form requires a false claim about quota or prior audit, stop rather than misstate.

## Section 2
Individual applicant, if accurate; legal name and contact address/email entered directly by owner; organization name self, parent self, independent developer/sole proprietor; category closest to analytics/media, or Other: Independent editorial analytics. Public project repository https://github.com/sguzman/metricon is an existing project website, not a deployed API client. Same primary/technical/business contact if accurate.

## Section 3
Description:
Metricon is an independent editorial observatory in development. It aims to help the general public discover creative communities and understand changes in public channel and video activity through original animated, instrumental information broadcasts. The initial proposed sample contains up to 60 channels and 300 videos, selected through transparent watchlists. Current demonstrations use fictional data only. We seek approval for limited independent growth metrics, scoped comparisons and historical statistics, with separate clarification of public audiovisual display, archival deletion obligations and nonfinancial forecasts. No private analytics, user login, scraping, or additional quota is requested. Live acquisition and publication are disabled.
Audience: General Public (creators may also benefit). Free service at present; no current revenue. No Google representative if true. Optional IDs blank if not applicable.

## Section 4
Client name Metricon; no YouTube in name; internal local prototype, not publicly accessible as a live API client. Public code exists at https://github.com/sguzman/metricon. Do not imply public code is a working live dashboard. Primary access URL and direct public privacy policy URL require actual reviewable materials. Terms URL optional, terms document required in Section 5. No login/demo credentials; end-to-end screencast required if applicable. Explain that the demo uses fictional inputs and no live API calls. Do not provide API key.

## Section 5
1 project; number 924882857135; Analytics & Reporting; OAuth N/A (no user-facing component); fewer than 1,000 requests/day; default 10K quota. Owner reads/accepts amendment terms personally. Planned endpoints: channels.list, videos.list, playlistItems.list, search.list only. No videos.insert or extra quota. If separately required search amount, keep current 100/day, internal planned ceiling 20/day. Do not request above defaults.
Required evidence: privacy policy screenshot, homepage screenshot, terms document, analytics feature screenshots. Current fictional videos can support evidence but not be represented as real API operation.

## Section 6
Architecture/user flow diagram and screencast or supporting materials as required by actual form. Screenshots >=1280x720, readable, web address bar visible, one file under 10MB per field. 
## Section 7
Owner personally reviews required terms and attestations; no submission until accurate, complete, real evidence and contact provided. Verify email if Google asks after submission.

## Blockers
Public privacy/contact notice, reviewable client homepage and accurate demonstration/evidence files not yet prepared; exact required personal details supplied directly by owner. Existing accepted pilots and 60 verified tests are historical evidence, not a deployed live client. Do not submit prematurely. No API collection or publication authorized. User has explicitly requested minimal human interaction and no reliance on persistent browser session. Complete evidence offline before asking owner to upload it; no repeat screenshots of known fields.

## 2026-12-15 — Section 5 settings complete
Owner confirms project count, usage volume and four endpoints selected. No repeated screenshot needed. Section 5 uploads remain outstanding; other sections not confirmed. Repository has Pages disabled. Next: produce reviewable fictional analytics demonstration, public privacy notice/contact and terms, genuine evidence screenshots. No submission or live collection yet. Do not request further form navigation until materials are ready.

## Public review deployment
Owner explicitly supplied public privacy contact guzmansalv@gmail.com and enabled GitHub Actions Pages source; repository has_pages=true verified. Prototype-only privacy/terms updated with contact, hosting disclosure and scope; future live-policy controls remain unimplemented. Deployment triggered by scoped push, with post-deployment Chromium screenshots and printed terms PDF. Browser chrome absent in automated evidence; if explicitly required by Google, actual address-bar screenshots will still be needed. No live collection, account changes or Google submission. Next check deployment and evidence job, verify public URLs and package files. Do not ask for repeat form settings.

## 2026-12-15 — Public review evidence verified
Deployment/evidence CI 49653363183 and local review CI 49653362812 passed on fa916617. Public review URLs: https://sguzman.github.io/metricon/ ; https://sguzman.github.io/metricon/privacy.html ; https://sguzman.github.io/metricon/terms.html ; https://sguzman.github.io/metricon/dashboard.html . Evidence ZIP https://github.com/sguzman/metricon/actions/runs/49653363183/artifacts/16933995668 (535928 bytes, SHA-256 a247a3f79d5565af8d503b3b0735263e9da26d532a391698254cde95b09416e6), downloaded and hash verified. Actual 1440x1000 Chromium screenshots index.png, privacy.png, dashboard.png, terms.png and one-page terms.pdf inspected; no obvious clipping, fictional labels and privacy contact visible. Browser chrome absent; homepage names YouTube in text but does not display official logo. If Google insists on address bar or official branding evidence, additional compliant captures/branding review needed. No live client or actual API operations claimed. Owner can now upload the four evidence files and complete remaining form fields using worksheet, accurately disclose synthetic prototype, review attestations personally, and submit only if truthful and required fields satisfied. Section 2–4 completion not confirmed. Section 6 may require supplementary materials; no fabricated evidence. No actual submission or permissions confirmed. Live flags remain false.
