# redox-opportunity.com

Educational site for Chuck Grijalva, RRT, and Shayla Grijalva, RN, who are independent ASEA associates. It is a static single page (`index.html`) with no build step.

## Deploy
Import this repo into Vercel (Framework preset: **Other**, no build command, output directory = root). Every push to `main` redeploys.

## Before launch
- [ ] Remove `<meta name="robots" content="noindex">` from `index.html`
- [x] Calendly link (calendly.com/redoxhealthycells)
- [x] ASEA store link (shared-cart link from Chuck)
- [ ] Fill in Location in the About section
- [ ] Have Dr. Lynn review the evidence table, and confirm each row against the original papers
- [x] Library owner's permission to use RealRedoxResults stories (confirmed by Chuck, 2026-12-10)
- [ ] Confirm the library's consent forms cover republishing on this site, or get new consent
- [ ] Connect the email signup and story form to a real backend; both are prototypes and save nothing
- [ ] Add an opportunity page that links to ASEA's income disclosure statement
- [ ] Point the DNS for redox-opportunity.com at Vercel (redoxeducation.com keeps forwarding to Zoom)

## Importing stories from RealRedoxResults
1. On the library's WordPress site, an admin runs **Tools > Export > All content** and sends the `.xml` file.
2. `python3 tools/wxr_to_stories.py import export.xml > review/stories-review.json`
3. For each record, **watch the video**. Then set `goal`, write a short first-person `title` and `quote` with no diagnoses, medications or cures, and add `consentDate` and `status: "approved"`. Leave out any video where the person describes treating a condition; changing its title doesn't fix what's said in the video.
4. `python3 tools/wxr_to_stories.py publish review/stories-review.json > stories.json`. This refuses to publish an approved record whose title or quote contains condition or claim words.

`review/` is git-ignored and must never be deployed, because it holds the original condition-titled text.

## Story records
The goals are `energy`, `active`, `skin`, `aging` and `routine`. Never sort stories by diagnosis. A story with no `consentDate` is not displayed.
