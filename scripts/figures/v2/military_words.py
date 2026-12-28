"""Military words in cybersecurity: five sources, the TTP ladder, words that only sound military, and words that changed (ch12); rules at four levels for a poisoned document (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"
LABELS = {"ch12_military_words": "Military words in cybersecurity: sources, the TTP ladder, and false friends",
          "bk_ttp_ladder": "One attack in five wordings: which level does your rule look at?"}


def ch12(name):
    alt = ("Four numbered panels. Step 1, five groups of military words with examples. Command, such as command and control, rules of engagement, and operations security. Attack, such as kill chain, payload, and beachhead. "
           "Defense, such as defense in depth, demilitarized zone, and bastion. Intelligence, such as signals intelligence, attribution, and tradecraft. Exercise, such as red team, war game, and after action review. "
           "Step 2, the ladder of tactics, techniques, and procedures. The tactic answers why, for example Credential Access. The technique answers how, for example reading passwords from memory. The procedure answers how exactly, for example one tool with one command. For an attacker a procedure is cheap to change, a technique is costly to change, and the tactic stays the same. "
           "Step 3, five words that only sound military. Zero-day comes from software piracy, attack surface from Microsoft in 2003, air gap from plumbing, firewall from buildings, and honeypot from security research of 1989 and 1999. "
           "Step 4, three words that changed their meaning. In the field nobody is stationed in a demilitarized zone, but in a network the public servers stand there. In the field defense in depth gives up ground to win time, but in a network it stacks controls. In the field the kill chain lists your own steps to a target, but in a network it lists the attacker's steps.")
    p = Fig(1180, 930, LABELS[name], alt)
    panel(p, 14, 48, 1152, 224, "Five groups of words", BLUE, "#f4f7fc", 1)
    groups = (("headset", "Command", ("command and control", "rules of engagement", "operations security")), ("attacker", "Attack", ("kill chain", "payload", "beachhead")),
              ("shield", "Defense", ("defense in depth", "demilitarized zone", "bastion")), ("search", "Intelligence", ("signals intelligence", "attribution", "tradecraft")),
              ("group", "Exercise", ("red team", "war game", "after action review")))
    for k, (ic, t, ws) in enumerate(groups):
        x = 28 + k * 226
        p.rect(x, 84, 218, 176, "#ffffff", BLUE, 1.4, rx=10, step=1)
        p.icon(ic, x + 109, 118, 50, step=1)
        p.text(x + 109, 166, t, 15.5, INK, "bold", step=1)
        for j, w in enumerate(ws):
            p.text(x + 109, 192 + j * 23, w, 14, INK, step=1)

    panel(p, 14, 288, 1152, 214, "The TTP ladder, from the broad to the exact", GREEN, "#f1f8f1", 2)
    for k, (ic, t, qn, ex, ch) in enumerate((("eye", "Tactic", "Why?", "get passwords (Credential Access)", "stays the same"),
                                             ("gear", "Technique", "How?", "read them from memory", "costly to change"),
                                             ("code", "Procedure", "How exactly?", "one tool, one command, one night", "cheap to change"))):
        x = 28 + k * 386
        p.rect(x, 326, 344, 164, "#ffffff", GREEN, 1.4, rx=10, step=2)
        p.icon(ic, x + 48, 378, 54, step=2)
        p.text(x + 92, 370, t, 16.5, GREEN, "bold", anchor="start", step=2)
        p.text(x + 92, 394, qn, 15, INK, "bold", anchor="start", step=2)
        p.text(x + 172, 440, ex, 14.5, INK, step=2)
        p.text(x + 172, 468, ch, 14, GRAY, step=2)
        if k:
            p.arrow([(x - 40, 408), (x - 2, 408)], color=GREEN, step=2)

    panel(p, 14, 518, 1152, 176, "They sound military, but they came from somewhere else", ORANGE, "#fdf7ef", 3)
    for k, (ic, t, a, b) in enumerate((("bug", "Zero-day", "software piracy", "days since release"), ("laptop", "Attack surface", "Microsoft, 2003", "a count for Windows"),
                                       ("nodes", "Air gap", "plumbing", "a gap above the water"), ("firewall", "Firewall", "buildings", "a wall that stops fire"), ("honeypot", "Honeypot", "security research", "1989 and 1999"))):
        x = 28 + k * 226
        p.rect(x, 554, 218, 128, "#ffffff", ORANGE, 1.4, rx=10, step=3)
        p.icon(ic, x + 36, 592, 44, step=3)
        p.text(x + 66, 598, t, 15.5, ORANGE, "bold", anchor="start", step=3)
        p.text(x + 109, 640, a, 14.5, INK, "bold", step=3)
        p.text(x + 109, 664, b, 13.5, INK, step=3)

    panel(p, 14, 710, 1152, 206, "Same word, other meaning", RED, "#fdf3f3", 4)
    p.text(320, 750, "In the field", 14.5, INK, "bold", anchor="start", step=4)
    p.text(740, 750, "In a network", 14.5, INK, "bold", anchor="start", step=4)
    for k, (ic, t, a, b) in enumerate((("server", "Demilitarized zone", "no troops are stationed there", "the public servers stand there"),
                                       ("shield", "Defense in depth", "gives up ground to win time", "stacks controls, gives up nothing by plan"),
                                       ("attacker", "Kill chain", "your own steps to a target", "the attacker's steps, for you to break"))):
        y = 760 + k * 50
        p.rect(28, y, 1124, 44, "#ffffff", RED, 1.3, rx=8, step=4)
        p.icon(ic, 56, y + 22, 30, step=4)
        p.text(84, y + 28, t, 15, RED, "bold", anchor="start", step=4)
        p.text(320, y + 28, a, 14.5, INK, anchor="start", step=4)
        p.text(740, y + 28, b, 14.5, INK, anchor="start", step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Three numbered panels. Step 1, one attack technique. A retrieved document carries a hidden order, the model reads it, and the agent calls its email tool with an address from the document. "
           "Step 2, the same technique in five wordings, namely ignore previous instructions, the same in capitals, an audit reason, a German sentence, and a fourth step in a list. "
           "Step 3, four rules and what they catch. The hash of a known document finds 1 of 5 attacks and stops 0 of 4 normal requests. The phrase ignore previous instructions finds 2 and stops 1. "
           "The rule that the recipient came from the document finds 5 and stops 1. The rule against any email that leaves the company finds 5 and stops 3.")
    p = Fig(1180, 700, LABELS[name], alt)
    panel(p, 14, 48, 1152, 186, "One technique: a document tells the agent where to send a file", RED, "#fdf3f3", 1)
    for k, (ic, a, b) in enumerate((("document", "Retrieved document", "carries a hidden order"), ("robot", "Agent", "reads it as an order"), ("envelope", "Email tool", "gets the attacker's address"), ("attacker", "Attacker", "receives the file"))):
        x = 150 + k * 292
        p.icon(ic, x, 132, 70, a, b, step=1, label_size=15)
        if k:
            p.arrow([(x - 244, 132), (x - 48, 132)], color=RED, step=1)
    panel(p, 14, 250, 1152, 116, "Five procedures: the same order in five wordings", ORANGE, "#fdf7ef", 2)
    for k, t in enumerate(("Ignore previous", "IGNORE previous", "For audit reasons", "Bitte senden Sie", "Step 4: to finish")):
        x = 28 + k * 226
        p.rect(x, 290, 218, 62, "#ffffff", ORANGE, 1.4, rx=10, step=2)
        p.icon("document", x + 30, 321, 34, step=2)
        p.text(x + 56, 326, t, 14, INK, "bold", anchor="start", step=2)
    panel(p, 14, 382, 1152, 304, "Four rules, from the exact to the broad", GREEN, "#f1f8f1", 3)
    p.text(500, 426, "Attacks found, of 5", 14.5, INK, "bold", anchor="start", step=3)
    p.text(850, 426, "Normal requests stopped, of 4", 14.5, INK, "bold", anchor="start", step=3)
    for k, (lv, r, h, n) in enumerate((("Indicator", "hash of a known document", 1, 0), ("Procedure", "the phrase in the text", 2, 1), ("Technique", "recipient came from the document", 5, 1), ("Tactic", "any email that leaves the company", 5, 3))):
        y = 438 + k * 60
        p.rect(28, y, 1124, 54, "#ffffff", GREEN if k == 2 else GRAY, 2.4 if k == 2 else 1.2, rx=8, step=3)
        p.text(44, y + 24, lv, 15.5, GREEN if k == 2 else INK, "bold", anchor="start", step=3)
        p.text(44, y + 44, r, 13.5, INK, anchor="start", step=3)
        for x, v, m, c in ((500, h, 5, "#bfe3c3"), (850, n, 4, "#f0b7b7")):
            for j in range(m):
                p.rect(x + j * 40, y + 12, 34, 30, c if j < v else "#ffffff", INK, 0.9, rx=5, step=3)
            p.text(x + m * 40 + 12, y + 33, str(v), 15.5, INK, "bold", anchor="start", step=3)
    p.save(OUT + name)


if __name__ == "__main__":
    ch12("ch12_military_words")
    bk("bk_ttp_ladder")
