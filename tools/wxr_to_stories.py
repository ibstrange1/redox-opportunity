#!/usr/bin/env python3
"""Convert a WordPress export (Tools > Export > All content, .xml) from the
Real Redox Results library into stories.json review records.

Usage:
  python3 tools/wxr_to_stories.py import export.xml > review/stories-review.json
  (edit the review file: set goal, title, quote, name, consentDate, status)
  python3 tools/wxr_to_stories.py publish review/stories-review.json > stories.json

review/ is git-ignored because it holds the original titles and descriptions,
some of which name conditions, and nothing in it may be served publicly.
"publish" writes only approved records, and only the fields the page shows.

Every record starts as status "pending" with goal "" and an empty quote.
The site shows a record only after a reviewer sets goal, writes a short
first-person quote with no diagnoses or medications, adds consentDate, and
sets status to "approved". Original titles and descriptions are kept in
"sourceTitle" and "sourceText" for the reviewer. They are never displayed.
"""
import html, json, re, sys
import xml.etree.ElementTree as ET

NS = {"content": "http://purl.org/rss/1.0/modules/content/",
      "wp": "http://wordpress.org/export/1.2/"}
VIDEO = re.compile(r"https?://(?:www\.)?(?:youtube\.com/(?:watch\?v=|embed/)[\w-]{11}|youtu\.be/[\w-]{11}|(?:player\.)?vimeo\.com/(?:video/)?\d+)[^\s\"'<]*")
# Words that mean a story needs careful review or rewording before it can be used.
FLAGS = re.compile(r"\b(cancer|diabet\w*|blood sugar|endocrin\w*|lyme|arthrit\w*|autoimmun\w*|heart|cardio\w*|"
                   r"blood pressure|thyroid|ms\b|parkinson\w*|alzheimer\w*|dementia|depress\w*|anxiety|covid|"
                   r"cure\w*|heal\w*|disease|medication\w*|prescription\w*|doctor said|diagnos\w*)\b", re.I)

def text(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    return re.sub(r"\s+", " ", html.unescape(s)).strip()

def main(path):
    root = ET.parse(path).getroot()
    out = []
    for item in root.iter("item"):
        if (item.findtext("wp:status", "", NS) != "publish"
                or item.findtext("wp:post_type", "", NS) in ("attachment", "nav_menu_item")):
            continue
        body = item.findtext("content:encoded", "", NS)
        metas = " ".join(m.findtext("wp:meta_value", "", NS) for m in item.findall("wp:postmeta", NS))
        vids = VIDEO.findall(body + " " + metas)
        src_text = text(body)
        title = text(item.findtext("title"))
        flags = sorted({f.lower() for f in FLAGS.findall(title + " " + src_text)})
        out.append({
            "id": item.findtext("wp:post_name", "", NS) or item.findtext("wp:post_id", "", NS),
            "goal": "", "title": "", "quote": "", "name": "", "duration": "",
            "associate": False, "video": vids[0] if vids else "",
            "consentDate": "", "status": "pending",
            "source": "realredoxresults (owner permission per Chuck, 2026-12-10)",
            "sourceTitle": title, "sourceText": src_text[:1500],
            "reviewFlags": flags,
        })
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
    print(f"\n{len(out)} records; {sum(1 for r in out if r['reviewFlags'])} flagged for claims review; "
          f"{sum(1 for r in out if not r['video'])} with no video found.", file=sys.stderr)

PUBLIC = ("goal", "title", "quote", "name", "duration", "associate", "video", "consentDate", "status")
GOALS = {"energy", "active", "skin", "aging", "routine"}

def publish(path):
    recs = json.load(open(path, encoding="utf-8"))
    ok = [r for r in recs if r.get("status") == "approved" and r.get("consentDate")
          and r.get("goal") in GOALS and r.get("quote")]
    bad = [r.get("id") for r in ok if FLAGS.search(r.get("title", "") + " " + r.get("quote", ""))]
    if bad:
        sys.exit("Refusing to publish: condition or claim words in approved title/quote for " + ", ".join(map(str, bad)))
    json.dump([{k: r.get(k, "") for k in PUBLIC} for r in ok], sys.stdout, indent=1, ensure_ascii=False)
    print(f"\nPublished {len(ok)} of {len(recs)} records.", file=sys.stderr)

if __name__ == "__main__":
    {"import": main, "publish": publish}[sys.argv[1]](sys.argv[2])
