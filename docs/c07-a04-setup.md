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
