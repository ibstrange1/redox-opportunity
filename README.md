# redox-opportunity.com

Educational site for Chuck Grijalva, RRT, and Shayla Grijalva, RN, who are independent ASEA associates. It is a static single page (`index.html`) with no build step.

## Deploy
Import this repo into Vercel (Framework preset: **Other**, no build command, output directory = root). Every push to `main` redeploys.

## Launch checklist
Done in PR 1:
- [x] Calendly link, store links and evidence sources
- [x] Evidence table checked against the studies (2026-12-21); sources are listed under the table
- [x] Unfinished parts hidden: the email signup, the story form, the editor tools and the Location field
- [x] `noindex` removed

Before or at cutover:
- [ ] Chuck sets the story-library access word privately: open `/tools/set-access-word.html` on the deployed site, make the code, and paste the code (never the word) into the project chat. Until then, the site uses a placeholder word that this public README's history reveals
- [ ] Chuck sends a link to an empty store cart for a general "Visit the store" button (all current links open preloaded carts)
- [ ] In Vercel, add redox-opportunity.com and www.redox-opportunity.com to the project
- [ ] In GoDaddy, turn off the domain forwarding to Linktree, then add the DNS records Vercel shows (redoxeducation.com keeps forwarding to Zoom)
- [ ] At cutover, Chuck deletes the Linktree page (linktr.ee/redox_opportunity) or cuts it down to one link to the new site. The linktr.ee address stays live after the DNS change, and it still shows the library password and the condition-titled videos

Later:
- [ ] Connect a story form and email signup to a real backend, then bring them back (they're in git history)
- [ ] An opportunity page that links ASEA's income disclosure statement, before any business content goes on the site
- [ ] Location and the LinkedIn and Facebook links, once Chuck sends them
- [ ] Customer stories, collected with the storyteller handout and written consent

## Importing stories from RealRedoxResults
1. On the library's WordPress site, an admin runs **Tools > Export > All content** and sends the `.xml` file.
2. `python3 tools/wxr_to_stories.py import export.xml > review/stories-review.json`
3. For each record, **watch the video**. Then set `goal`, write a short first-person `title` and `quote` with no diagnoses, medications or cures, and add `consentDate` and `status: "approved"`. Leave out any video where the person describes treating a condition; changing its title doesn't fix what's said in the video.
4. `python3 tools/wxr_to_stories.py publish review/stories-review.json > stories.json`. This refuses to publish an approved record whose title or quote contains condition or claim words.

`review/` is git-ignored and must never be deployed, because it holds the original condition-titled text.

## Story records
The goals are `energy`, `active`, `skin`, `aging` and `routine`. Never sort stories by diagnosis. A story with no `consentDate` is not displayed.
