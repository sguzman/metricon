# A04 — Google Cloud setup runbook

Owner authorized Google Cloud project setup and application preparation on 2026-12-13. No direct Cloud administration connector available in this session; owner performs console actions. No application submitted, no key created, no requests made.

## Batch 1 — owner action
1. https://console.cloud.google.com/projectcreate — create a dedicated project named Metricon. Preferred ID metricon-observatory if available; otherwise use generated ID. No organization if applicable.
2. Select the new project and enable YouTube Data API v3 at https://console.cloud.google.com/apis/library/youtube.googleapis.com .
3. Return project ID and confirmation API is enabled. Do not share credentials. Do not activate billing, create keys or enable other APIs in this batch.

Official references checked 2026-12-13:
- https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects
- https://developers.google.com/youtube/data/guides/authentication
- https://docs.cloud.google.com/docs/authentication/api-keys

## Subsequent batches (pending)
Check actual quota and any setup restrictions; prepare restricted API-key storage on owner-controlled host (never chat or Git); finish applicant/privacy details and review official audit form. Obtain applicable permissions and explicit collection approval before any real requests. Do not equate API enablement with derived-metric or archival permission. No paid service or additional quota requested. All runtime live flags stay disabled.

Next action: wait for owner project ID and API-enable confirmation. If Google requests billing or other unexpected changes, stop and inspect rather than accepting automatically.

## Batch 1 complete / Batch 2 instructions
Owner screenshots confirm dedicated project Metricon (metricon-observatory) created, YouTube Data API v3 enabled. API page crop does not show project selector; reconfirm selected project before key creation. Batch 2: inspect actual quotas, create standard API key restricted to YouTube Data API v3 only, no service account binding. Keep key in owner's password vault; no chat/Git or API calls. Application/IP restriction to be set when collector host/egress is established; do not use key before that review. No billing, extra quota, application submission or collection.
Official references: https://docs.cloud.google.com/docs/authentication/api-keys and https://developers.google.com/youtube/data/determine_quota_cost .

## Batch 2 complete / Batch 3
Batch 2 owner screenshots and confirmation: general queries 10,000/day; search 100/day; video batch get stats 10,000/day; uploads 100/day. Per-minute quotas shown: general 1,800,000; search 100; video batch get stats 600; uploads 100; general per-user 180,000. Standard key named Metricon Collector created, restricted to YouTube Data API v3, unbound to service account; application restriction None pending host review. Owner confirmed storage in password vault; secret not supplied to assistant or repository. Key not tested. No actual requests or extra quota. Batch 3: obtain nonsecret numeric Cloud project number and inspect official audit form. Official form https://support.google.com/youtube/contact/yt_api_form requires project number, primary access URL, public privacy policy URL, applicant contact details and review demo or end-to-end screencast for an internal tool. Request-type choices shown are additional quota audit or requested re-audit; neither currently accurately describes our request. Do not misrepresent request or submit; determine proper amendment-only route with owner reviewing form. Privacy policy and demo evidence require further preparation.

## Batch 3 complete
Owner confirmed Cloud project number 924882857135 and audit form Section 1 screenshot. Request options are quota increase or requested re-audit; neither literally matches current situation. Official developer policies and derived-metrics policy rechecked 2026-12-13: standard quota-extension form is expressly the analytics amendment route; Section 5 Analytics & Reporting accepts amendment terms. Prepare truthful application via that route, inspect subsequent sections before selecting a final request type or submitting. No quota increase assumed or requested yet. Owner requires durable watchlist and statistical state to avoid repeated search/discovery.
Next: inspect Section 5 Analytics & Reporting and quota fields; prepare public privacy notice and synthetic demo before submission. Do not expose personal contact details or secrets in screenshots.

## Recovery worksheet (2026-12-15)
See [form worksheet](c07-a04-form-worksheet.md). Section 5 default quota option and amendment acknowledgement confirmed by owner screenshots and official form. User requests no repeated field screenshots or time-sensitive browser steps. Privacy/terms are drafts, not submission-ready. Required homepage/evidence and contact remain blockers.

## 2026-12-15 — Section 5 settings complete
Owner confirms project count, usage volume and four endpoints selected. No repeated screenshot needed. Section 5 uploads remain outstanding; other sections not confirmed. Repository has Pages disabled. Next: produce reviewable fictional analytics demonstration, public privacy notice/contact and terms, genuine evidence screenshots. No submission or live collection yet. Do not request further form navigation until materials are ready.

Review-site source committed in aeb74299: four linked local pages generated from actual fictional fixture analysis, including draft privacy and terms. Screenshot workflow added; verification pending. Local browser screenshots are not evidence of deployed public URLs. Public hosting and confirmed privacy contact still missing; no API calls, publication or form submission. Next verify workflow then finish public review materials.

## Review demo verified; hosting preparation
CI run 49606491912 passed; artifact 16912091223 downloaded and archive SHA-256 matched 11a666831d0c49dd0f8c08fbd5aae4a401758340a0ecd37d0ac2039771e5ac09. Contains four HTML pages and four local browser screenshots. Local evidence is not a public deployed site. Added manual-dispatch GitHub Pages workflow, isolated from normal CI and all live data. Pages currently disabled; owner must enable Actions as Pages source. A monitored privacy contact and owner confirmation of actual prototype terms are still required before submission-ready pages. No Google form changes, submission, real collection or production launch. Batch these two owner decisions together; no aesthetic QA.

## Public review deployment
Owner explicitly supplied public privacy contact guzmansalv@gmail.com and enabled GitHub Actions Pages source; repository has_pages=true verified. Prototype-only privacy/terms updated with contact, hosting disclosure and scope; future live-policy controls remain unimplemented. Deployment triggered by scoped push, with post-deployment Chromium screenshots and printed terms PDF. Browser chrome absent in automated evidence; if explicitly required by Google, actual address-bar screenshots will still be needed. No live collection, account changes or Google submission. Next check deployment and evidence job, verify public URLs and package files. Do not ask for repeat form settings.
