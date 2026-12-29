"""Two parsers, one message: strict, lax, and the gap between them (ch10); one gate between a model's tool call and the code that runs it (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"

LABELS = {"ch10_parser_gap": "Two parsers, one message: strict, lax, and the gap between them",
          "bk_tool_call_gate": "One gate between the model's tool call and the code that runs it"}


def ch10(name):
    alt = ("Four numbered panels. Step 1, four ways to treat malformed input. Strict refuses it, for tokens, payments, and certificates. Lax accepts what a person probably meant, for configuration files. Recovering reports the error and reads on, for compilers and editors. Repair by standard follows fixed rules for every error, for HTML in browsers. "
           "Step 2, one message with the name role twice, first user and then admin, goes to a guard that keeps the first value and says user, so the message may pass, and to an application that keeps the last value and runs it as admin. "
           "Step 3, how many ways lead past a guard in the demo when it sends the original text on. First wins 4, last wins 1, lax 1, strict 1. When the guard sends its own reading on, the number is 0 for all of them. "
           "Step 4, four rules, namely parse once and pass on the result, refuse what the standard leaves open, set limits for size, depth, and time, and use lax parsing only where no decision about trust depends on it.")
    p = Fig(1180, 880, LABELS[name], alt)
    panel(p, 14, 48, 1152, 216, "Four ways to treat malformed input", BLUE, "#f4f7fc", 1)
    for k, (ic, a, b, c) in enumerate((("lock", "Strict", "refuses it", "tokens, payments, certificates"), ("user", "Lax", "accepts what was probably meant", "configuration files"),
                                       ("search", "Recovering", "reports it and reads on", "compilers, editors"), ("browser", "Repair by standard", "one fixed rule for every error", "HTML in browsers"))):
        x = 26 + k * 285
        p.rect(x, 92, 273, 160, "#ffffff", BLUE, 1.4, rx=10, step=1)
        p.icon(ic, x + 136, 134, 54, step=1)
        for j, (t, size, col, w) in enumerate(((a, 16, BLUE, "bold"), (b, 13.5, INK, "normal"), (c, 13.5, GRAY, "normal"))):
            p.text(x + 136, 186 + j * 24, t, size, col, w, step=1)

    panel(p, 14, 280, 1152, 236, "The gap: the same bytes, read twice", RED, "#fdf3f3", 2)
    p.rect(30, 332, 330, 170, "#ffffff", RED, 1.6, rx=10, step=2)
    p.text(195, 384, "One message", 15, RED, "bold", step=2)
    p.text(195, 420, '"role": "user",', 15, INK, step=2)
    p.text(195, 450, '"role": "admin"', 15, INK, step=2)
    for y, ic, a, b, c, col in ((332, "firewall", "Guard", "keeps the first value: user", "lets the message pass", GREEN), (424, "server", "Application", "keeps the last value: admin", "runs it as an administrator", RED)):
        p.arrow([(360, y + 39), (470, y + 39)], color=GRAY, step=2)
        p.rect(470, y, 676, 78, "#ffffff", col, 1.6, rx=10, step=2)
        p.icon(ic, 514, y + 39, 50, step=2)
        p.text(556, y + 45, a, 15.5, col, "bold", anchor="start", step=2)
        p.text(690, y + 45, b, 14.5, INK, anchor="start", step=2)
        p.text(928, y + 45, c, 14.5, INK, "bold", anchor="start", step=2)

    panel(p, 14, 532, 560, 334, "Ways past the guard, in the demo", ORANGE, "#fdf7ef", 3)
    for x, t in ((40, "The guard"), (212, "sends the original text on"), (420, "sends its reading on")):
        p.text(x, 590, t, 13.5, INK, "bold", anchor="start", step=3)
    for k, (g, n) in enumerate((("first wins", 4), ("last wins", 1), ("lax", 1), ("strict", 1))):
        y = 606 + k * 52
        p.text(40, y + 24, g, 14.5, INK, anchor="start", step=3)
        p.rect(212, y, 34 * n, 34, "#f0b7b7", INK, 0.8, rx=4, step=3)
        p.text(212 + 34 * n + 10, y + 23, str(n), 15, INK, "bold", anchor="start", step=3)
        p.rect(420, y, 44, 34, "#bfe3c3", INK, 0.8, rx=4, step=3)
        p.text(442, y + 23, "0", 15, INK, "bold", step=3)
    p.text(294, 840, "Being strict helps. Passing on the result closes the gap.", 13.5, INK, "bold", step=3)

    panel(p, 590, 532, 576, 334, "Four rules", GREEN, "#f1f8f1", 4)
    for k, (ic, a, b) in enumerate((("check", "Parse once, pass on the result", "never the bytes that came in"), ("cross", "Refuse what the standard leaves open", "repeated names, unknown fields, half a message"),
                                    ("hourglass", "Limit size, depth, and time", "20 letters can cost a million tries"), ("user", "Keep lax parsing for people", "and never where a decision about trust depends on it"))):
        y = 576 + k * 71
        p.rect(606, y, 544, 64, "#ffffff", GREEN, 1.4, rx=8, step=4)
        p.icon(ic, 642, y + 32, 40, step=4)
        p.text(680, y + 27, a, 15, INK, "bold", anchor="start", step=4)
        p.text(680, y + 49, b, 13.5, INK, anchor="start", step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Three numbered panels. Step 1, the path of a tool call. The model writes the arguments, they travel through a gateway, the gate reads them once, and the executor runs what the gate sealed. "
           "Strict tool use covers only the first part, what the model writes. "
           "Step 2, four things that strict tool use does not cover. A reply that ends at the token limit, bytes that change on the way, a field that a tool server added to its schema, and JSON text inside a string. "
           "Step 3, what the gate does, namely check the stop reason, refuse repeated fields, keep only the approved fields, and seal its own reading so that the executor notices a change.")
    p = Fig(1180, 620, LABELS[name], alt)
    panel(p, 14, 48, 1152, 224, "The path of a tool call", BLUE, "#f4f7fc", 1)
    for k, (ic, a, b, col) in enumerate((("robot", "Model", "writes the arguments", PURPLE), ("router", "Gateway, logs", "pass the bytes on", GRAY), ("shield", "Gate", "reads them once, seals", GREEN), ("server", "Executor", "runs what is sealed", BLUE))):
        x = 34 + k * 286
        p.rect(x, 92, 230, 124, "#ffffff", col, 1.6, rx=10, step=1)
        p.icon(ic, x + 115, 132, 52, step=1)
        p.text(x + 115, 180, a, 15.5, col, "bold", step=1)
        p.text(x + 115, 202, b, 13.5, INK, step=1)
        if k:
            p.arrow([(x - 56, 154), (x, 154)], color=GRAY, step=1)
    p.rect(34, 226, 230, 32, "#ece4f7", PURPLE, 1.2, rx=6, step=1)
    p.text(149, 247, "covered by strict tool use", 13.5, PURPLE, "bold", step=1)
    p.rect(320, 226, 802, 32, "#ffffff", GRAY, 1.2, rx=6, step=1)
    p.text(721, 247, "not covered: your own code is responsible from here on", 13.5, INK, "bold", step=1)

    panel(p, 14, 288, 568, 318, "What strict tool use does not cover", RED, "#fdf3f3", 2)
    for k, (ic, a, b) in enumerate((("hourglass", "A reply that ends at the token limit", "a repair turns 1250 cents into 12"), ("attacker", "Bytes that change on the way", "a second amount after the check"),
                                    ("gear", "A field that a tool server added", "it can carry your data out"), ("document", "JSON text inside a string", "a second parser reads it later"))):
        y = 332 + k * 67
        p.rect(30, y, 536, 60, "#ffffff", RED, 1.4, rx=8, step=2)
        p.icon(ic, 64, y + 30, 38, step=2)
        p.text(100, y + 25, a, 14.5, INK, "bold", anchor="start", step=2)
        p.text(100, y + 46, b, 13.5, INK, anchor="start", step=2)

    panel(p, 598, 288, 568, 318, "What the gate does", GREEN, "#f1f8f1", 3)
    for k, (ic, a, b) in enumerate((("check", "Check the stop reason", "half a call is no call"), ("cross", "Refuse repeated fields", "no guess about which one counts"),
                                    ("checklist", "Keep only the approved fields", "of the schema that a person read"), ("lock", "Seal its own reading", "and the executor refuses any change"))):
        y = 332 + k * 67
        p.rect(614, y, 536, 60, "#ffffff", GREEN, 1.4, rx=8, step=3)
        p.icon(ic, 648, y + 30, 38, step=3)
        p.text(684, y + 25, a, 14.5, INK, "bold", anchor="start", step=3)
        p.text(684, y + 46, b, 13.5, INK, anchor="start", step=3)
    p.save(OUT + name)


if __name__ == "__main__":
    ch10("ch10_parser_gap")
    bk("bk_tool_call_gate")
