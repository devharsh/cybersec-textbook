#!/usr/bin/env python3
"""Figures for the December 2026 additions to Chapters 3, 4, and 11.

assets/figures/v2/ch03_evil_twin.svg       evil twin and forged deauthentication, and what stops each
assets/figures/v2/ch04_physical_race.svg   deter, detect, delay, respond as a race against time
assets/figures/v2/ch11_access_matrix.svg   one access matrix stored as an ACL and as a capability list

The icons are the symbols already used by the other v2 figures, so the look stays the same. The PNG copies are made
with rsvg-convert. Run from anywhere:  python3 scripts/figures/course_merge_2026_12.py
"""
import glob
import html
import pathlib
import re
import subprocess

V2 = pathlib.Path(__file__).resolve().parents[2] / "assets" / "figures" / "v2"
FONT = 'font-family="Helvetica, Arial, sans-serif"'
BLUE, GREEN, RED, ORANGE, INK, GREY = "#1f4e9c", "#2e7d32", "#c0392b", "#d9822b", "#1f2933", "#52606d"
PALE = {BLUE: "#eef4fc", GREEN: "#eef8ef", RED: "#fdf0ee", ORANGE: "#fef5e7", GREY: "#f5f7fa"}


def library():
    """Collect every icon symbol and every shared gradient or filter from the existing figures."""
    sym, defs = {}, {}
    for f in sorted(glob.glob(str(V2 / "*.svg"))):
        s = open(f).read()
        for m in re.finditer(r'<symbol id="([^"]+)".*?</symbol>', s, re.S):
            sym.setdefault(m.group(1), m.group(0))
        for m in re.finditer(r'<(linearGradient|radialGradient|filter) id="([^"]+)".*?</\1>', s, re.S):
            defs.setdefault(m.group(2), m.group(0))
    return sym, defs


SYM, DEFS = library()


class Fig:
    def __init__(self, name, title, desc, w=1100, h=520):
        self.name, self.title, self.desc, self.w, self.h = name, title, desc, w, h
        self.body, self.icons, self.colors, self.steps = [], set(), set(), 0

    def add(self, xml, step=0):
        self.steps = max(self.steps, step)
        self.body.append(f'<g class="st s{step}">{xml}</g>' if step else xml)

    def text(self, x, y, t, size=13, color=INK, bold=False, anchor="middle", step=0, halo=False):
        h = ' stroke="#ffffff" stroke-width="5" stroke-linejoin="round" paint-order="stroke"' if halo else ""
        self.add(f'<text x="{x}" y="{y}" {FONT} font-size="{size}" fill="{color}" font-weight="{"bold" if bold else "normal"}" '
                 f'text-anchor="{anchor}"{h}>{html.escape(t)}</text>', step)

    def icon(self, k, x, y, s=80, step=0):
        self.icons.add(k)
        self.add(f'<use href="#i-{k}" x="{x - s / 2}" y="{y - s / 2}" width="{s}" height="{s}"/>', step)

    def box(self, x, y, w, h, color, step=0, fill=None, rx=12):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill or PALE[color]}" stroke="{color}" stroke-width="2"/>', step)

    def arrow(self, x1, y1, x2, y2, color, step=0, dash=False):
        self.colors.add(color)
        d = ' stroke-dasharray="7 5"' if dash else ""
        self.add(f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{color}" stroke-width="2.6"{d} marker-end="url(#a-{color[1:]})"/>', step)

    def num(self, x, y, n, color, step=None):
        self.add(f'<circle cx="{x}" cy="{y}" r="11" fill="{color}" stroke="#ffffff" stroke-width="2"/>'
                 f'<text x="{x}" y="{y + 4.5}" {FONT} font-size="13" fill="#ffffff" font-weight="bold" text-anchor="middle">{n}</text>', step or n)

    def save(self):
        sym = "\n".join(SYM["i-" + k] for k in sorted(self.icons))
        need, queue = {}, sym
        while True:
            new = [r for r in re.findall(r"url\(#([^)]+)\)", queue) if r not in need and r in DEFS]
            if not new:
                break
            for r in new:
                need[r] = DEFS[r]
            queue = "".join(need[r] for r in new)
        marks = "".join(f'<marker id="a-{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                        f'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in sorted(self.colors))
        css = "".join(f".s{i}{{animation-delay:{0.9 * (i - 1):.2f}s}}" for i in range(1, self.steps + 1))
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" '
               f'aria-labelledby="t d"><title id="t">{html.escape(self.title)}</title><desc id="d">{html.escape(self.desc)}</desc>\n'
               f'<style>@media (prefers-reduced-motion: no-preference){{.st{{animation:fig-in .7s ease-out both}}{css}}}'
               f'@keyframes fig-in{{from{{opacity:0}}to{{opacity:1}}}}</style>\n<defs>{"".join(need.values())}{marks}\n{sym}</defs>\n'
               f'<rect width="{self.w}" height="{self.h}" fill="#ffffff"/>\n'
               f'<text x="{self.w / 2}" y="30" {FONT} font-size="19" fill="{INK}" font-weight="bold" text-anchor="middle">{html.escape(self.title)}</text>\n'
               + "\n".join(self.body) + "\n</svg>\n")
        out = V2 / f"{self.name}.svg"
        out.write_text(svg)
        subprocess.run(["rsvg-convert", "-z", "2", "-o", str(out.with_suffix(".png")), str(out)], check=True)


def evil_twin():
    f = Fig("ch03_evil_twin", "An evil twin pushes a client off the real network and waits for it to return",
            "A laptop is connected to the real access point named example-lab. An attacker sends forged deauthentication frames, the laptop disconnects and "
            "joins a second access point with the same name, and its traffic now passes through the attacker. Protected Management Frames stop the forged "
            "frames, and a checked server certificate stops the login to the twin.", h=540)
    f.icon("laptop", 150, 250, 96); f.text(150, 322, "Client", 15, bold=True); f.text(150, 341, "looks for example-lab", 12, GREY)
    f.icon("wifi", 560, 105, 60); f.text(610, 96, "Real access point", 15, bold=True, anchor="start"); f.text(610, 115, "example-lab, channel 6", 12, GREY, anchor="start")
    f.icon("attacker", 560, 372, 84); f.text(620, 352, "Attacker with an evil twin", 15, RED, True, "start"); f.text(620, 371, "example-lab, channel 11, stronger signal", 12, GREY, anchor="start")
    f.arrow(215, 222, 520, 118, GREEN, 1); f.text(330, 150, "connected", 13, GREEN, True, step=1, halo=True); f.num(205, 196, 1, GREEN)
    f.arrow(512, 340, 222, 252, RED, 2, dash=True); f.text(405, 274, "forged deauthentication", 13, RED, True, step=2, halo=True); f.num(520, 316, 2, RED)
    f.arrow(210, 292, 508, 388, ORANGE, 3); f.text(330, 372, "reconnects to the same name", 13, ORANGE, True, step=3, halo=True); f.num(200, 312, 3, ORANGE)
    f.box(885, 60, 195, 105, GREEN, 4); f.icon("shield", 915, 112, 44, 4); f.text(945, 92, "Stops step 2", 13, GREEN, True, "start", 4)
    f.text(945, 113, "Protected", 12, anchor="start", step=4); f.text(945, 129, "Management", 12, anchor="start", step=4); f.text(945, 145, "Frames (802.11w)", 12, anchor="start", step=4); f.num(1066, 60, 4, GREEN)
    f.box(885, 215, 195, 105, GREEN, 5); f.icon("certificate", 915, 267, 44, 5); f.text(945, 247, "Stops step 3", 13, GREEN, True, "start", 5)
    f.text(945, 268, "802.1X with a", 12, anchor="start", step=5); f.text(945, 284, "checked server", 12, anchor="start", step=5); f.text(945, 300, "certificate", 12, anchor="start", step=5); f.num(1066, 215, 5, GREEN)
    f.box(60, 440, 980, 74, GREY)
    f.text(80, 466, "A shared password does not help.", 14, INK, True, "start")
    f.text(80, 488, "Anyone who knows the password can build a perfect twin. A wireless intrusion detection system finds the twin by its hardware address,", 13, INK, anchor="start")
    f.text(80, 505, "because example-lab is being announced by a device that is not on your list.", 13, INK, anchor="start")
    f.save()


def race():
    f = Fig("ch04_physical_race", "Only the delay that comes after detection counts",
            "Two timelines of the same break-in. The fence takes 60 seconds, the outer door 90 and the cage 120, and guards need 180 seconds. With the first alarm on "
            "the fence, 210 seconds of delay remain and the guards arrive 30 seconds early. With the first alarm on the door, only 120 seconds remain and the "
            "guards are 60 seconds late.", h=550)
    x0, k = 190, 2.45                     # left edge and pixels per second
    X = lambda t: x0 + k * t
    segs = [(0, 60, "Climb the fence", "60 s"), (60, 150, "Force the outer door", "90 s"), (150, 270, "Cut the cage", "120 s")]
    for row, (y, det, who, color, res) in enumerate([(130, 60, "First alarm on the fence", GREEN, "Guards arrive 30 seconds before the cage opens"),
                                                      (350, 150, "First alarm on the outer door", RED, "Guards arrive 60 seconds after the cage opens")]):
        st = 1 + 3 * row
        f.text(30, y - 36, who, 16, color, True, "start")
        f.icon("attacker", 85, y + 24, 52); f.icon("user2", 85, y + 88, 46)
        f.text(125, y + 28, "Intruder", 12, GREY, anchor="start"); f.text(125, y + 92, "Guards", 12, GREY, anchor="start")
        for a, b, t, s in segs:
            late = a >= det
            f.box(X(a), y, k * (b - a), 48, BLUE if late else GREY, st, rx=5)
            f.text((X(a) + X(b)) / 2, y + 21, t, 13, BLUE if late else GREY, True, step=st); f.text((X(a) + X(b)) / 2, y + 38, s, 12, BLUE if late else GREY, step=st)
        f.num(X(0) + 2, y - 2, st, BLUE)
        f.add(f'<path d="M{X(det)} {y - 22} L{X(det)} {y + 112}" stroke="{ORANGE}" stroke-width="2.4" stroke-dasharray="5 4"/>', st + 1)
        f.text(X(det) + 22, y - 12, "alarm", 13, ORANGE, True, "start", st + 1); f.num(X(det), y - 22, st + 1, ORANGE)
        f.arrow(X(det) + 3, y + 84, X(det + 180), y + 84, color, st + 2); f.text(X(det + 90), y + 76, "guards on the way, 180 s", 13, color, True, step=st + 2, halo=True)
        f.num(X(det + 180) + 18, y + 84, st + 2, color)
        f.text(30, y + 130, res, 14, color, True, "start", st + 2)
    f.text(550, 533, "The barriers and the guards are the same. Only the place of the first sensor changed.", 14, INK, True)
    f.save()


def matrix():
    f = Fig("ch11_access_matrix", "One access matrix, stored by column or by row",
            "A matrix with three people in the rows and three objects in the columns. Reading one column gives the access control list of the payroll file. Reading one "
            "row gives the capability list of Ana. Each form makes a different question easy.", h=540)
    users, objs = ["Ana", "Ben", "Cy"], ["Payroll", "Roster", "Printer"]
    R = [["read, write", "", "print"], ["read", "read", ""], ["", "read, write", "print"]]
    cx, cy, cw, ch = 455, 150, 128, 62
    for j, o in enumerate(objs):
        f.icon("document" if j < 2 else "desktop", cx + cw * j + cw / 2, 95, 36); f.text(cx + cw * j + cw / 2, 134, o, 14, INK, True)
    for i, u in enumerate(users):
        f.icon("user", 365, cy + ch * i + ch / 2 - 4, 38); f.text(392, cy + ch * i + ch / 2 + 5, u, 14, INK, True, "start")
        for j in range(3):
            col = GREEN if j == 0 else BLUE if i == 0 else GREY
            f.box(cx + cw * j, cy + ch * i, cw, ch, GREY, rx=0, fill="#ffffff"); f.text(cx + cw * j + cw / 2, cy + ch * i + ch / 2 + 5, R[i][j] or "(none)", 13, INK if R[i][j] else "#7b8794")
    f.add(f'<rect x="{cx - 3}" y="{cy - 5}" width="{cw + 6}" height="{ch * 3 + 10}" rx="8" fill="none" stroke="{GREEN}" stroke-width="4"/>', 1)
    f.num(cx - 3, cy + ch * 3 + 5, 1, GREEN)
    f.add(f'<rect x="{cx - 9}" y="{cy - 1}" width="{cw * 3 + 14}" height="{ch + 2}" rx="8" fill="none" stroke="{BLUE}" stroke-width="4"/>', 2)
    f.num(cx + cw * 3 + 5, cy, 2, BLUE)
    f.box(40, 365, 495, 150, GREEN, 1); f.icon("checklist", 85, 415, 56, 1)
    f.text(125, 393, "One column: an access control list", 15, GREEN, True, "start", 1)
    f.text(125, 417, "Payroll: Ana read, write; Ben read", 13, INK, anchor="start", step=1)
    f.text(125, 446, "Easy: who can read the payroll file?", 13, INK, True, "start", 1)
    f.text(125, 468, "Hard: what can Ana reach? Check every object.", 13, INK, anchor="start", step=1); f.text(125, 494, "Example: Linux file modes, Windows permissions", 12, GREY, anchor="start", step=1)
    f.box(565, 365, 495, 150, BLUE, 2); f.icon("key", 610, 415, 56, 2)
    f.text(650, 393, "One row: a capability list", 15, BLUE, True, "start", 2)
    f.text(650, 417, "Ana: Payroll read, write; Printer print", 13, INK, anchor="start", step=2)
    f.text(650, 446, "Easy: what must we revoke when Ana leaves?", 13, INK, True, "start", 2)
    f.text(650, 468, "Hard: who can print? Check every person.", 13, INK, anchor="start", step=2); f.text(650, 494, "Example: a bearer token, which works for whoever holds it", 12, GREY, anchor="start", step=2)
    f.save()


if __name__ == "__main__":
    evil_twin(); race(); matrix()
