"""Figures for the topics added in December 2026: converged networks (ch03), one system through the RMF (ch05), SIEM sizing
(ch12), a query through a data warehouse (ch17), and cloud jurisdiction (ch18)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {
    "ch03_converged": "Voice and storage on the data network: four kinds of traffic, one switch",
    "ch05_rmf_one_system": "One system through the Risk Management Framework",
    "ch12_siem_sizing": "Sizing a SIEM: from events per second to storage and people",
    "ch17_warehouse_access": "One query through a data warehouse, and the check at each step",
    "ch18_cloud_jurisdiction": "One set of records, two legal systems",
}


def converged(name):
    alt = ("One switch in the middle carries four kinds of traffic. Step 1, a desk phone sets up a call with a call server using SIP, "
           "port 5060, or 5061 inside TLS. Step 2, voice travels from phone to phone as RTP, and SRTP encrypts it. Step 3, a server "
           "reads a storage array with iSCSI on TCP 3260. Step 4, another server uses FCoE, which is Ethernet without an IP header. "
           "Step 5, an attacker on the same flat network can reach all of them.")
    p = Fig(1180, 660, LABELS[name], alt)
    p.zone(14, 48, 1152, 262, "Voice VLAN", BLUE, "#f4f7fc"); p.zone(14, 420, 1152, 226, "Storage VLANs", GREEN, "#f1f8f1")
    p.icon("switch", 590, 364, 110, step=1); p.text(662, 352, "one switch", 14, INK, "bold", anchor="start", step=1)
    p.icon("headset", 130, 140, 76, "desk phone A", step=1); p.icon("server", 590, 126, 74, "call server", step=1); p.icon("headset", 1050, 140, 76, "desk phone B", step=2)
    p.arrow([(182, 126), (546, 126)], "SIP: sets up the call, port 5060, or 5061 with TLS", BLUE, step=1); p.badge(1, 206, 104, step=1)
    p.arrow([(182, 246), (998, 246)], "RTP: the voice itself, UDP. SRTP encrypts it.", PURPLE, step=2, both=True); p.badge(2, 206, 270, step=2, color=PURPLE)
    p.icon("server", 110, 504, 74, "server 1", step=3); p.icon("database", 480, 504, 78, "storage array", step=3)
    p.arrow([(158, 504), (430, 504)], "iSCSI in TCP 3260", GREEN, step=3); p.badge(3, 176, 480, step=3, color=GREEN)
    p.text(294, 540, "CHAP checks the login only.\nIPsec protects the data.", 13, INK, step=3)
    p.icon("server", 700, 504, 74, "server 2", step=4); p.icon("database", 1080, 504, 78, "storage array", step=4)
    p.arrow([(748, 504), (1030, 504)], "FCoE: no IP header", ORANGE, step=4); p.badge(4, 766, 480, step=4, color=ORANGE)
    p.text(890, 540, "An IP firewall never sees it.\nThe switch must keep it apart.", 13, INK, step=4)
    p.icon("attacker", 250, 362, 70, step=5); p.badge(5, 206, 340, step=5, color=RED)
    p.arrow([(294, 364), (524, 364)], "flat network: reaches all of it", RED, step=5)
    p.save(OUT + name)


def rmf(name):
    alt = ("Six numbered steps for a disease reporting portal. Step 1, three information types are rated for confidentiality, integrity, "
           "and availability. Step 2, the highest value in each column is the high-water mark, and one high makes the system high "
           "impact. Step 3, the baseline: 149 controls for low, 287 for moderate, 370 for high. Step 4, controls are common, hybrid, or "
           "system-specific. Step 5, an assessor tests and lists weaknesses in a plan of action. Step 6, an official signs an "
           "authorization, adds conditions, or denies it. Monitoring continues afterward.")
    p = Fig(1180, 660, LABELS[name], alt)
    panel(p, 14, 48, 560, 262, "Rate each information type", BLUE, "#f4f7fc", 1)
    heads = ("", "Confidentiality", "Integrity", "Availability"); xs = (30, 210, 332, 454); C = {"Low": "#dff0df", "Moderate": "#fdebd0", "High": "#f8d7d3", "n/a": "#ffffff"}
    for x, h in zip(xs[1:], heads[1:]): p.text(x + 56, 104, h, 13, INK, "bold", step=1)
    rows = (("Case reports", "Moderate", "Moderate", "Moderate"), ("Outbreak alerts", "Low", "High", "Moderate"), ("Weekly statistics", "n/a", "Moderate", "Low"))
    for i, r in enumerate(rows):
        y = 116 + i * 44; p.text(xs[0], y + 24, r[0], 14, INK, "bold", anchor="start", step=1)
        for x, v in zip(xs[1:], r[1:]): p.rect(x, y, 112, 36, C[v], "#7b8794", 1.2, rx=5, step=1); p.text(x + 56, y + 23, v, 13.5, INK, step=1)
    p.text(xs[0], 280, "High-water mark", 14, PURPLE, "bold", anchor="start", step=2)
    for x, v in zip(xs[1:], ("Moderate", "High", "Moderate")): p.rect(x, 256, 112, 38, C[v], PURPLE, 2.6, rx=5, step=2); p.text(x + 56, 280, v, 14, INK, "bold", step=2)
    p.badge(2, 186, 275, step=2, color=PURPLE)
    panel(p, 606, 48, 560, 262, "Pick the baseline that matches", ORANGE, "#fdf7ef", 3)
    for i, (n, t, f) in enumerate(((149, "Low", "#dff0df"), (287, "Moderate", "#fdebd0"), (370, "High: this system", "#f8d7d3"))):
        y = 96 + i * 60; p.rect(626, y, n * 0.9, 42, f, "#7b8794", 1.4, rx=5, step=3); p.text(638, y + 27, t, 14, INK, "bold", anchor="start", step=3)
        p.text(626 + n * 0.9 + 10, y + 27, f"{n} controls and enhancements" if i == 0 else str(n), 14, INK, anchor="start", step=3)
    p.text(626, 294, "Then tailor it, and write down why. Or split the alert service out.", 13.5, INK, anchor="start", step=3)
    p.arrow([(574, 180), (606, 180)], color=INK, step=3)
    panel(p, 14, 340, 368, 300, "Sort by who provides it", GREEN, "#f1f8f1", 4)
    for y, i, a, b in ((408, "door", "Common", "guards and generators, once for all"), (490, "logbook", "Hybrid", "agency log platform, your log feed"), (572, "code", "System-specific", "only the portal team")):
        p.icon(i, 54, y, 46, step=4); p.text(90, y - 2, a, 14.5, INK, "bold", anchor="start", step=4); p.text(90, y + 18, b, 13, INK, anchor="start", step=4)
    panel(p, 406, 340, 368, 300, "Assess", BLUE, "#f4f7fc", 5)
    p.icon("checklist", 470, 438, 74, step=5); p.icon("search", 520, 470, 44, step=5)
    lines(p, 556, 420, ["An independent", "assessor tests"], 5, size=14, gap=20)
    p.box(426, 520, 328, 96, "Plan of action and milestones\nweakness, owner, date\nweakness, owner, date", step=5, kind="note", size=13.5)
    panel(p, 798, 340, 368, 300, "Decide", RED, "#fdf3f2", 6)
    p.icon("user", 862, 440, 76, "authorizing official", step=6, label_size=13)
    lines(p, 930, 412, ["*Authorize", "*Authorize with conditions", "*Deny"], 6, size=14.5, gap=28)
    p.text(818, 566, "A signature that accepts the remaining\nrisk. It is not proof of security.", 13.5, INK, anchor="start", step=6)
    p.text(818, 620, "Monitoring keeps it current.", 13.5, INK, anchor="start", step=6)
    p.arrow([(886, 310), (330, 340)], color=INK, step=4); p.arrow([(382, 490), (406, 490)], color=INK, step=5); p.arrow([(774, 490), (798, 490)], color=INK, step=6)
    p.save(OUT + name)


def siem(name):
    alt = ("Six steps. Step 1, five sources with event rates and daily volumes: endpoint agents 50.5 gigabytes, firewalls 32.7, cloud "
           "audit 14.3, DNS 8.1, identity 4.3. Step 2, the total is 110 gigabytes a day. Step 3, hot storage for 14 days, 2.2 terabytes. "
           "Step 4, warm storage to day 90, 2.9 terabytes. Step 5, cold storage to day 365, 3.6 terabytes. Step 6, 180 alerts a day "
           "need 36 hours of triage, the work of six analysts.")
    p = Fig(1180, 640, LABELS[name], alt)
    p.zone(14, 48, 470, 578, "Sources: rate times event size", BLUE, "#f4f7fc", step=1); p.badge(1, 460, 70, step=1)
    S = (("desktop", "endpoint agents", "650 EPS x 900 B", 50.5), ("firewall", "firewalls", "900 EPS x 420 B", 32.7), ("cloud", "cloud audit", "110 EPS x 1,500 B", 14.3),
         ("nodes", "DNS", "520 EPS x 180 B", 8.1), ("idcard", "identity", "45 EPS x 1,100 B", 4.3))
    for i, (ic, a, b, g) in enumerate(S):
        y = 124 + i * 102; p.icon(ic, 62, y, 56, step=1); p.text(104, y - 4, a, 14.5, INK, "bold", anchor="start", step=1); p.text(104, y + 16, b, 13, INK, anchor="start", step=1)
        p.rect(244, y - 17, g * 3, 34, "#bcd3f0", BLUE, 1.4, rx=4, step=1); p.text(244 + g * 3 + 8, y + 5, f"{g} GB", 13.5, INK, "bold", anchor="start", step=1)
    p.rect(520, 236, 130, 120, "#ffffff", PURPLE, 2.4, rx=12, step=2); p.text(585, 286, "110 GB", 21, PURPLE, "bold", step=2); p.text(585, 312, "every day", 14, INK, step=2); p.badge(2, 585, 356, step=2, color=PURPLE)
    p.arrow([(484, 296), (520, 296)], color=INK, step=2)
    T = (("Hot", "days 0 to 14, search in seconds", "2.2 TB", "#f8d7d3", RED, 3), ("Warm", "to day 90, compressed", "2.9 TB", "#fdebd0", ORANGE, 4), ("Cold", "to day 365, cheap and slow", "3.6 TB", "#dbe7f7", BLUE, 5))
    for i, (a, b, c, f, col, n) in enumerate(T):
        y = 62 + i * 116; p.rect(704, y, 462, 96, f, col, 2, rx=12, step=n); p.icon("database", 750, y + 48, 58, step=n)
        p.text(796, y + 40, a, 17, INK, "bold", anchor="start", step=n); p.text(796, y + 64, b, 13.5, INK, anchor="start", step=n); p.text(1112, y + 56, c, 19, INK, "bold", anchor="end", step=n); p.badge(n, 1142, y + 22, step=n, color=col)
    p.arrow([(650, 270), (704, 112)], color=INK, step=3); p.arrow([(935, 158), (935, 178)], color=INK, step=4); p.arrow([(935, 274), (935, 294)], color=INK, step=5)
    p.zone(520, 424, 646, 202, "Rules turn events into alerts, and alerts need people", GREEN, "#f1f8f1", step=6); p.badge(6, 1142, 446, step=6, color=GREEN)
    p.icon("warning", 580, 520, 62, "180 alerts", "a day", step=6, label_size=14); p.icon("clock", 770, 520, 62, "36 hours", "12 minutes each", step=6, label_size=14); p.icon("group", 990, 516, 78, "6 analysts", "or fewer alerts", step=6, label_size=14)
    p.arrow([(618, 520), (732, 520)], color=INK, step=6); p.arrow([(808, 520), (944, 520)], color=INK, step=6); p.arrow([(585, 380), (585, 424)], color=INK, step=6)
    p.save(OUT + name)


def warehouse(name):
    alt = ("Five steps for one query. Step 1, the analyst signs in with multifactor authentication from an allowed network. Step 2, a "
           "grant allows four columns and refuses the card column. Step 3, a row policy returns only rows of the east region. Step 4, a "
           "mask hides part of the customer email. Step 5, the query log feeds a monitor, which flags an export of 2.1 million rows at "
           "2 a.m. A band shows three ways around the controls: a view that runs as its owner, an error message that reveals a hidden "
           "row, and a condition on a masked column.")
    p = Fig(1180, 640, LABELS[name], alt)
    p.icon("user-laptop", 84, 200, 84, "analyst, east", "SELECT ... FROM orders", step=1, label_size=14)
    G = ((226, BLUE, "#f4f7fc", "Sign-in", "key", "multifactor\nallowed network"), (418, PURPLE, "#f7f3fb", "Grants", "idcard", "4 columns: yes\ncard: denied"),
         (610, GREEN, "#f1f8f1", "Row policy", "shield", "region = east\n2 of 4 rows"), (802, ORANGE, "#fdf7ef", "Mask", "eye", "i***@example.com\nin fixed reports"))
    for i, (x, c, f, t, ic, s) in enumerate(G):
        p.zone(x, 84, 158, 226, t, c, f, step=i + 1); p.badge(i + 1, x + 136, 106, step=i + 1, color=c); p.icon(ic, x + 79, 182, 64, step=i + 1); p.text(x + 79, 252, s, 13.5, INK, step=i + 1)
        p.arrow([(x - 34 if i else 136, 200), (x, 200)], color=INK, step=i + 1)
    p.icon("database", 1086, 190, 92, "data warehouse", "sales, payroll, health", step=4, label_size=14); p.arrow([(960, 200), (1030, 200)], color=INK, step=4)
    p.zone(226, 338, 734, 116, "Query log and monitoring", RED, "#fdf3f2", step=5); p.badge(5, 938, 360, step=5, color=RED)
    p.icon("logbook", 276, 410, 54, step=5); p.text(318, 398, "usual: about 2,000 rows a day, office hours", 14, INK, anchor="start", step=5); p.text(318, 424, "02:00  the same account exports 2.1 million rows", 14, RED, "bold", anchor="start", step=5)
    p.icon("warning", 760, 408, 50, step=5); p.text(794, 413, "alert and hold", 14, INK, "bold", anchor="start", step=5)
    p.arrow([(593, 310), (593, 338)], color=INK, step=5)
    p.text(30, 494, "Ways around the controls, all explained in the text", 15.5, INK, "bold", anchor="start", step=5)
    for i, (a, b) in enumerate((("A view that runs as its owner", "returns all 4 rows, not 2"), ("An error about a duplicate key", "reveals that a hidden row exists"), ("A condition on a masked column", "finds the value without showing it"))):
        x = 14 + i * 388; p.box(x, 510, 376, 78, "", kind="danger", step=5); p.icon("devil", x + 34, 549, 40, step=5); p.text(x + 64, 544, a, 14.5, RED, "bold", anchor="start", step=5); p.text(x + 64, 566, b, 13.5, INK, anchor="start", step=5)
    p.text(590, 618, "A stolen password passes every check above, so watch what the account does.", 15, INK, "bold", step=5)
    p.save(OUT + name)


def juris(name):
    alt = ("A clinic in Lyon and a data center in Paris stand inside a zone for the European Union, and the American parent company and a "
           "United States court stand in a zone for the United States. Step 1, the clinic stores records in Paris. Step 2, a court order "
           "reaches the parent company, which controls the data center. Step 3, GDPR Article 48 limits what may be handed over. Step 4, "
           "an EU authority can send a production order with a deadline of 10 days, or 8 hours in an emergency. Step 5, with a key held "
           "only by the clinic, the provider can hand over only ciphertext.")
    p = Fig(1180, 620, LABELS[name], alt)
    p.zone(14, 48, 700, 430, "European Union: the law follows the data", BLUE, "#f4f7fc"); p.zone(746, 48, 420, 430, "United States: the law follows the provider", RED, "#fdf3f2")
    p.icon("group", 110, 170, 84, "clinic in Lyon", "owns the records", step=1); p.icon("rack", 560, 170, 96, "data center in Paris", "run by the provider", step=1)
    p.arrow([(162, 170), (504, 170)], "patient records, encrypted", BLUE, step=1); p.badge(1, 190, 142, step=1)
    p.icon("bank", 1050, 390, 80, "court order", "18 U.S.C. 2713", step=2); p.icon("cloud", 1050, 170, 92, "parent company", "controls the data center", step=2)
    p.arrow([(1050, 338), (1050, 254)], color=RED, step=2); p.arrow([(996, 170), (618, 170)], "produce the data", RED, step=2, label_at=0.3); p.badge(2, 1086, 300, step=2, color=RED)
    p.icon("shield", 724, 262, 66, step=3); p.text(766, 256, "GDPR Article 48:\nneeds an international\nagreement or another\nlawful ground", 13.5, INK, anchor="start", step=3); p.badge(3, 690, 240, step=3, color=GREEN)
    p.icon("bank", 330, 390, 76, "authority in another EU state", "10 days, or 8 hours in an emergency", step=4); p.arrow([(376, 372), (524, 254)], color=ORANGE, step=4); p.badge(4, 420, 300, step=4, color=ORANGE); p.text(494, 340, "production order", 13.5, ORANGE, "bold", anchor="start", step=4)
    p.icon("key", 110, 300, 58, "key held only here", step=5, label_size=14); p.badge(5, 160, 282, step=5, color=PURPLE)
    p.rect(14, 496, 1152, 108, "#f7f3fb", PURPLE, 2, rx=12, step=5); p.icon("lock", 62, 550, 56, step=5)
    p.text(108, 538, "With a key that the provider cannot use, every order to the provider yields ciphertext, and the question comes to the clinic.", 15, INK, "bold", anchor="start", step=5)
    p.text(108, 566, "Choosing a Paris region gives data residency. It does not decide which courts can ask.", 14, INK, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    converged("ch03_converged"); rmf("ch05_rmf_one_system"); siem("ch12_siem_sizing"); warehouse("ch17_warehouse_access"); juris("ch18_cloud_jurisdiction"); print("ok")
