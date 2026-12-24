"""US copyright terms from 1790 to 2027 (ch18), and a watch list of copyright rules for AI data (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch18_copyright_history": "How long copyright lasts, how it got there, and what comes next",
          "bk_copyright_watch": "Copyright rules for AI data: today's rule, the proposal, and the next dates"}


def history(name):
    alt = ("Four numbered panels. Step 1, bars for the longest US term of a published work: 28 years in 1790, 42 in 1831, 56 "
           "in 1909, 75 in 1976, and 95 in 1998. Step 2, a book from 1931 would be free in 1960, 1974, 1988, 2007, or 2027, "
           "depending on the law. Step 3, what is settled and what is open for AI. Step 4, the next five dates.")
    p = Fig(1180, 640, LABELS[name], alt)
    laws = ((1790, 28, "books, maps, charts"), (1831, 42, "printed music added"), (1909, 56, "a longer renewal"),
            (1976, 75, "or life plus 50"), (1998, 95, "or life plus 70"))
    panel(p, 14, 48, 566, 270, "The longest US term for a published work, in years", BLUE, "#f4f7fc", 1)
    for k, (y, t, note) in enumerate(laws):
        yy = 96 + k * 43
        p.text(30, yy + 19, str(y), 14, INK, "bold", anchor="start", step=1)
        L = 300 * t / 95
        p.rect(84, yy, L, 28, BLUE, BLUE, 1, rx=4, step=1)
        p.text(84 + L / 2, yy + 19, str(t), 14, "#ffffff", "bold", step=1)
        p.text(94 + L, yy + 19, note, 13.5, INK, anchor="start", step=1)
    panel(p, 594, 48, 572, 270, "One book from 1931: free on January 1 of", PURPLE, "#f6f2fb", 2)
    p.icon("logbook", 650, 180, 70, label="1931", step=2)
    for k, (y, f) in enumerate(((1790, 1960), (1831, 1974), (1909, 1988), (1976, 2007), (1998, 2027))):
        yy = 96 + k * 43
        last = y == 1998
        p.arrow([(706, yy + 14), (752, yy + 14)], color=GREEN if last else INK, step=2)
        p.rect(758, yy, 390, 30, "#dff0df" if last else "#ffffff", GREEN if last else PURPLE, 2 if last else 1.4, rx=6, step=2)
        p.text(772, yy + 20, f"Under the {y} law", 13.5, INK, anchor="start", step=2)
        p.text(1134, yy + 20, str(f), 15, GREEN if last else PURPLE, "bold", anchor="end", step=2)
    panel(p, 14, 332, 566, 294, "AI: what is settled in the US, and what is open", ORANGE, "#fdf7ef", 3)
    for k, (h, a, b, c) in enumerate((("Settled", "A work needs a human author", "Supreme Court declined review, March 2, 2026", GREEN),
                                      ("Settled", "No special rule for training", "Courts weigh fair use, one case at a time", GREEN),
                                      ("Open", "A duty to disclose training data", "TRAIN and CLEAR Acts, pending bills", RED),
                                      ("Open", "Opt-out, license, or payment", "EU, UK, and India differ, no new law yet", RED))):
        yy = 378 + k * 60
        p.rect(30, yy, 84, 48, "#ffffff", c, 2, rx=8, step=3)
        p.text(72, yy + 29, h, 14, c, "bold", step=3)
        p.text(128, yy + 19, a, 14, INK, "bold", anchor="start", step=3)
        p.text(128, yy + 40, b, 13.5, INK, anchor="start", step=3)
    panel(p, 594, 332, 572, 294, "Dates to put in the calendar", GREEN, "#f1f8f1", 4)
    p.icon("clock", 640, 470, 56, step=4)
    for k, (d, t) in enumerate((("Jan 1, 2027", "Works of 1931 and records of 1926 are free"), ("Jan 3, 2027", "This Congress ends, and open bills expire"),
                                ("Feb 25, 2027", "Hearing on torrent claims, Kadrey v. Meta"), ("Mar 22, 2027", "Last comments on DMCA exemptions"),
                                ("Oct 2027", "New DMCA exemptions take effect"))):
        yy = 376 + k * 48
        p.rect(690, yy, 116, 34, "#ffffff", GREEN, 1.6, rx=6, step=4)
        p.text(748, yy + 22, d, 13.5, GREEN, "bold", step=4)
        p.text(818, yy + 22, t, 13.5, INK, anchor="start", step=4)
    p.save(OUT + name)


def watch(name):
    alt = ("Five steps. Steps 1 to 4 are places. Step 1, the United States, training is judged as fair use case by case, and bills "
           "on disclosure are pending. Step 2, the European Union, mining is allowed unless the owner opts out, and a review is "
           "open. Step 3, the United Kingdom, commercial copying for training needs a license, and the opt-out plan was "
           "dropped. Step 4, India, no special exception, and a paid mandatory license is proposed. Step 5, one record of "
           "sources answers all four.")
    p = Fig(1180, 520, LABELS[name], alt)
    data = (("United States", BLUE, "#f4f7fc", "court", ("*Rule today:", "fair use, judged case by case", "*Proposed:", "TRAIN Act, a subpoena to ask", "CLEAR Act, a notice of sources", "*Next date:", "January 3, 2027, bills expire")),
            ("European Union", PURPLE, "#f6f2fb", "eu", ("*Rule today:", "mining allowed unless the", "owner opts out", "*Proposed:", "a registry, a duty to identify", "crawlers, and payment rights", "*Next date: none set")),
            ("United Kingdom", ORANGE, "#fdf7ef", "uk", ("*Rule today:", "copying for commercial training", "needs a license", "*Proposed:", "nothing; the opt-out plan was", "dropped in March 2026", "*Next date: none set")),
            ("India", GREEN, "#f1f8f1", "in", ("*Rule today:", "no special exception", "*Proposed:", "a mandatory license with", "royalties and no opt-out", "*Next step:", "part 2 of the committee paper")))
    icons = {"court": "document", "eu": "checklist", "uk": "certificate", "in": "money"}
    for k, (t, c, f, ic, rows) in enumerate(data):
        x0 = 14 + k * 290
        panel(p, x0, 48, 280, 330, t, c, f, k + 1)
        p.icon(icons[ic], x0 + 140, 122, 50, step=k + 1)
        lines(p, x0 + 18, 182, rows, k + 1, size=13.5, gap=26)
        p.arrow([(x0 + 140, 382), (x0 + 140, 414)], color=c, step=k + 1)
    p.rect(14, 418, 1150, 88, "#ffffff", RED, 1.8, rx=10, step=5)
    p.icon("logbook", 62, 460, 50, step=5)
    p.text(106, 450, "One record answers all four: source, license or opt-out, date, approver", 15, RED, "bold", anchor="start", step=5)
    p.text(106, 476, "Mark each rule in force or proposed, with the date you checked. A bill is never a duty.", 13.5, INK, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    history("ch18_copyright_history"); watch("bk_copyright_watch"); print("ok")
