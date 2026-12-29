"""What would prove it (ch17_what_proves_it), memorized text (ch17_memorized_text), and evidence around a Bedrock application (bk_evidence)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
from fast_payments import bars
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"
LIGHTRED, LIGHTGREEN, MID = "#f0b7b7", "#bfe3c3", "#d6e6c0"

LABELS = {"ch17_what_proves_it": "What would prove it? Five claims, what looks like proof, and what is proof",
          "ch17_memorized_text": "Memorized text: what makes it worse, who answers for it, and what a filter catches",
          "bk_evidence": "Evidence around a Bedrock application: where each proof comes from"}


def proves(name):
    alt = ("Three numbered panels. Step 1, a table of five claims with what looks like proof and what is proof. Leavers lose access, looks like proof, a policy or today's user list, is proof, the list of leavers matched with the time of each removal. "
           "The assistant leaks data, looks like proof, a clever prompt or a statement of the model, is proof, the leaked output itself with a planted record. The customer approved the action of an agent, looks like proof, a typed name or a shared password, is proof, a token that names both, a fresh sign-in, and a log that shows tampering. "
           "The new model is as safe, looks like proof, the notes of the vendor, is proof, every earlier finding tested again. A sealed component is safe, looks like proof, a brochure, is proof, none that you can see, so limit what it can reach. "
           "Step 2, eight leavers in the demo. Today's user list shows no problem. Matching shows five on time, two late, and one without a record. "
           "Step 3, a leaked record goes three ways, the original under seal with a hash, a copy with the data blacked out into the report, and the test stops.")
    p = Fig(1180, 880, LABELS[name], alt)
    panel(p, 14, 48, 1152, 452, "Five claims", BLUE, "#f4f7fc", 1)
    for x, t, c in ((40, "The claim", INK), (396, "Looks like proof", RED), (760, "Is proof", GREEN)):
        p.text(x, 104, t, 15, c, "bold", anchor="start", step=1)
    rows = (("user", "Leavers lose access", "in the whole year", "a policy, a signed statement,", "today's user list", "each leaver matched with the time", "of the removal"),
            ("robot", "The assistant leaks data", "", "a clever prompt, a theory,", "a statement of the model", "the leaked output itself, with a", "planted record"),
            ("money", "The customer approved", "what the agent did", "a typed name, a shared password,", "a line in a spreadsheet", "a token that names both, a fresh", "sign-in, a log that shows tampering"),
            ("gear", "The new model is as safe", "as the old one", "the notes of the vendor, a test of", "the critical findings only", "every earlier finding, open or", "closed, tested again"),
            ("lock", "A sealed component is safe", "", "a brochure, a certificate for", "something else", "none that you can see: so limit what", "it can reach, and watch it"))
    for k, (ic, a, a2, b, b2, c, c2) in enumerate(rows):
        y = 118 + k * 75
        p.rect(28, y, 1124, 68, "#ffffff", BLUE, 1.2, rx=8, step=1)
        p.icon(ic, 62, y + 34, 42, step=1)
        for x, t1, t2, w in ((96, a, a2, "bold"), (396, b, b2, "normal"), (760, c, c2, "normal")):
            if t2:
                p.text(x, y + 29, t1, 14, INK, w, anchor="start", step=1)
                p.text(x, y + 50, t2, 14, INK, w, anchor="start", step=1)
            else:
                p.text(x, y + 40, t1, 14, INK, w, anchor="start", step=1)
    panel(p, 14, 516, 540, 350, "Eight leavers in the demo", ORANGE, "#fdf7ef", 2)
    p.text(34, 576, "Today's user list", 14.5, INK, "bold", anchor="start", step=2)
    bars(p, 34, 590, (("problems found", 0, "0", LIGHTGREEN),), 2, 36, 40, 180)
    p.text(34, 662, "Each leaver matched with the log", 14.5, INK, "bold", anchor="start", step=2)
    bars(p, 34, 676, (("removed on time", 5, "5", LIGHTGREEN), ("removed late", 2, "2, by 9 and 41 days", LIGHTRED), ("no record at all", 1, "1", LIGHTRED)), 2, 36, 42, 180)
    p.text(284, 842, "The list of today cannot show what happened in May.", 14, INK, "bold", step=2)
    panel(p, 570, 516, 596, 350, "What to do with a leaked record", GREEN, "#f1f8f1", 3)
    for k, (ic, a, b) in enumerate((("lock", "Seal the original", "store it apart, with a hash and few readers"), ("document", "Black out the copy for the report", "keep the time, the request, and the version"), ("cross", "Stop", "one record proves it, a hundred do more harm"))):
        y = 566 + k * 96
        p.rect(586, y, 564, 84, "#ffffff", GREEN, 1.4, rx=8, step=3)
        p.icon(ic, 628, y + 42, 50, step=3)
        p.text(674, y + 36, a, 15.5, INK, "bold", anchor="start", step=3)
        p.text(674, y + 60, b, 14, INK, anchor="start", step=3)
    p.save(OUT + name)


def memo(name):
    alt = ("Three numbered panels. Step 1, bars of how many of the 28 remaining words a tiny model repeats in order in the demo. When the work appears once in the training data, 0 for the small model, 5 for the larger, and 10 for the largest. When it appears four times, 18, 28, and 28. "
           "Step 2, who answers for the output. A Munich court held in November 2025 for OpenAI and in July 2026 for Suno that the operator answers for works that come out after simple prompts; both cases are on appeal. Left open is whether users are liable, and what holds for prompts that force a text out. "
           "Step 3, what an output filter catches at a limit of eight equal words in a row. Word for word is blocked. Every sixth word changed passes, retold in other words passes, and a short quotation passes.")
    p = Fig(1180, 620, LABELS[name], alt)
    panel(p, 14, 48, 660, 330, "Words repeated in order, of 28, in the demo", BLUE, "#f4f7fc", 1)
    p.text(34, 106, "The work appears once in the training data", 14, INK, "bold", anchor="start", step=1)
    bars(p, 34, 116, (("small model", 0, "0", MID), ("larger model", 5, "5", MID), ("largest model", 10, "10", MID)), 1, 14, 36, 150)
    p.text(34, 250, "It appears four times", 14, INK, "bold", anchor="start", step=1)
    bars(p, 34, 260, (("small model", 18, "18", LIGHTRED), ("larger model", 28, "28, all of it", LIGHTRED), ("largest model", 28, "28, all of it", LIGHTRED)), 1, 14, 36, 150)
    panel(p, 690, 48, 476, 330, "Who answers for the output?", PURPLE, "#f7f4fb", 2)
    for k, (ic, a, b) in enumerate((("bank", "Munich, OpenAI, November 2025", "the operator, for simple prompts; on appeal"), ("bank", "Munich, Suno, July 2026", "the operator, for simple prompts; on appeal"), ("document", "Left open", "whether users are liable, and forced prompts"))):
        y = 96 + k * 92
        p.rect(706, y, 444, 80, "#ffffff", PURPLE, 1.4, rx=8, step=2)
        p.icon(ic, 746, y + 40, 48, step=2)
        p.text(788, y + 35, a, 15, INK, "bold", anchor="start", step=2)
        p.text(788, y + 58, b, 13.5, INK, anchor="start", step=2)
    panel(p, 14, 394, 1152, 212, "A filter that blocks eight equal words in a row", GREEN, "#f1f8f1", 3)
    for k, (a, b, c, col) in enumerate((("Word for word", "20 equal words", "blocked", GREEN), ("Every sixth word changed", "5 equal words", "passes", RED), ("Retold in other words", "1 equal word", "passes", RED), ("A short quotation", "6 equal words", "passes, as it should", GREEN))):
        x = 28 + k * 283
        p.rect(x, 440, 271, 118, "#ffffff", col, 1.6, rx=10, step=3)
        p.text(x + 135, 472, a, 15, INK, "bold", step=3)
        p.text(x + 135, 500, b, 14, INK, step=3)
        p.text(x + 135, 534, c, 15, col, "bold", step=3)
    p.text(590, 588, "A filter lowers the risk. It does not replace a license or a clean training set.", 14, INK, "bold", step=3)
    p.save(OUT + name)


def bk(name):
    alt = ("Two numbered panels. Step 1, four claims about a Bedrock application and the record that proves each one. Leavers lost access, the list from human resources matched with the CloudTrail records of IAM Identity Center. "
           "A record leaked, the model invocation log with its request ID and a planted record in the output. The customer approved, a token that names customer and agent, a fresh sign-in, and a log that shows tampering. A Marketplace model is safe, no view inside, so it runs without network access, and you watch what goes in and out. "
           "Step 2, three traps. A failed call to delete a user looks like a removal if you ignore the error code. Names are hidden in these records, so match by user ID, with a list that was saved before the user was deleted. An audit report of AWS does not cover the model of a Marketplace seller.")
    p = Fig(1180, 640, LABELS[name], alt)
    panel(p, 14, 48, 1152, 372, "Which record proves the claim?", BLUE, "#f4f7fc", 1)
    for k, (ic, a, b, b2) in enumerate((("user", "Leavers lost access", "the list from human resources, matched with", "the CloudTrail records of IAM Identity Center"), ("robot", "A record leaked", "the model invocation log with its request ID,", "and a planted record in the output"),
                                        ("money", "The customer approved", "a token that names customer and agent, a fresh", "sign-in, and a log that shows tampering"), ("lock", "A Marketplace model is safe", "no view inside: it runs without network access,", "and you watch what goes in and what comes out"))):
        y = 92 + k * 80
        p.rect(28, y, 370, 72, "#ffffff", BLUE, 1.4, rx=8, step=1)
        p.icon(ic, 68, y + 36, 46, step=1)
        p.text(106, y + 42, a, 15.5, BLUE, "bold", anchor="start", step=1)
        p.arrow([(398, y + 36), (456, y + 36)], color=BLUE, step=1)
        p.rect(456, y, 696, 72, "#ffffff", BLUE, 1.4, rx=8, step=1)
        p.text(476, y + 31, b, 14.5, INK, anchor="start", step=1)
        p.text(476, y + 54, b2, 14.5, INK, anchor="start", step=1)
    panel(p, 14, 436, 1152, 190, "Three traps", RED, "#fdf3f3", 2)
    for k, (ic, a, b, c) in enumerate((("cross", "A failed call", "looks like a removal", "if you skip the error code"), ("idcard", "Hidden names", "in these records, so match by", "user ID, from a saved list"), ("certificate", "The wrong report", "a report on AWS does not", "cover a seller's model"))):
        x = 28 + k * 378
        p.rect(x, 482, 366, 128, "#ffffff", RED, 1.4, rx=10, step=2)
        p.icon(ic, x + 48, 546, 58, step=2)
        p.text(x + 94, 526, a, 15.5, RED, "bold", anchor="start", step=2)
        p.text(x + 94, 552, b, 14, INK, anchor="start", step=2)
        p.text(x + 94, 575, c, 14, INK, anchor="start", step=2)
    p.save(OUT + name)


if __name__ == "__main__":
    proves("ch17_what_proves_it")
    memo("ch17_memorized_text")
    bk("bk_evidence")
