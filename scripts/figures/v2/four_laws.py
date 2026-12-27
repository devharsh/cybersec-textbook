"""CCPA, COPPA, BIPA, and GLBA: the question that starts each law, its first duty, who can act, and how GLBA changes the
others (ch18); a gate in front of a Bedrock application that applies the four laws (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch18_four_laws": "One face scan, four privacy laws: ask who, where, and by whom",
          "bk_privacy_gate": "Four privacy laws become one gate in front of the model"}


def ch18(name):
    alt = ("Three numbered panels. Step 1, a table with one question for each law. Is the person under 13, then COPPA applies, a parent must consent before "
           "collection, and the FTC and the states can act. Is the holder a financial institution, then GLBA applies, a security program must exist, and "
           "regulators can act. Is the person scanned by a private company in Illinois, then BIPA applies, the person must sign a written release before the scan, and every "
           "person can sue. Is the person in California and the company over a size line, then CCPA applies, notice, deletion, and opt-out are owed, and the state can act while "
           "people can sue only after a breach. Step 2, how GLBA changes the others. BIPA steps back for the whole institution, and CCPA steps back for the financial data but "
           "leaves the breach suit. Step 3, dates, with April 1, 2026 for one BIPA recovery for each person, April 22, 2026 for the amended COPPA rule, and January 1, 2027 for "
           "new CCPA amounts and rules on automated decisions.")
    p = Fig(1180, 690, LABELS[name], alt)
    panel(p, 14, 48, 1152, 336, "Four questions about the same face scan", BLUE, "#f4f7fc", 1)
    for x, t in ((96, "Ask"), (476, "Law"), (572, "First duty"), (888, "Who can act")):
        p.text(x, 100, t, 14, INK, "bold", anchor="start", step=1)
    rows = (("group", "Is the person under 13?", "", "COPPA", "A parent consents", "before any collection", "FTC and state", "attorneys general", PURPLE),
            ("bank", "Is the holder a financial institution?", "", "GLBA", "A security program and", "a privacy notice exist", "Regulators,", "not the customer", GREEN),
            ("fingerprint", "Did a private company measure", "a body in Illinois?", "BIPA", "The person signs a release", "before the first scan", "Every person", "can sue", RED),
            ("user", "Is the person in California, and is", "the company over a size line?", "CCPA", "Notice, then access, deletion,", "and opt-out on request", "The state; people only", "after a data breach", ORANGE))
    for k, (ic, a, a2, law, d, d2, w, w2, c) in enumerate(rows):
        y = 112 + k * 66
        p.rect(28, y, 1124, 58, "#ffffff", c, 1.5, rx=8, step=1)
        p.icon(ic, 62, y + 29, 40, step=1)
        for x, s1, s2 in ((96, a, a2), (572, d, d2), (888, w, w2)):
            if s2:
                p.text(x, y + 25, s1, 13.5, INK, anchor="start", step=1)
                p.text(x, y + 44, s2, 13.5, INK, anchor="start", step=1)
            else:
                p.text(x, y + 35, s1, 13.5, INK, anchor="start", step=1)
        p.text(476, y + 36, law, 16, c, "bold", anchor="start", step=1)

    panel(p, 14, 398, 640, 276, "What GLBA does to the other two", GREEN, "#f1f8f1", 2)
    p.icon("bank", 334, 478, 70, "GLBA institution", step=2, label_size=14)
    p.icon("fingerprint", 112, 478, 62, "BIPA", step=2, label_size=14)
    p.icon("user", 556, 478, 62, "CCPA", step=2, label_size=14)
    p.arrow([(284, 478), (158, 478)], step=2)
    p.arrow([(384, 478), (510, 478)], step=2)
    p.text(168, 584, "Does not apply", 14, INK, "bold", step=2)
    p.text(168, 606, "to the whole institution", 13.5, INK, step=2)
    p.text(500, 584, "Does not apply to the financial data,", 14, INK, "bold", step=2)
    p.text(500, 606, "but the suit after a breach remains", 13.5, INK, step=2)
    p.text(334, 648, "COPPA has no such exception for a bank with an app for children", 13.5, INK, step=2)

    panel(p, 668, 398, 498, 276, "Dates that changed the rules", PURPLE, "#f7f4fb", 3)
    for k, (d, law, t, t2) in enumerate((("Apr 1, 2026", "BIPA", "one recovery for each person,", "also in cases already pending"),
                                         ("Apr 22, 2026", "COPPA", "face and voice templates count,", "and a retention limit applies"),
                                         ("Jan 1, 2027", "CCPA", "higher amounts, and rules for", "automated decisions begin"))):
        y = 452 + k * 72
        p.circle(700, y + 14, 7, PURPLE, "#ffffff", 1.4, step=3)
        if k < 2:
            p.line(700, y + 24, 700, y + 76, PURPLE, 2, step=3) if hasattr(p, "line") else None
        p.text(722, y + 10, d, 14, INK, "bold", anchor="start", step=3)
        p.text(722, y + 30, law, 14, PURPLE, "bold", anchor="start", step=3)
        p.text(850, y + 10, t, 13.5, INK, anchor="start", step=3)
        p.text(850, y + 30, t2, 13.5, INK, anchor="start", step=3)
    p.save(OUT + name)


def bk(name):
    alt = ("Six numbered parts. Step 1, a request arrives from a user. Step 2, a gate in code asks for age, state, purpose, and whether the data belongs to a financial "
           "institution. Step 3, a consent record holds the parent's consent, the signed release, or the opt-out. Step 4, only then the Bedrock model is called. Step 5, the logs, embeddings, and "
           "backups carry a deletion date. Step 6, a table gives the control for each law. COPPA, the model stays off for a child until a parent has consented. BIPA, no face or voice template is made "
           "without a signed release, and it is deleted within three years of the last contact at the latest. CCPA, a notice before an automated decision and a way to opt out, from January 1, 2027. GLBA, encryption, "
           "multi-factor access, and notice to the FTC within 30 days.")
    p = Fig(1180, 600, LABELS[name], alt)
    steps = (("user", "Request", "from a user", BLUE), ("firewall", "Gate in code", "age, state, purpose", ORANGE),
             ("logbook", "Consent record", "or opt-out", PURPLE), ("robot", "Bedrock model", "called only now", GREEN),
             ("database", "Logs and vectors", "with a deletion date", RED))
    for k, (ic, a, b, c) in enumerate(steps):
        x = 14 + k * 234
        panel(p, x, 48, 216, 200, "", c, "#ffffff", k + 1)
        p.icon(ic, x + 108, 130, 74, a, b, step=k + 1, label_size=15)
        if k:
            p.arrow([(x - 17, 130), (x - 1, 130)], step=k + 1)
    panel(p, 14, 264, 1152, 322, "The control that each law asks of the application", BLUE, "#f4f7fc", 6)
    for k, (ic, law, a, b, c) in enumerate((
            ("group", "COPPA", "The model stays off for a child until a parent has consented",
             "A chatbot that is on by default is the case behind the record settlement of December 2026", PURPLE),
            ("fingerprint", "BIPA", "No face or voice template without a signed release",
             "Delete it when the purpose ends, and no later than three years after the last contact", RED),
            ("user", "CCPA", "A notice before an automated decision, and a way to opt out",
             "For decisions on lending, housing, education, jobs, and health care, from January 1, 2027", ORANGE),
            ("bank", "GLBA", "Encryption, multi-factor access, and a tested security program",
             "Notice to the FTC within 30 days when unencrypted data of 500 or more people is taken", GREEN))):
        y = 306 + k * 68
        p.rect(28, y, 1124, 60, "#ffffff", c, 1.5, rx=8, step=6)
        p.icon(ic, 62, y + 30, 40, step=6)
        p.text(100, y + 36, law, 16, c, "bold", anchor="start", step=6)
        p.text(200, y + 26, a, 14, INK, "bold", anchor="start", step=6)
        p.text(200, y + 46, b, 13.5, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    ch18("ch18_four_laws")
    bk("bk_privacy_gate")
