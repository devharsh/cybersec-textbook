"""The author's Ph.D. thesis as three feasibility questions about security logs (ch17); a one-way path with a rateless code on AWS (bk)."""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"
LABELS = {"ch17_thesis_questions": "One thesis, three feasibility questions about security logs",
          "bk_rateless_logs": "Logs from a device over three paths, with no way to ask again"}


def line(p, pts, stroke, width, step, dash=False):
    d = ' stroke-dasharray="7 5"' if dash else ""
    p._add(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{stroke}" stroke-width="{width}"{d}/>', step)


def ch17(name):
    alt = ("Three numbered panels that follow a log line. Step 1, do the logs arrive. VaultBox protects lines in a buffer on the sensor, turns them into coded symbols, and sends them over a channel that loses and changes some. The collector rebuilds every line from any large enough set of good symbols. "
           "In the demo three copies of each line cost 600 messages and bring back 191 of 200 lines, and the rateless code costs 360 and brings back all 200. "
           "Step 2, can a server score the logs without reading them. SigML encrypts the features with CKKS on the client, the analytics server adds and multiplies on ciphertext, and only the client decrypts the score. "
           "Step 3, what replaces the functions that CKKS lacks. chiku fits a polynomial to the sigmoid. A chart from minus 10 to 10 shows the sigmoid, a Taylor cubic that leaves the chart near plus and minus 3, and a cubic of the chiku kind that stays close over the whole interval.")
    p = Fig(1180, 900, LABELS[name], alt)
    panel(p, 14, 48, 1152, 262, "Do the logs arrive? VaultBox, with a rateless code", BLUE, "#f4f7fc", 1)
    for x, ic, a, b in ((110, "server", "Sensor", "writes log lines"), (330, "lock", "Buffer", "keys that change each time"), (610, "tower", "Channel", "loses and changes some"), (850, "rack", "Collector", "rebuilds every line")):
        p.icon(ic, x, 140, 66, a, b, step=1, label_size=15)
    p.arrow([(156, 134), (284, 134)], step=1)
    p.arrow([(378, 134), (562, 134)], step=1, label="coded symbols")
    p.arrow([(658, 134), (802, 134)], step=1, label="any good ones")
    p.text(1040, 112, "Messages sent", 13.5, INK, "bold", step=1)
    p.text(1040, 136, "360 instead of 600", 14.5, BLUE, "bold", step=1)
    p.text(1040, 162, "for 200 lines in the demo", 13.5, INK, step=1)
    for k, (lab, v, t, c) in enumerate((("Three copies of each line", 191, "191 of 200 lines", "#f6d9ad"), ("Rateless code", 200, "200 of 200 lines", "#bfe3c3"))):
        y = 226 + k * 38
        p.text(40, y + 20, lab, 14, INK, anchor="start", step=1)
        p.rect(236, y + 2, v * 3.4, 26, c, INK, 0.8, rx=4, step=1)
        p.text(236 + v * 3.4 + 10, y + 20, t, 14, INK, "bold", anchor="start", step=1)

    panel(p, 14, 326, 1152, 190, "Can a server score them without reading them? SigML, with CKKS", PURPLE, "#f7f4fb", 2)
    for x, ic, a, b in ((130, "laptop", "Client", "encrypts, keeps the key"), (460, "envelope", "Encrypted features", "numbers from the log"), (790, "cloud", "Analytics server", "only adds and multiplies"), (1060, "checklist", "Score", "only the client reads it")):
        p.icon(ic, x, 418, 66, a, b, step=2, label_size=15)
    for x0, x1 in ((178, 412), (508, 742), (838, 1012)):
        p.arrow([(x0, 412), (x1, 412)], color=PURPLE, step=2)

    panel(p, 14, 532, 1152, 354, "What replaces the functions that CKKS lacks? chiku, with a polynomial", GREEN, "#f1f8f1", 3)
    x0, y0, w, h = 60, 586, 560, 260
    sx, sy = (lambda x: x0 + (x + 10) / 20 * w), (lambda y: y0 + h - (y + 0.3) / 1.6 * h)
    p.rect(x0, y0, w, h, "#ffffff", GRAY, 1.2, rx=4, step=3)
    for v in (0, 0.5, 1):
        line(p, [(x0, sy(v)), (x0 + w, sy(v))], "#d9dde2", 1, 3)
        p.text(x0 - 8, sy(v) + 5, f"{v:g}", 12.5, GRAY, anchor="end", step=3)
    for v in (-10, -5, 0, 5, 10):
        p.text(sx(v), y0 + h + 18, str(v), 12.5, GRAY, step=3)
    xs = [-10 + k * 0.1 for k in range(201)]
    sig = lambda x: 1 / (1 + math.exp(-x))
    tay = lambda x: 0.5 + x / 4 - x ** 3 / 48
    cub = lambda x: CUBIC[0] + CUBIC[1] * x + CUBIC[2] * x * x + CUBIC[3] * x ** 3
    line(p, [(sx(x), sy(tay(x))) for x in xs if -0.3 < tay(x) < 1.3 and abs(x) < 4.6], RED, 2.6, 3, True)
    line(p, [(sx(x), sy(sig(x))) for x in xs], INK, 3, 3)
    line(p, [(sx(x), sy(cub(x))) for x in xs], GREEN, 3, 3)
    for k, (c, t, s) in enumerate(((INK, "Sigmoid", "CKKS cannot compute it"), (RED, "Taylor, order 3", "good near 0, useless past 3"), (GREEN, "Fitted, order 3", "close on the whole interval"))):
        y = 612 + k * 58
        line(p, [(660, y), (704, y)], c, 3.4, 3, (k == 1))
        p.text(716, y + 1, t, 15, INK, "bold", anchor="start", step=3)
        p.text(716, y + 22, s, 13.5, INK, anchor="start", step=3)
    p.rect(660, 776, 482, 88, "#ffffff", GREEN, 1.4, rx=10, step=3)
    p.text(901, 806, "Mean error in the 2023 journal paper, order 3 on [-10, 10]", 13.5, INK, "bold", step=3)
    p.text(901, 830, "Chebyshev 0.0793, perceptron 0.0691", 14.5, GREEN, "bold", step=3)
    p.text(901, 853, "By another measure, squared log error, Chebyshev wins.", 13.5, INK, step=3)
    p.save(OUT + name)


CUBIC = (0.4999999, 0.1191332, -0.0, -0.0008189)


def bk(name):
    alt = ("Three numbered panels. Step 1, a device with an agent sends its audit records over three paths to a collector and cannot hear any answer. Path A loses 20 percent, path B loses 40 percent, and path C is blocked. "
           "Step 2, two ways to spend 180 packets. One record in each packet on every path brings back 54 of 60 records on average, and nobody knows in advance which ones are missing. One mix of about half of the records in each packet brings back all 60, because any 60 or so good packets are enough. "
           "Step 3, what each control answers. The code answers whether records arrive, a message authentication code answers whether they were changed, S3 Object Lock answers whether they can be deleted later, and encryption answers who can read them.")
    p = Fig(1180, 760, LABELS[name], alt)
    panel(p, 14, 48, 1152, 246, "Three paths, and no way back", BLUE, "#f4f7fc", 1)
    p.icon("robot", 110, 166, 74, "Agent on a device", "writes audit records", step=1, label_size=15)
    p.icon("cloud", 1060, 166, 80, "Collector on AWS", "cannot ask again", step=1, label_size=15)
    for k, (ic, t, c) in enumerate((("satellite", "Path A loses 20%", GREEN), ("wifi", "Path B loses 40%", ORANGE), ("cross", "Path C is blocked", RED))):
        y = 108 + k * 66
        p.icon(ic, 470, y, 44, step=1)
        p.text(504, y + 5, t, 15, c, "bold", anchor="start", step=1)
        p.arrow([(196, y), (438, y)], color=c, step=1, dash=(k == 2))
        if k < 2:
            p.arrow([(664, y), (960, y)], color=c, step=1)
    panel(p, 14, 310, 1152, 216, "The same 180 packets, spent in two ways", ORANGE, "#fdf7ef", 2)
    for k, (t, s, v, r, c) in enumerate((("One record in each packet", "every record once on each path", RESULT[0], f"{RESULT[0]} of 60 on average", "#f6d9ad"),
                                         ("A mix of records in each packet", "any 60 or so good packets are enough", RESULT[1], f"{RESULT[1]} of 60 records", "#bfe3c3"))):
        y = 356 + k * 82
        p.text(40, y + 22, t, 15, INK, "bold", anchor="start", step=2)
        p.text(40, y + 45, s, 13.5, INK, anchor="start", step=2)
        p.rect(330, y + 6, v * 10, 40, c, INK, 0.8, rx=5, step=2)
        p.text(330 + v * 10 + 14, y + 32, r, 15.5, INK, "bold", anchor="start", step=2)
    panel(p, 14, 542, 1152, 204, "Four questions, four controls", GREEN, "#f1f8f1", 3)
    for k, (ic, a, b) in enumerate((("nodes", "Did it arrive?", "rateless code"), ("fingerprint", "Was it changed?", "message code (HMAC)"), ("lock", "Can it be deleted?", "S3 Object Lock"), ("key", "Who can read it?", "encryption"))):
        p.icon(ic, 160 + k * 288, 636, 62, a, b, step=3, label_size=15)
    p.save(OUT + name)


RESULT = (54, 60)

if __name__ == "__main__":
    ch17("ch17_thesis_questions")
    bk("bk_rateless_logs")
