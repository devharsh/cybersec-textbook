import os
"""Appendix H: one free, public platform for each type of research output (replaces the older raster figure)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

ROWS = [
    ("document", "Preprints", "arXiv", "un-reviewed manuscripts"),
    ("database", "Datasets", "Zenodo", "a DOI for any deposited file"),
    ("logbook", "Academic papers", "ResearchGate", "author copies; check the publisher's policy"),
    ("browser", "Open journals", "PubPub", "living HTML from Knowledge Futures"),
    ("hmi", "Supplementary media", "Figshare", "figures and posters, each with a DOI"),
    ("code", "Research software", "GitHub", "pair a release with Zenodo for a DOI"),
    ("checklist", "Study protocols", "OSF", "pre-registrations and project files"),
    ("gear", "Lab methodologies", "Protocols.io", "versioned, citable lab protocols"),
    ("user-laptop", "Open courseware", "Wikiversity", "open notes and slides from Wikimedia"),
    ("bank", "Institutional output", "DSpace", "theses in university archives"),
]
COLORS = [BLUE, GREEN, ORANGE, PURPLE, RED]


def draw(name):
    desc = ("Ten numbered rows, each pairing a type of research output with one free, public platform: " +
            "; ".join(f"step {i + 1}, {t.lower()} go to {p}, {n}" for i, (_, t, p, n) in enumerate(ROWS)) +
            ". Nearly all of these platforms mint a DOI so that the work stays citable.")
    p = Fig(1180, 640, "Free platforms for public academic content, one for each type of research output", desc)
    colw, x0s, y0, rowh = 560, (28, 600), 70, 108
    for i, (ic, kind, plat, note) in enumerate(ROWS):
        col, r = divmod(i, 5)
        x, y = x0s[col], y0 + r * rowh
        c = COLORS[r]
        step = i + 1
        p.rect(x, y, colw, rowh - 14, "#ffffff", c, 1.8, rx=10, step=step)
        p.icon(ic, x + 46, y + 47, 50, step=step)
        p.text(x + 84, y + 40, kind, 15, INK, "bold", anchor="start", step=step)
        p.text(x + 84, y + 64, note, 12.5, MUTED, anchor="start", step=step)
        p.arrow([(x + 360, y + 47), (x + 410, y + 47)], None, c, step=step, width=2.4)
        p.text(x + 420, y + 53, plat, 16, c, "bold", anchor="start", step=step)
        p.badge(step, x + colw - 20, y + 18, step=step, color=c)
    p.text(590, 628, "Nearly all of these platforms mint a DOI, so the work stays permanently citable.", 13.5, MUTED,
           italic=True, step=10)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    draw("apph_research_platforms")
    print("ok")
