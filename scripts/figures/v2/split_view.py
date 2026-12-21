import os
"""Web-scale datasets shipped as URL manifests: link rot, split-view poisoning, frontrunning, and hash checks.
One figure for the textbook, one for the Bedrock book. Facts come from the cited papers and the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch17_split_view": "Web-scale datasets as URL manifests: link rot, split-view and frontrunning poisoning, defenses",
          "bk_split_view": "Training data from a URL manifest: verify each download before a Bedrock customization job"}
DESC = {
    "ch17_split_view": (
        "Six numbered cards. Step 1, a URL manifest, where curators publish rows of URL, caption, size, and a SHA-256 "
        "of what they saw, as LAION-5B ships 5.85 billion image-text pairs as URLs; in the demo the manifest gzips to "
        "203,498 bytes as JSON Lines and 169,943 bytes as column files. Step 2, time passes, as pages change, sites "
        "vanish, and domains expire, so in the demo 400 of 4,000 rows are missing months later. Step 3, split-view "
        "poisoning, where an attacker buys an expired domain in the manifest and serves altered files to later "
        "downloaders; 60 dollars could have bought 0.01 percent of LAION-400M or COYO-700M. Step 4, frontrunning "
        "poisoning, where edits to crowd-sourced pages land just before a known snapshot time and survive the revert; "
        "a conservative estimate put 6.5 percent of Wikipedia documents at risk. Step 5, verify every download by "
        "comparing its SHA-256 with the manifest and dropping mismatches; in the demo 100 poisoned rows are kept "
        "without the check and none with it, while 36 benign edits are also dropped. Step 6, time the snapshot by "
        "randomizing crawl order, which would protect 89.5 percent of articles over 24 hours, or by freezing, waiting, "
        "and applying reverts before release; in the toy model the poisoned share falls from 96.6 percent to zero."),
    "bk_split_view": (
        "Six numbered cards. Step 1, the manifest, since training data often arrives as URLs plus metadata while "
        "Bedrock customization jobs read JSON Lines files from Amazon S3. Step 2, split-view poisoning, where an "
        "expired domain in the manifest is bought and later downloads differ from what the curator reviewed; 60 "
        "dollars could have bought 0.01 percent of LAION-400M. Step 3, frontrunning, where edits timed just before a "
        "known snapshot of wiki pages survive the revert, with 6.5 percent of Wikipedia documents at risk. Step 4, "
        "check every hash; in the snippet 4 of 12 rows fail the SHA-256 check, 3 from the bought domain and 1 edited "
        "page, and are dropped. Step 5, freeze the result by writing train.jsonl from verified rows only and recording "
        "its SHA-256 with the customization job. Step 6, watch what links point to, as Re-LAION-5B removed 2,236 links "
        "after a December 2023 report, so re-check a manifest before each reuse."),
}
CARDS = {
    "ch17_split_view": [
        (BLUE, "document", "A URL manifest", ["Rows of URL, caption, size,", "and a SHA-256 of what the",
         "curator saw; LAION-5B ships", "5.85 billion pairs as URLs", "Demo: 203,498 B JSONL vs",
         "*169,943 B as column files"]),
        (BLUE, "clock", "Time passes", ["Pages change, sites vanish,", "domains expire; a download",
         "months later is a different", "dataset. Demo: 400 of 4,000", "rows now missing",
         "*Link rot shrinks the set"]),
        (RED, "attacker", "Split-view poisoning", ["Buy an expired domain in", "the manifest; serve altered",
         "files to later downloaders", "$60 could buy 0.01% of", "LAION-400M or COYO-700M",
         "*Carlini et al., S&P 2024"]),
        (RED, "warning", "Frontrunning poisoning", ["Edit crowd-sourced pages", "just before a known snapshot",
         "time; the revert comes", "too late. 6.5% of Wikipedia", "documents at risk",
         "*A conservative estimate"]),
        (GREEN, "key", "Verify every download", ["Compare each file's SHA-256", "with the manifest; drop",
         "mismatches. Demo: 100 poisoned", "rows kept without the check,", "none with it",
         "*36 benign edits lost too"]),
        (GREEN, "shield", "Time the snapshot", ["Randomize crawl order (89.5%", "of articles protected over",
         "24 hours) or freeze, wait,", "apply reverts, then release", "Toy model: 96.6% to 0.0%",
         "*Then hash the frozen copy"]),
    ],
    "bk_split_view": [
        (BLUE, "document", "The manifest", ["Training data often arrives", "as URLs plus metadata;",
         "Bedrock customization jobs", "read JSONL files from S3", "", "*Rows point; they do not hold"]),
        (RED, "attacker", "Split-view poisoning", ["An expired domain in the", "manifest is bought; later",
         "downloads differ from what", "the curator reviewed", "", "*$60: 0.01% of LAION-400M"]),
        (RED, "warning", "Frontrunning", ["Edits timed just before a", "known snapshot of wiki",
         "pages survive the revert", "", "", "*6.5% of Wikipedia at risk"]),
        (GREEN, "key", "Check every hash", ["Snippet: 4 of 12 rows fail", "the SHA-256 check, 3 from",
         "the bought domain and 1", "edited page; all 4 dropped", "", "*Drop, do not repair"]),
        (GREEN, "document", "Freeze the result", ["Write train.jsonl from", "verified rows only; record",
         "its SHA-256 with the", "customization job", "", "*Provenance you can show"]),
        (BLUE, "eye", "Watch the links", ["Re-LAION-5B removed 2,236", "links after a December 2023",
         "report; a manifest can point", "to illegal or changed files", "", "*Re-check before each reuse"]),
    ],
}


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC[name])
    w, xs = 370, [18, 405, 792]
    pos = [(xs[0], 20), (xs[1], 20), (xs[2], 20), (xs[2], 300), (xs[1], 300), (xs[0], 300)]
    for k, ((x, y), (c, ic, title, lines)) in enumerate(zip(pos, CARDS[name]), start=1):
        card(p, x, y, w, 250, c, ic, title, lines, k)
    cs = [c[0] for c in CARDS[name]]
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=cs[1], step=2)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=cs[2], step=3)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=cs[3], step=4)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=cs[4], step=5)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=cs[5], step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")
