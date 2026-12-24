"""Chapters 5, 9, 11, and 12: RADIUS and TACACS+ paths, a lost phone, the planes of a software-defined network, and cluster quorum."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {
    "ch11_aaa_paths": "Two AAA protocols, two jobs: getting on the network and getting into the router",
    "ch11_lost_phone": "A lost phone: server-side steps work at once, device commands wait for the phone",
    "ch11_sdn_planes": "Software-defined networking: one controller decides, many switches carry it out",
    "ch11_cluster_quorum": "A cluster that survives failure: health checks, quorum, and fencing",
    "ch11_flow_table": "Three packets, one flow table: the highest priority that matches wins",
    "ch11_trust_direction": "Trust points at the users, and access points at the files",
    "ch11_patch_days": "Where the days go: four waits between a patch and a patched machine",
    "ch11_access_review": "An access review: two lists that come from different places, and what the difference shows",
    "ch12_spike_hides": "A burst that hides itself: the same ten hours under two rules",
    "ch05_raid_parity": "One parity disk: it can replace a missing block, and it cannot name a wrong one",
    "ch09_ticket_life": "The life of a ticket after the account is locked",
}


def aaa(name):
    alt = ("Two rows. Top row, RADIUS: step 1, a laptop asks a switch to join and the switch forwards the request to a RADIUS "
           "server over UDP 1812. Step 2, an observer on the path reads the user name and attributes, and only the password is "
           "hidden. Step 3, one reply accepts the user and assigns VLAN 20. Bottom row, TACACS+: step 4, an engineer signs in to a "
           "router, which asks a TACACS+ server over TCP 49. Step 5, the whole body is obscured and only the header is readable. "
           "Step 6, the server allows a show command, denies a configure command, and logs both.")
    p = Fig(1180, 640, LABELS[name], alt)
    p.zone(14, 48, 1152, 276, "RADIUS: access to the network", BLUE, "#f4f7fc")
    p.icon("laptop", 100, 160, 84, "staff laptop", "wants to join", step=1)
    p.icon("switch", 360, 160, 92, "switch or access point", "the RADIUS client", step=1)
    p.icon("server", 1056, 156, 88, "RADIUS server", "users and policy", step=1)
    p.arrow([(152, 160), (306, 160)], "EAP or password", BLUE, step=1)
    p.arrow([(416, 144), (1004, 144)], "request, UDP 1812", BLUE, step=1)
    p.badge(1, 200, 116, step=1)
    p.box(520, 218, 352, 88, "On the wire: user=nemo   port=Gi1/0/7\npassword=0dbe708d93d4...\nOnly the password is hidden", step=2, kind="note", size=13.5)
    p.icon("eye", 478, 262, 48, step=2); p.badge(2, 890, 232, step=2, color=ORANGE)
    p.arrow([(1004, 178), (416, 178)], "one reply: accept + VLAN 20", GREEN, step=3, label_dy=20); p.badge(3, 940, 200, step=3, color=GREEN)
    p.zone(14, 340, 1152, 286, "TACACS+: administration of the network devices", PURPLE, "#f7f3fb")
    p.icon("user-laptop", 100, 452, 84, "network engineer", "signs in by SSH", step=4)
    p.icon("router", 360, 452, 92, "router", "asks before each command", step=4)
    p.icon("server", 1056, 448, 88, "TACACS+ server", "rules for each command", step=4)
    p.arrow([(152, 452), (306, 452)], "sign-in", PURPLE, step=4)
    p.arrow([(416, 436), (1004, 436)], "three separate exchanges, TCP 49", PURPLE, step=4); p.badge(4, 200, 408, step=4, color=PURPLE)
    p.box(452, 474, 250, 72, "On the wire: header, then\ncf0ef500efc7e26c...\nThe whole body is obscured", step=5, kind="note", size=13.5); p.badge(5, 452, 474, step=5, color=ORANGE)
    p.box(722, 474, 250, 72, "show interfaces: allowed\nconfigure terminal: denied\nBoth are logged", step=6, kind="ok", size=13.5, style="normal"); p.badge(6, 722, 474, step=6, color=GREEN)
    p.text(590, 600, "Both hide data with MD5 and a shared secret. Run each one inside TLS: RADIUS on TCP 2083, TACACS+ on TCP 300.", 15, INK, "bold", step=6)
    p.save(OUT + name)


def phone(name):
    alt = ("Six numbered steps after a phone is lost. Step 1, the user reports it at once. Step 2, sessions and tokens are revoked at "
           "the identity provider, which works even if the phone is off. Step 3, lock and locate commands go to the phone. Step 4, the "
           "wipe depends on ownership: work data only on a personal phone, everything on a company phone. Step 5, the device "
           "certificate is revoked. Step 6, the result is recorded. A band at the bottom says a wipe needs the phone powered on and "
           "connected, so encryption and the passcode protect the data until it is confirmed.")
    p = Fig(1180, 610, LABELS[name], alt)
    p.zone(14, 48, 1152, 210, "On the server: works at once, even if the phone is off", GREEN, "#f1f8f1")
    p.icon("user", 110, 150, 74, "user reports", "day or night", step=1); p.badge(1, 160, 104, step=1, color=GREEN)
    p.icon("key", 420, 150, 70, "sessions revoked", "at the identity provider", step=2); p.badge(2, 470, 104, step=2, color=GREEN)
    p.icon("certificate", 740, 150, 70, "certificate revoked", "no Wi-Fi, no VPN", step=5); p.badge(5, 790, 104, step=5, color=GREEN)
    p.icon("logbook", 1040, 150, 70, "recorded", "what it held, what was confirmed", step=6); p.badge(6, 1090, 104, step=6, color=GREEN)
    p.arrow([(166, 150), (366, 150)], color=INK, step=2)
    p.zone(14, 274, 1152, 226, "On the phone: waits for power and a connection", ORANGE, "#fdf7ef")
    p.icon("phone", 420, 382, 84, "lock and locate", "remote command", step=3); p.badge(3, 480, 330, step=3, color=ORANGE)
    p.arrow([(420, 226), (420, 330)], color=INK, step=3)
    p.box(640, 312, 236, 72, "Personal phone (BYOD)\nwipe work data only", step=4, kind="ok", size=14)
    p.box(640, 402, 236, 72, "Company phone\nwipe everything", step=4, kind="danger", size=14)
    p.arrow([(470, 372), (632, 350)], color=INK, step=4); p.arrow([(470, 392), (632, 434)], color=INK, step=4)
    p.badge(4, 600, 392, step=4, color=ORANGE)
    lines(p, 900, 344, ["Personal photos stay", "", "", "", "The next owner finds nothing"], 4, size=13.5, gap=22)
    p.arrow([(740, 304), (740, 226)], color=INK, step=5)
    p.arrow([(796, 150), (986, 150)], color=INK, step=6)
    p.icon("lock", 60, 556, 50, step=6)
    p.text(96, 551, "A thief who removes the SIM card and stays off Wi-Fi never receives the wipe.", 15, INK, "bold", anchor="start", step=6)
    p.text(96, 574, "Until the wipe is confirmed, storage encryption and a passcode with a retry limit protect the data.", 14, INK, anchor="start", step=6)
    p.save(OUT + name)


def sdn(name):
    alt = ("Layers of a software-defined network. Step 1, applications at the top state what the network should do. Step 2, they call "
           "the northbound interface, a web API. Step 3, the controller holds the network map and turns requests into rules. Step 4, it "
           "sends rules over the southbound interface. Step 5, three switches in the forwarding plane match packets against the rules. "
           "Step 6, the management plane on the side configures everything. Red notes mark an attack on each layer: an application with "
           "too many rights, a stolen controller account, a rogue controller on a link without TLS, and a flood of unknown packets.")
    p = Fig(1180, 720, LABELS[name], alt)
    X, W = 14, 700
    p.zone(X, 48, W, 128, "Application plane", BLUE, "#f4f7fc", step=1); p.badge(1, X + W - 24, 70, step=1)
    for x, i, t in ((150, "shield", "quarantine app"), (364, "search", "monitoring app"), (578, "gear", "routing app")): p.icon(i, x, 112, 50, t, step=1, label_size=13.5)
    p.zone(X, 256, W, 140, "Control plane", PURPLE, "#f7f3fb", step=3); p.badge(3, X + W - 24, 278, step=3, color=PURPLE)
    p.icon("server", 364, 322, 74, "SDN controller", step=3, label_size=14)
    p.text(150, 330, "the map of\nthe network", 14, INK, step=3); p.text(580, 330, "turns intent\ninto rules", 14, INK, step=3)
    p.arrow([(364, 180), (364, 250)], "northbound interface: web API", BLUE, step=2, both=True, label_dx=14, label_anchor="start"); p.badge(2, 340, 215, step=2)
    p.zone(X, 480, W, 146, "Forwarding plane", GREEN, "#f1f8f1", step=5); p.badge(5, X + W - 24, 502, step=5, color=GREEN)
    for x in (150, 364, 578): p.icon("switch", x, 552, 74, "match, then act", step=5, label_size=13.5)
    p.arrow([(364, 400), (364, 474)], "southbound interface: OpenFlow, NETCONF", PURPLE, step=4, both=True, label_dx=14, label_anchor="start"); p.badge(4, 340, 437, step=4, color=PURPLE)
    p.zone(730, 48, 126, 578, "Management", MUTED, "#f5f6f8", step=6); p.badge(6, 793, 96, step=6, color=MUTED)
    p.icon("user-laptop", 793, 200, 66, "administrators", step=6, label_size=13)
    p.icon("logbook", 793, 356, 56, "logs", step=6, label_size=13); p.icon("gear", 793, 520, 56, "updates", step=6, label_size=13)
    A = ((62, "Application with too many rights", "Give each one only the calls it needs"),
         (266, "Stolen controller account", "Own network, MFA, patches, logs"),
         (398, "Rogue controller, link without TLS", "TLS with certificates on both ends"),
         (510, "Flood of unknown packets", "Rate limits, and a default rule that drops"))
    for y, a, b in A:
        p.box(874, y, 292, 96, "", kind="danger"); p.icon("devil", 902, y + 28, 30)
        p.text(924, y + 34, a, 13.5, RED, "bold", anchor="start"); p.icon("shield", 902, y + 68, 28); p.text(924, y + 73, b, 13, INK, anchor="start")
    p.text(590, 670, "Whoever controls the controller controls every switch at once: that is the strength of SDN and its largest risk.", 15.5, INK, "bold")
    p.save(OUT + name)


def quorum(name):
    alt = ("Two panels. Left, step 1: a load balancer checks three web servers, sends requests to two healthy ones, and skips one that "
           "returns errors. Right, steps 2 to 5: five cluster nodes are split by a broken link into three and two. The three hold three "
           "of five votes and keep the service. The two stop. The majority fences the two by cutting their power, and then takes the "
           "shared storage.")
    p = Fig(1180, 620, LABELS[name], alt)
    p.zone(14, 48, 400, 556, "Notice a failure: health checks", BLUE, "#f4f7fc", step=1)
    p.icon("group", 70, 320, 66, "users", step=1); p.icon("hub", 196, 320, 70, "load balancer", step=1, label_size=14); p.arrow([(108, 320), (154, 320)], color=INK, step=1)
    for y, ok, t in ((140, 1, "web 1"), (320, 0, "web 2"), (500, 1, "web 3")):
        p.icon("server", 344, y, 72, t, "page test passes" if ok else "ping works, page fails", step=1, label_size=14)
        p.arrow([(238, 320), (304, y)], color=GREEN if ok else RED, step=1, dash=not ok)
    p.icon("cross", 274, 300, 26, step=1); p.badge(1, 390, 70, step=1)
    p.zone(430, 48, 736, 556, "Agree on who is in charge: quorum and fencing", PURPLE, "#f7f3fb")
    p.rect(452, 92, 392, 190, "#e8f5e9", GREEN, 2, rx=12, step=3); p.rect(896, 92, 250, 190, "#fdecea", RED, 2, rx=12, step=4)
    for i, x in enumerate((512, 648, 784)): p.icon("server", x, 156, 74, f"node {i + 1}", step=2, label_size=14)
    for i, x in enumerate((960, 1082)): p.icon("server", x, 156, 74, f"node {i + 4}", step=2, label_size=14)
    p.icon("cross", 870, 156, 40, step=2); p.badge(2, 870, 206, step=2, color=ORANGE); p.text(870, 108, "link\ndown", 13, RED, "bold", step=2)
    p.text(648, 262, "3 of 5 votes: keeps the service", 16, GREEN, "bold", step=3); p.badge(3, 474, 114, step=3, color=GREEN)
    p.text(1021, 262, "2 of 5 votes: stops", 16, RED, "bold", step=4); p.badge(4, 1124, 114, step=4, color=RED)
    p.arrow([(780, 288), (1000, 410)], color=ORANGE, step=5); p.icon("lightning" if "lightning" in icons.ICONS else "warning", 1040, 420, 58, "power switch", "cuts nodes 4 and 5 off", step=5, label_size=14)
    p.badge(5, 890, 326, step=5, color=ORANGE); p.text(800, 384, "fence first", 14, ORANGE, "bold", step=5)
    p.arrow([(648, 288), (648, 396)], color=GREEN, step=5); p.icon("database", 648, 440, 78, "shared storage", "one owner at a time", step=5, label_size=14)
    p.text(520, 350, "then take the disk", 14, GREEN, "bold", step=5)
    p.text(798, 566, "Without a majority rule, both halves write to the same disk. That is split-brain.", 15, INK, "bold", step=5)
    p.save(OUT + name)


def flows(name):
    alt = ("A switch with a flow table of three rules, checked from the highest priority down. Step 1, three packets arrive. Step 2, staff "
           "traffic to port 443 matches priority 200 and goes to the records server. Step 3, staff traffic to port 22 matches priority 100 and "
           "goes to the inspection tool. Step 4, a packet from an unknown address reaches the table-miss rule with priority 0 and is dropped. "
           "Step 5, in red above the others, a rule with priority 300 that an attacker added copies the web traffic to a second port.")
    p = Fig(1180, 640, LABELS[name], alt)
    p.zone(14, 48, 262, 520, "Packets that arrive", BLUE, "#f4f7fc", step=1); p.badge(1, 252, 70, step=1)
    for y, ic, a, b in ((196, "laptop", "staff, port 443", "10.0.1.10"), (330, "laptop", "staff, port 22", "10.0.1.10"), (464, "attacker", "unknown, port 443", "10.0.9.9")):
        p.icon(ic, 145, y, 72, a, b, step=1, label_size=14)
    p.zone(330, 48, 480, 520, "Flow table of the switch: read from the top", PURPLE, "#f7f3fb", step=1)
    rows = ((156, 2, "priority 200", "staff to server, TCP 443", "output: port 2", GREEN, "ok"), (290, 3, "priority 100", "staff to server, any other", "output: port 3", ORANGE, "note"),
            (424, 4, "priority 0 (table-miss)", "matches everything", "drop", MUTED, "plain"))
    for y, st, a, b, c, col, kind in rows:
        p.box(352, y, 436, 80, "", step=st, kind=kind); p.text(372, y + 32, a, 15.5, INK, "bold", anchor="start", step=st)
        p.text(372, y + 58, b, 14, INK, anchor="start", step=st); p.text(770, y + 46, c, 15, col if col != MUTED else RED, "bold", anchor="end", step=st)
    p.box(352, 78, 436, 62, "", step=5, kind="danger"); p.icon("devil", 378, 109, 32, step=5)
    p.text(402, 104, "priority 300, added by an intruder", 15, RED, "bold", anchor="start", step=5); p.text(402, 126, "anyone to server, TCP 443: ports 2 AND 3", 13.5, INK, anchor="start", step=5)
    p.badge(5, 800, 78, step=5, color=RED)
    for y, st, col in ((196, 2, GREEN), (330, 3, ORANGE), (464, 4, RED)): p.arrow([(212, y), (346, y)], color=col, step=st); p.badge(st, 304, y - 24, step=st, color=col)
    p.icon("database", 1010, 190, 84, "records server", "port 2", step=2); p.arrow([(794, 196), (952, 196)], "web traffic", GREEN, step=2)
    p.icon("search", 1010, 330, 72, "inspection tool", "port 3", step=3); p.arrow([(794, 330), (952, 330)], "to be examined", ORANGE, step=3)
    p.icon("trash", 1010, 460, 64, "dropped", step=4); p.arrow([(794, 464), (952, 464)], "no rule wanted it", RED, step=4)
    p.text(590, 606, "The service still works after step 5, so nobody complains. Only a comparison with the approved list shows the extra rule.", 15.5, INK, "bold", step=5)
    p.save(OUT + name)


def trust(name):
    alt = ("Two panels. Left, step 1: the hospital domain, which owns files, trusts the university domain, which owns users; the trust arrow "
           "points from hospital to university. Step 2: access runs the other way, from university staff to hospital files, and hospital staff get "
           "nothing at the university. Right, step 3: forest A trusts forest B and forest B trusts forest C, but A does not trust C. Step 4: a "
           "direct trust between A and C, added to solve one ticket, closes the gap.")
    p = Fig(1180, 600, LABELS[name], alt)
    p.zone(14, 48, 566, 480, "Direction: a one-way trust", BLUE, "#f4f7fc", step=1)
    p.icon("database", 118, 230, 92, "hospital domain", "owns the files", step=1); p.icon("group", 474, 230, 92, "university domain", "owns the users", step=1)
    p.arrow([(182, 200), (410, 200)], "trusts", PURPLE, step=1, width=3.2, size=16); p.badge(1, 210, 172, step=1, color=PURPLE)
    p.arrow([(410, 256), (182, 256)], "may open files", GREEN, step=2, width=3.2, size=16, label_dy=24); p.badge(2, 382, 284, step=2, color=GREEN)
    p.box(40, 372, 514, 130, "Access runs against the trust.\nUniversity staff can use hospital files.\nHospital staff get nothing at the university.\nA two-way trust is two one-way trusts.", step=2, kind="note", size=15.5)
    p.zone(600, 48, 566, 480, "Reach: trust between forests does not chain", ORANGE, "#fdf7ef", step=3)
    for x, y, t in ((680, 190, "forest A"), (884, 190, "forest B"), (1088, 190, "forest C")): p.icon("nodes", x, y, 84, t, step=3)
    p.arrow([(730, 190), (834, 190)], "trusts", PURPLE, step=3, width=3, size=15); p.arrow([(934, 190), (1038, 190)], "trusts", PURPLE, step=3, width=3, size=15)
    p.badge(3, 1140, 78, step=3, color=ORANGE)
    p.icon("cross", 884, 316, 42, step=3); p.text(884, 356, "A does not trust C", 16, RED, "bold", step=3)
    p.arrow([(690, 392), (1078, 392)], "a direct trust, added for one ticket", RED, step=4, dash=True, width=3, size=15); p.badge(4, 640, 392, step=4, color=RED)
    p.text(884, 440, "Now every weak account in C", 15.5, INK, "bold", step=4); p.text(884, 462, "is a possible door into A.", 15.5, INK, "bold", step=4)
    p.text(590, 566, "Before you create a trust: one-way if possible, named groups only, and a date on which it ends.", 16, INK, "bold", step=4)
    p.save(OUT + name)


def patchdays(name):
    alt = ("Two timelines in days from the publication of a patch. Today: step 1, about 3.5 days until the weekly scan; step 2, 6 days for "
           "approval; step 3, about 14 days until the monthly window; step 4, a tail of 28 more days for the machines that missed the window. "
           "Step 5, attack code appears on day 5, before the approval. Below, step 6: with a daily scan, approval in advance, and a weekly window, "
           "the average machine is patched around day 5, and an emergency path finishes within two days.")
    p = Fig(1180, 560, LABELS[name], alt)
    x0, k = 92, 20.4; X = lambda d: x0 + d * k
    p.icon("document", 44, 170, 58, "patch", "day 0", step=1, label_size=14)
    def bar(y, a, b, t, col, st, fill, dash=False):
        p.rect(X(a), y, (b - a) * k, 62, fill, col, 2, rx=6, step=st, dash=dash)
        if t: p.text((X(a) + X(b)) / 2, y + 37, t, 14.5, INK, "bold", step=st)
    p.text(X(0), 74, "Today: weekly scan, a board, a monthly window (average wait of each step)", 16, INK, "bold", anchor="start", step=1)
    bar(140, 0, 3.5, "scan", BLUE, 1, "#dbe8f8"); p.badge(1, X(1.75), 124, step=1)
    bar(140, 3.5, 9.5, "", PURPLE, 2, "#e9dff3"); p.text(X(7.4), 177, "approval", 14.5, INK, "bold", step=2); p.badge(2, X(6.5), 124, step=2, color=PURPLE)
    bar(140, 9.5, 23.5, "waiting for the monthly window", ORANGE, 3, "#fde9cf"); p.badge(3, X(16.5), 124, step=3, color=ORANGE)
    bar(140, 23.5, 51.5, "1 machine in 10 missed the window: 28 more days", MUTED, 4, "#eceff1", dash=True); p.badge(4, X(37.5), 124, step=4, color=MUTED)
    p.text(X(0), 306, "After three changes: daily scan, approval in advance, weekly window", 16, INK, "bold", anchor="start", step=6)
    bar(340, 0, 0.5, "", BLUE, 6, "#dbe8f8"); bar(340, 0.5, 4.0, "window", ORANGE, 6, "#fde9cf"); bar(340, 4.0, 11, "", MUTED, 6, "#eceff1", dash=True); p.badge(6, X(12), 371, step=6, color=GREEN, pin=True)
    p.text(X(12.9), 365, "half a day for the scan, half a week for the window", 14.5, INK, "bold", anchor="start", step=6); p.text(X(12.9), 385, "machines that missed it wait 7 days more", 14, INK, anchor="start", step=6)
    bar(440, 0, 1.6, "", RED, 6, "#fdecea"); p.text(X(5.9), 476, "emergency path: within two days, for flaws under attack", 14.5, INK, "bold", anchor="start", step=6)
    p.poly([(X(5), 100), (X(5), 282)], stroke=RED, width=3, step=5, dash=True); p.poly([(X(5), 322), (X(5), 512)], stroke=RED, width=3, step=5, dash=True)
    p.icon("bug", X(5), 534, 40, step=5); p.text(X(5) + 34, 540, "day 5: working attack code", 15.5, RED, "bold", anchor="start", step=5); p.badge(5, X(5) + 26, 258, step=5, color=RED)
    for d in (0, 10, 20, 30, 40, 50): p.text(X(d), 226, f"day {d}", 13, MUTED, step=1)
    p.save(OUT + name)


def review(name):
    alt = ("Six numbered steps from left to right. Step 1, the personnel list says who should be here. Step 2, the directory says which accounts can sign in. "
           "Step 3, a program compares the two lists. Step 4, it finds an account of a person who has left, an account with no owner, and two duties that "
           "one person must not hold together. Step 5, each finding becomes a command, and somebody tries whether it worked. Step 6, before the lists go to "
           "the managers, ten wrong permissions are added, and the number that comes back marked shows whether anybody is reading.")
    p = Fig(1180, 560, LABELS[name], alt)
    p.icon("document", 100, 130, 84, "personnel list", "who should be here", step=1); p.badge(1, 44, 84, step=1)
    p.icon("database", 100, 330, 84, "directory", "who can sign in", step=2); p.badge(2, 44, 284, step=2)
    p.icon("search", 330, 230, 92, "compare", step=3); p.badge(3, 330, 158, step=3, color=PURPLE)
    p.arrow([(170, 160), (282, 208)], None, INK, step=3, width=2.8); p.arrow([(170, 316), (282, 256)], None, INK, step=3, width=2.8)
    rows = [("user", "Omar has left", "and can still sign in", "let the account expire,", "then try the old SSH key"),
            ("server", "svc-old has no owner", "not used for 540 days", "find the owner first,", "then disable and watch"),
            ("group", "Ruth holds two duties", "creates and approves payments", "move the approval", "to another person")]
    p.zone(446, 48, 344, 384, "Findings", RED, "#fdf3f2", step=4); p.zone(850, 48, 316, 384, "A change that somebody else could make", GREEN, "#f2f9f3", step=5)
    p.arrow([(384, 230), (442, 230)], None, INK, step=4, width=2.8)
    for i, (ic, a, b, c, d) in enumerate(rows):
        y = 124 + i * 122
        p.icon(ic, 496, y, 62, step=4); p.text(540, y - 4, a, 16, INK, "bold", anchor="start", step=4); p.text(540, y + 18, b, 14.5, INK, anchor="start", step=4)
        p.arrow([(794, y), (846, y)], None, GREEN, step=5, width=2.8)
        p.text(1008, y - 4, c, 15.5, INK, "bold", step=5); p.text(1008, y + 18, d, 15.5, INK, "bold", step=5)
    p.badge(4, 764, 76, step=4, color=RED); p.badge(5, 1140, 404, step=5, color=GREEN, pin=True)
    p.box(150, 462, 1016, 66, "Is anybody reading? Put ten wrong permissions into the list before it goes to the managers,\nand count how many come back marked.", step=6, kind="note", size=16)
    p.badge(6, 118, 495, step=6, color=ORANGE, pin=True)
    p.save(OUT + name)


def spike(name):
    alt = ("Two bar charts of the same ten hours of failed logins: about 20 an hour, and one hour with 95. Step 1, the quiet hours. Step 2, the burst. "
           "Step 3, left, the limit of mean plus three standard deviations is 25.0 without the burst and 95.1 with it, just above the burst, so there is no alert. "
           "Step 4, right, the limit built on the median is 27.7, and the burst is far above it, so there is an alert.")
    data = [21, 19, 22, 20, 18, 23, 95, 21, 19, 22]
    p = Fig(1180, 560, LABELS[name], alt)
    base, k = 456, 3.3; Y = lambda v: base - v * k
    for side, (x0, head, col, fill) in enumerate(((14, "Rule 1: mean plus 3 standard deviations", RED, "#fdf6f5"), (600, "Rule 2: median plus 3 scaled median deviations", GREEN, "#f4faf5"))):
        st = 3 + side
        p.zone(x0, 48, 566, 460, head, col, fill, step=1)
        for i, v in enumerate(data):
            burst = v > 50; x = x0 + 62 + i * 48
            p.rect(x, Y(v), 34, v * k, "#f3b6ae" if burst else "#cfe0f3", RED if burst else BLUE, 1.6, rx=3, step=2 if burst else 1)
            p.text(x + 17, base + 20, str(v), 13.5, INK, "bold" if burst else "normal", step=2 if burst else 1)
        p.text(x0 + 283, base + 42, "failed logins in each hour", 13.5, MUTED, step=1)
    p.badge(1, 46, 430, step=1, pin=True); p.badge(2, 418, 168, step=2, color=RED)
    p.poly([(60, Y(95.1)), (556, Y(95.1))], stroke=RED, width=3, step=3, dash=True); p.text(70, Y(95.1) - 12, "limit 95.1, moved up by the burst itself", 15.5, RED, "bold", anchor="start", step=3)
    p.poly([(60, Y(25.0)), (556, Y(25.0))], stroke=MUTED, width=2, step=3, dash=True); p.text(70, Y(25.0) - 10, "25.0 without the burst", 14.5, MUTED, "bold", anchor="start", step=3)
    p.text(190, 250, "no alert", 24, RED, "bold", step=3); p.badge(3, 116, 243, step=3, color=RED)
    p.poly([(646, Y(27.7)), (1142, Y(27.7))], stroke=GREEN, width=3, step=4, dash=True); p.text(656, Y(27.7) - 10, "limit 27.7", 15.5, GREEN, "bold", anchor="start", step=4)
    p.text(776, 250, "alert", 24, GREEN, "bold", step=4); p.badge(4, 716, 243, step=4, color=GREEN)
    p.text(590, 540, "One extreme hour changes the mean and the deviation. It hardly moves the middle of a sorted list.", 16, INK, "bold", step=4)
    p.save(OUT + name)


def parity(name):
    alt = ("Two rows of four data disks and a parity disk that hold one stripe. Top row, step 1: the parity block is the XOR of the four data blocks. "
           "Step 2, disk 3 fails, and the array knows which block is missing. Step 3, the XOR of the other four blocks gives the missing block, plum cake 18. "
           "Bottom row, step 4: disk 2 returns 925 where it stored 125 and reports no error. Step 5, the parity check says that the stripe is wrong and "
           "not which block. Step 6, a checksum for each block names disk 2, and the XOR of the others repairs it.")
    p = Fig(1180, 620, LABELS[name], alt)
    good = ["rye bread 40", "oat rolls 125", "plum cake 18", "flat bread 60", "XOR of the four"]
    X = lambda i: 104 + i * 136
    for row, (y0, head, col, fill) in enumerate(((48, "A disk that is dead", BLUE, "#f4f7fc"), (326, "A disk that is wrong and does not say so", ORANGE, "#fff8ee"))):
        st = 1 if row == 0 else 4
        p.zone(14, y0, 1152, 262, head, col, fill, step=st)
        for i, b in enumerate(good):
            hurt = i == (2 if row == 0 else 1); s2 = 2 if row == 0 else 4
            p.icon("database", X(i), y0 + 96, 76, step=st)
            p.text(X(i), y0 + 158, "parity" if i == 4 else f"disk {i + 1}", 14.5, INK, "bold", step=st)
            label = ("no answer" if row == 0 else "oat rolls 925") if hurt else b
            p.text(X(i), y0 + 180, label, 14, RED if hurt else INK, "bold" if hurt else "normal", step=s2 if hurt else st)
            if hurt: p.raw(f'<rect x="{X(i) - 62}" y="{y0 + 48}" width="124" height="144" rx="10" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"/>', step=s2)
    p.badge(1, 648, 88, step=1, pin=True); p.badge(2, 376, 88, step=2, color=RED, pin=True)
    p.arrow([(722, 146), (784, 146)], None, GREEN, step=3, width=2.8)
    p.box(790, 100, 360, 92, "XOR of the other four blocks\n= plum cake 18\nThe block is back.", step=3, kind="ok", size=15.5); p.badge(3, 790, 100, step=3, color=GREEN)
    p.text(590, 286, "The array knows which block is missing, so one XOR is enough.", 15.5, INK, "bold", step=3)
    p.badge(4, 240, 366, step=4, color=RED, pin=True)
    p.arrow([(722, 402), (784, 402)], None, ORANGE, step=5, width=2.8)
    p.box(790, 362, 360, 78, "Parity check: this stripe is wrong.\nWhich block? No answer.", step=5, kind="note", size=15.5); p.badge(5, 790, 362, step=5, color=ORANGE)
    p.box(790, 460, 360, 78, "Checksum for each block: disk 2.\nRepair it from the other four.", step=6, kind="ok", size=15.5); p.badge(6, 790, 460, step=6, color=GREEN)
    p.arrow([(970, 442), (970, 458)], None, GREEN, step=6, width=2.8)
    p.text(590, 568, "Rewriting the parity instead would make the stripe consistent and keep the wrong number.", 15.5, INK, "bold", step=6)
    p.save(OUT + name)


def ticket(name):
    alt = ("A timeline of seven days. Step 1, a user signs in with a password and receives a ticket that is good for 10 hours, which her computer renews. Step 2, the ticket is copied by a thief. "
           "Step 3, the account is locked, and a new sign-in with the password is refused. Step 4, the copied ticket is still renewed without a password, "
           "10 hours at a time. Step 5, after 7 days no renewal is possible, and the ticket ends. Below, two repairs. Step 6, shorter lifetimes for important accounts: "
           "4 hours and no longer. Step 7, end the sessions and the tickets themselves, and test what still works.")
    p = Fig(1180, 560, LABELS[name], alt)
    x0, k = 110, 144; X = lambda d: x0 + d * k
    p.poly([(X(0), 300), (X(7) + 30, 300)], stroke=INK, width=2.4, step=1)
    for d in range(8): p.text(X(d), 326, "sign-in" if d == 0 else f"day {d}", 14, MUTED, step=1)
    h = 7 / 18
    p.text(590, 70, "Measured on MIT Kerberos 1.20 with the limits that Active Directory uses by default: 10 hours, renewable for 7 days", 14.5, MUTED, step=1)
    for i in range(18):                                    # before the theft the renewals are her own computer's
        mine = i < 3; p.rect(X(i * h) + 2, 236, h * k - 4, 50, "#dbe8f8" if mine else "#fdecea", BLUE if mine else RED, 1.6, rx=5, step=1 if mine else 4 if i > 5 else 2)
    p.icon("user", X(0) + 6, 118, 58, "Ana signs in", "her computer renews", step=1, label_size=14.5); p.badge(1, X(0) - 42, 100, step=1)
    p.icon("attacker", X(1) + 38, 118, 58, "the ticket is copied", "from memory", step=2, label_size=14.5); p.badge(2, X(1) - 6, 100, step=2, color=RED)
    p.icon("lock", X(2) + 86, 118, 56, "the account is locked", "new sign-in refused", step=3, label_size=14.5); p.badge(3, X(2) + 42, 100, step=3, color=PURPLE)
    p.text(X(5) - 16, 128, "The old ticket is renewed, 10 hours at a time.", 15.5, RED, "bold", step=4); p.text(X(5) - 16, 152, "Nobody asks for a password.", 15.5, RED, "bold", step=4); p.badge(4, X(5) - 16, 90, step=4, color=RED)
    p.poly([(X(7), 180), (X(7), 306)], stroke=GREEN, width=3.4, step=5); p.text(X(7) - 12, 206, "last renewal: day 7", 15, GREEN, "bold", anchor="end", step=5); p.badge(5, X(7) + 24, 206, step=5, color=GREEN, pin=True)
    p.zone(14, 356, 1152, 186, "What shortens this", GREEN, "#f2f9f3", step=6)
    p.box(60, 404, 510, 112, "Shorter lifetimes for important accounts:\n4 hours, and no renewal after that\n(Protected Users in Active Directory)", step=6, kind="ok", size=16); p.badge(6, 60, 404, step=6, color=GREEN)
    p.box(610, 404, 510, 112, "Lock the account, end its sessions,\nand then try the old ticket yourself.\nWrite down how long it still worked.", step=7, kind="note", size=16); p.badge(7, 610, 404, step=7, color=ORANGE)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    aaa("ch11_aaa_paths"); phone("ch11_lost_phone"); sdn("ch11_sdn_planes"); quorum("ch11_cluster_quorum")
    flows("ch11_flow_table"); trust("ch11_trust_direction"); patchdays("ch11_patch_days")
    review("ch11_access_review"); spike("ch12_spike_hides")
    parity("ch05_raid_parity"); ticket("ch09_ticket_life"); print("ok")
