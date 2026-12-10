# redox-opportunity.com

Educational site for Chuck Grijalva, RRT, and Shayla Grijalva, RN, who are independent ASEA associates. It is a static single page (`index.html`) with no build step.

## Deploy
Import this repo into Vercel (Framework preset: **Other**, no build command, output directory = root). Every push to `main` redeploys.

## Before launch
- [ ] Remove `<meta name="robots" content="noindex">` from `index.html`
- [ ] Add Chuck's Calendly link (the `#cal` button)
- [ ] Swap in their personal ASEA store link
- [ ] Fill in Location in the About section
- [ ] Have Dr. Lynn review the evidence table, and confirm each row against the original papers
- [ ] Get permission from the RealRedoxResults library owner and consent from each person before importing any story
- [ ] Connect the email signup and story form to a real backend; both are prototypes and save nothing
- [ ] Add an opportunity page that links to ASEA's income disclosure statement
- [ ] Point the DNS for redox-opportunity.com at Vercel (redoxeducation.com keeps forwarding to Zoom)

## Story records
The goals are `energy`, `active`, `skin`, `aging` and `routine`. Never sort stories by diagnosis. A story with no `consentDate` is not displayed.
