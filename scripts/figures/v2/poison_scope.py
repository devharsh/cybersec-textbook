"""Scoping a poisoned knowledge base: from one planted document to the others and to the people who received them (ch17);
which AWS record answers which scoping question, and from which day on (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch17_poison_scope": "One planted document is where the search starts, not where it ends",
          "bk_poison_scope": "Four scoping questions, four records on AWS, and the days nobody can speak for"}


def rows(p, x, y, items, gap, step, size=30, fs=13.5, color=INK):
    for k, (ic, t) in enumerate(items):
        p.icon(ic, x + 18, y + k * gap, size, step=step)
        p.text(x + 44, y + k * gap + 5, t, fs, color, anchor="start", step=step)


def ch17(name):
    alt = ("Five numbered panels. Step 1, copy and contain at once, by keeping a copy of the reported document with its hash, taking the document out "
           "of the index, and saving the retrieval log before it expires. Step 2, search in rounds. The reported document d03 carries a false account "
           "number and was uploaded by jlee. Round 1 finds d04, d05, and d07 through the same account number. Round 2 finds d06 "
           "through a link that d05 carried. Round 3 finds d08 through a second account number that d06 carried. Round 4 finds nothing new, "
           "so the search stops. Step 3, from documents to people, with seven people who received planted text, two payments sent, one agent memory, and "
           "one summary that went back into the knowledge base. Step 4, a time line from day 20, when the first planted document arrived, to day 41, today, where "
           "the retrieval log starts on day 25, so days 20 to 24 are unknown. Step 5, reasons that do not close the case, namely that the reported question is "
           "answered correctly again, that one document was removed, or that the model was retrained, and conditions that do, namely that a round finds nothing new, that "
           "every person and action has been followed up, and that the days without a log are reported as unknown.")
    p = Fig(1180, 760, LABELS[name], alt)
    panel(p, 14, 48, 336, 246, "Copy and contain at once", BLUE, "#f4f7fc", 1)
    rows(p, 26, 112, (("fingerprint", "Keep a copy and its hash"), ("document", "Take the document out of the index"),
                      ("logbook", "Save the logs before they expire")), 58, 1, 38)
    panel(p, 364, 48, 802, 246, "Search in rounds until a round finds nothing new", RED, "#fdf4f3", 2)
    cols = ((436, "Reported", ("d03",)), (610, "Round 1", ("d04", "d05", "d07")), (784, "Round 2", ("d06",)), (958, "Round 3", ("d08",)))
    for x, t, ds in cols:
        p.text(x, 98, t, 14, INK, "bold", step=2)
        ys = (174,) if len(ds) == 1 else (124, 174, 224)
        for d, y in zip(ds, ys):
            p.icon("document", x - 14, y, 38, step=2)
            p.text(x + 10, y + 5, d, 14, RED, "bold", anchor="start", step=2)
    p.text(1092, 98, "Round 4", 14, INK, "bold", step=2)
    p.icon("check", 1092, 174, 38, step=2)
    for a, b in ((476, 568), (650, 742), (824, 916), (998, 1062)):
        p.arrow([(a, 174), (b, 174)], step=2)
    for x, t in ((522, "same account"), (696, "same link"), (870, "second account")):
        p.text(x, 152, t, 13, INK, step=2)
    p.text(765, 276, "Each planted document gives new marks to search for: an uploader, an account number, a link", 13.5, INK, "bold", step=2)

    panel(p, 14, 308, 566, 196, "From documents to people", ORANGE, "#fdf7ef", 3)
    for x, ic, n, t in ((86, "group", "7 people", "received planted text"), (226, "bank", "2 payments", "were sent"),
                        (366, "memory", "1 agent memory", "still holds it"), (506, "document", "1 summary", "became a new source")):
        p.icon(ic, x, 396, 62, n, t, step=3, label_size=14)
    panel(p, 594, 308, 572, 196, "Days that nobody can speak for", PURPLE, "#f7f4fb", 4)
    X = lambda d: 640 + (1120 - 640) * (d - 18) / 23
    p.arrow([(630, 420), (1136, 420)], step=4)
    p.rect(X(20), 390, X(25) - X(20), 30, "#e3dcef", PURPLE, 1.4, rx=3, step=4)
    p.rect(X(25), 390, X(41) - X(25), 30, "#d5ead6", GREEN, 1.4, rx=3, step=4)
    p.text((X(20) + X(25)) / 2, 410, "unknown", 13.5, INK, "bold", step=4)
    p.text((X(25) + X(41)) / 2, 410, "retrieval log", 13.5, INK, "bold", step=4)
    for d, t, a in ((20, "day 20", "middle"), (25, "day 25", "middle"), (41, "day 41", "middle")):
        p.text(X(d), 442, t, 13, INK, step=4)
    p.text(X(20) - 26, 374, "first planted document", 13.5, INK, "bold", anchor="start", step=4)
    p.text(880, 474, "Five days without a record are reported as unknown, not as zero", 13.5, INK, step=4)

    panel(p, 14, 518, 1152, 226, "When may the case be closed?", GREEN, "#f1f8f1", 5)
    p.text(40, 574, "Not a reason to close", 14, RED, "bold", anchor="start", step=5)
    p.text(612, 574, "Close when all three hold", 14, GREEN, "bold", anchor="start", step=5)
    rows(p, 28, 606, (("cross", "The reported question gets the right answer again"), ("cross", "The one document that was found is gone"),
                      ("cross", "The model was retrained, but it never held the document")), 42, 5, 26)
    rows(p, 600, 606, (("check", "A full search round finds nothing new"), ("check", "Every person, payment, and memory is followed up"),
                       ("check", "Days without a log are reported as unknown")), 42, 5, 26)
    p.save(OUT + name)


def bk(name):
    alt = ("Three numbered panels. Step 1, a table of four questions. Who put the document there is answered by AWS CloudTrail data events for the S3 "
           "bucket, which are off by default. What is in the index now is answered by listing the knowledge base documents and comparing them with the "
           "manifest, which works at any time but shows only the present. Who received it is answered by retrieval events that the application "
           "writes itself. What the model said is answered by model invocation logging, which is off by default. Step 2, a time line from day 1 to day 41 with the first "
           "planted document on day 20. The S3 write events start on day 1 and cover the whole period, the retrieval events start on day 25, and the "
           "invocation log starts on day 31, so the people are unknown for five days and the answers for eleven. Step 3, the case closes when the index matches the manifest, a search "
           "round finds nothing new, every recipient is followed up, and the gaps are written in the report.")
    p = Fig(1180, 660, LABELS[name], alt)
    panel(p, 14, 48, 1152, 252, "Which record answers which question", BLUE, "#f4f7fc", 1)
    for x, t in ((96, "Question"), (420, "Record"), (890, "Is it there without your work?")):
        p.text(x, 98, t, 14, INK, "bold", anchor="start", step=1)
    data = (("user", "Who put the document there?", "CloudTrail data events for the S3 bucket", "No, off by default"),
            ("database", "What is in the index now?", "ListKnowledgeBaseDocuments and your manifest", "Yes, but only the present"),
            ("group", "Who received it?", "Retrieval events that your application writes", "No, you write them"),
            ("robot", "What did the model say?", "Model invocation logging", "No, off by default"))
    for k, (ic, a, b, c) in enumerate(data):
        y = 110 + k * 46
        p.rect(28, y, 1124, 40, "#ffffff", BLUE, 1.3, rx=8, step=1)
        p.icon(ic, 62, y + 20, 30, step=1)
        p.text(96, y + 25, a, 14, INK, "bold", anchor="start", step=1)
        p.text(420, y + 25, b, 13.5, INK, anchor="start", step=1)
        p.text(890, y + 25, c, 13.5, GREEN if c.startswith("Yes") else RED, "bold", anchor="start", step=1)

    panel(p, 14, 314, 700, 332, "From which day on can you answer?", PURPLE, "#f7f4fb", 2)
    X = lambda d: 208 + (672 - 208) * (d - 1) / 40
    for k, (t, s) in enumerate((("S3 write events", 1), ("Retrieval events", 25), ("Invocation log", 31))):
        y = 392 + k * 56
        p.text(196, y + 20, t, 13.5, INK, "bold", anchor="end", step=2)
        if s > 20:
            p.rect(X(20), y, X(s) - X(20), 30, "#e3dcef", PURPLE, 1.4, rx=3, step=2)
            p.text((X(20) + X(s)) / 2, y + 20, "unknown", 12.5 if s < 30 else 13.5, INK, "bold", step=2)
        p.rect(X(s), y, X(41) - X(s), 30, "#d5ead6", GREEN, 1.4, rx=3, step=2)
        p.text((X(s) + X(41)) / 2, y + 20, f"from day {s}", 13.5, INK, "bold", step=2)
    p.arrow([(X(1), 568), (690, 568)], step=2)
    for d in (1, 10, 20, 31, 41):
        p.text(X(d), 590, f"day {d}", 13, INK, step=2)
    p.text(X(20), 378, "first planted document, day 20", 13.5, RED, "bold", step=2)
    p.text(364, 622, "A record that starts after day 20 leaves a gap that no later search can fill", 13.5, INK, step=2)

    panel(p, 728, 314, 438, 332, "Close when all four hold", GREEN, "#f1f8f1", 3)
    for k, (a, b) in enumerate((("The index matches the manifest", "no extra and no changed document"), ("A search round finds nothing new", "uploader, account number, link, time"),
                                ("Every recipient is followed up", "answers, payments, saved memory"), ("The gaps are in the report", "days and records, not a guess"))):
        y = 392 + k * 62
        p.icon("check", 760, y, 30, step=3)
        p.text(786, y - 2, a, 14, INK, "bold", anchor="start", step=3)
        p.text(786, y + 17, b, 13, INK, anchor="start", step=3)
    p.save(OUT + name)


if __name__ == "__main__":
    ch17("ch17_poison_scope")
    bk("bk_poison_scope")
