"""The end of Anna's Archive: what court orders reach, what the judgments counted, and which announcement to believe
(ch18), and a provenance gate with lineage for AI data (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch18_shadow_library": "A site disappears: what the orders reach, what was counted, and which message to believe",
    "bk_data_provenance": "Check the copy before you use it, and know everything it touched",
}


def ch18(name):
    alt = ("Five numbered panels. Step 1, a reader reaches a site through a domain name, a proxy, and the origin servers; "
           "court orders name the registries, registrars, name servers, proxies, and hosts, and three of ten listed names "
           "were still live in December 2026. Step 2, the judgments: 148 works at 150,000 dollars is 22.2 million, "
           "120,000 files at 2,500 dollars is 300 million, and 130 works at 150,000 dollars is 19.5 million. Step 3, "
           "December 16, the operators lose the servers, the data, and most donations, and nobody has claimed the action. "
           "Step 4, a clone registered in May sells lifetime memberships, and four hijacked Wikipedia accounts make 94 "
           "edits in 28 articles. Step 5, check a message with a key saved before the event, and check that the signed "
           "text names the site.")
    p = Fig(1180, 740, LABELS[name], alt)
    # ---- 1: the chain that keeps a site reachable
    panel(p, 14, 48, 1152, 226, "What keeps a site reachable, and what the April 2026 order told each part to do", BLUE, "#f4f7fc", 1)
    xs = [92, 350, 640, 940]
    for x, ic, lab in zip(xs, ("laptop", "logbook", "cloud", "server"), ("Reader", "Name", "Proxy", "Origin servers")):
        p.icon(ic, x, 124, 60, label=lab, step=1)
    for a, b, t in ((0, 1, "looks up"), (1, 2, "points to"), (2, 3, "fetches from")):
        p.arrow([(xs[a] + 48, 118), (xs[b] - 50, 118)], t, INK, step=1)
    for x, rows in ((254, ("Registries, registrars: disable the name", "Ten names listed, 3 live in December", "*Replaced in a day")),
                    (548, ("Name servers, proxies: stop serving", "One left, the site hired another", "*Replaced in a day")),
                    (842, ("Hosts: stop hosting, keep evidence", "No servers, no data, no site", "*Not replaced without a tested copy"))):
        lines(p, x, 212, rows, 1, size=13, gap=21)
    # ---- 2: the arithmetic
    panel(p, 14, 288, 566, 210, "What the two money judgments counted", PURPLE, "#f6f2fb", 2)
    for k, (t, v, w, c) in enumerate((("148 works x $150,000", "$22.2 million, copying", 22.2, PURPLE),
                                      ("120,000 files x $2,500", "$300 million, breaking the lock", 300, RED),
                                      ("130 works x $150,000", "$19.5 million, copying", 19.5, PURPLE))):
        y = 334 + k * 40
        p.text(30, y + 17, t, 13.5, INK, "bold", anchor="start", step=2)
        L = 130 * w / 300
        p.rect(200, y, L, 24, c, c, 1, rx=3, step=2)
        p.text(208 + L, y + 17, v, 13.5, INK, anchor="start", step=2)
    lines(p, 30, 470, ["*Total: $341.7 million, by default, because nobody answered"], 2, size=13.5)
    # ---- 3: the loss
    panel(p, 594, 288, 572, 210, "December 16, 2026: the servers are lost", RED, "#fdf3f2", 3)
    p.icon("server", 648, 372, 64, label="locked out", step=3)
    lines(p, 712, 344, ["*Claimed by the operators:", "an enforcement action, servers and most", "donations gone, copies held by others"], 3, size=13.5, gap=22)
    lines(p, 712, 424, ["*Confirmed by others:", "the site is down, and nobody has said", "who did it"], 3, size=13.5, gap=22)
    # ---- 4: the clone
    panel(p, 14, 512, 566, 214, "The clone was ready", ORANGE, "#fdf7ef", 4)
    p.icon("attacker", 66, 596, 60, label="clone", step=4)
    for k, (d, t) in enumerate((("May", "The clone registers its name"), ("Dec 16", "Listed as official on Wikipedia for 22 minutes"),
                                ("Next week", "4 hijacked accounts, 94 edits, 28 articles"),
                                ("The offer", "A lifetime membership, then a second payment"))):
        y = 556 + k * 40
        p.rect(124, y, 84, 28, "#ffffff", ORANGE, 1.5, rx=6, step=4)
        p.text(166, y + 19, d, 13, INK, "bold", step=4)
        p.text(220, y + 19, t, 13.5, INK, anchor="start", step=4)
    # ---- 5: the check
    panel(p, 594, 512, 572, 214, "Before you believe a new address", GREEN, "#f1f8f1", 5)
    p.icon("key", 640, 590, 50, label="saved key", step=5)
    for k, (t, v, ok) in enumerate((("Key copied from the page itself", "proves nothing", False),
                                    ("Key saved before, signature fails", "reject", False),
                                    ("Real signature, text names another site", "reject", False),
                                    ("Real signature, text names this site", "accept", True))):
        y = 556 + k * 40
        p.rect(706, y, 300, 28, "#ffffff", GREEN if ok else "#7b8794", 1.5, rx=6, step=5)
        p.text(716, y + 19, t, 13, INK, anchor="start", step=5)
        p.text(1018, y + 19, v, 13.5, GREEN if ok else RED, "bold", anchor="start", step=5)
    p.save(OUT + name)


def bk(name):
    alt = ("Four numbered panels. Step 1, a dataset arrives with a claim about its source, such as a license, a purchase, or "
           "a torrent. Step 2, the gate asks two questions, whether there is a right to hold the copy and whether evidence "
           "is on file, and answers allow, hold, or block. Step 3, one blocked source has already reached a set of chunks, a "
           "vector index, and a custom model, while an evaluation set stays clean. Step 4, what to remove, in order, with "
           "the lineage record kept.")
    p = Fig(1180, 620, LABELS[name], alt)
    panel(p, 14, 48, 420, 250, "Four sources arrive, each with a claim", BLUE, "#f4f7fc", 1)
    rows = (("open textbooks", "license, page saved"), ("purchased books", "invoice on file"),
            ("mixed book set", "torrent"), ("vendor data set", "license, no document"))
    for k, (a, b) in enumerate(rows):
        y = 92 + k * 49
        p.rect(30, y, 388, 38, "#ffffff", BLUE, 1.4, rx=6, step=1)
        p.icon("document", 52, y + 19, 26, step=1)
        p.text(76, y + 24, a, 13.5, INK, "bold", anchor="start", step=1)
        p.text(224, y + 24, b, 13.5, INK, anchor="start", step=1)
    p.arrow([(438, 173), (482, 173)], color=INK, step=2)
    panel(p, 486, 48, 680, 250, "The gate asks two questions about the copy", PURPLE, "#f6f2fb", 2)
    lines(p, 502, 106, ["*Is there a right to hold it?", "license, purchase, public domain, own work"], 2, size=13.5, gap=22)
    lines(p, 838, 106, ["*Is the evidence on file?", "page, invoice, contract, approver"], 2, size=13.5, gap=22)
    for x, t, s, f, c in ((502, "ALLOW", ("right and evidence", "2 sources"), "#dff0df", GREEN),
                          (722, "HOLD", ("a claim, no evidence", "1 source"), "#fdebd0", ORANGE),
                          (942, "BLOCK", ("no right to the copy", "1 source, the torrent"), "#f8d7d3", RED)):
        p.rect(x, 154, 206, 86, f, c, 1.8, rx=8, step=2)
        p.text(x + 103, 180, t, 16, c, "bold", step=2)
        p.text(x + 103, 204, s[0], 13.5, INK, step=2); p.text(x + 103, 225, s[1], 13.5, INK, step=2)
    p.text(502, 272, "The gate never asks what the data is for: a good use does not repair a bad copy", 13.5, INK, "bold", anchor="start", step=2)
    panel(p, 14, 314, 760, 292, "Lineage: what the blocked source had already reached", RED, "#fdf3f2", 3)
    nodes = {"bad": (98, 392, "document", "mixed set"), "good": (98, 516, "document", "purchased"), "chunks": (310, 392, "document", "chunks v3"),
             "index": (540, 392, "database", "vector index"), "model": (540, 516, "chip", "custom model"), "eval": (310, 516, "checklist", "evaluation set")}
    for k, (x, y, ic, lab) in nodes.items():
        p.icon(ic, x, y, 52, label=lab, step=3, label_color=GREEN if k in ("good", "eval") else RED)
    p.arrow([(138, 388), (272, 388)], "chunked", RED, step=3)
    p.arrow([(348, 388), (500, 388)], "embedded", RED, step=3)
    p.arrow([(350, 412), (502, 496)], "tuned", RED, step=3)
    p.arrow([(138, 512), (272, 512)], "sampled", GREEN, step=3)
    lines(p, 636, 384, ["*Reached:", "3 artifacts", "", "*Clean:", "evaluation set"], 3, size=13.5, gap=24)
    panel(p, 788, 314, 378, 292, "Remove, in this order", GREEN, "#f1f8f1", 4)
    for k, t in enumerate(("Stop use, and ask what to preserve", "Source files in Amazon S3", "Chunks, then rebuild without the source",
                           "Vector index, then sync again", "Custom model, then tune again")):
        y = 358 + k * 38
        p.rect(804, y, 346, 30, "#ffffff", GREEN, 1.4, rx=6, step=4)
        p.text(816, y + 20, t, 13.5, INK, anchor="start", step=4)
    lines(p, 804, 574, ["*Keep the lineage record: it is the proof"], 4, size=13.5)
    p.save(OUT + name)


if __name__ == "__main__":
    ch18("ch18_shadow_library"); bk("bk_data_provenance"); print("ok")
