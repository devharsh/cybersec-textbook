import os
"""US sector laws (GLBA Safeguards Rule, FCRA, HIPAA, FERPA, SOX, FCPA) and the FTC notification rule.
One figure for the textbook, one for the Bedrock book. Facts come from the cited rules and the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch18_us_sector_laws": "US sector laws by data type, and the GLBA Safeguards Rule's FTC notification duty",
          "bk_glba_safeguards": "A lender's Bedrock assistant under the GLBA Safeguards Rule: logs, keys, and the FTC notice"}
DESC = {
    "ch18_us_sector_laws": (
        "Six numbered cards. Step 1, one law per data type, as US federal privacy law is sectoral with GLBA, FCRA, HIPAA, "
        "and FERPA, while SOX and FCPA cover financial controls. Step 2, the GLBA Safeguards Rule in 16 CFR Part 314, "
        "requiring a Qualified Individual, a risk assessment, encryption, multi-factor authentication, and continuous "
        "monitoring or else annual penetration tests and vulnerability assessments every six months. Step 3, the notification event, an acquisition of "
        "unencrypted customer information without authorization, where encrypted data counts as unencrypted if the key "
        "was accessed, effective May 13, 2024. Step 4, 500 consumers and 30 days, as the FTC must be notified no later "
        "than 30 days after discovery, so in the demo 1,200 consumers discovered December 1 means a deadline of December "
        "31, and 300 consumers means no FTC notice. Step 5, FCRA, enacted in 1970, covering consumer reports, permissible "
        "purpose, accuracy, and adverse action notices. Step 6, SOX and FCPA, where SOX Section 404 requires an assessment "
        "of internal control over financial reporting and the FCPA of 1977 covers foreign bribery plus books, records, and "
        "internal accounting controls, so FCPA is not FCRA."),
    "bk_glba_safeguards": (
        "Six numbered cards. Step 1, customer information, as a lender's Bedrock assistant reads loan files that are "
        "nonpublic personal information under GLBA, so the Safeguards Rule applies. Step 2, required safeguards in 16 CFR "
        "314.4, including encryption, multi-factor authentication, access limits, monitoring, and oversight of service "
        "providers. Step 3, invocation logs hold the same data, as model invocation logging copies prompts and replies to "
        "Amazon S3 or CloudWatch Logs. Step 4, a notification event, when logs are acquired without authorization while "
        "unencrypted, or encrypted with the key also accessed; in the snippet two of three incidents qualify. Step 5, the "
        "FTC within 30 days, for 500 or more consumers, and state law otherwise. Step 6, keep the key separate, because a "
        "role that can read the bucket but cannot use the KMS key gets no plaintext."),
}
CARDS = {
    "ch18_us_sector_laws": [
        (BLUE, "document", "One law per data type", ["US federal privacy law is", "sectoral: GLBA, FCRA, HIPAA,",
         "FERPA; SOX and FCPA cover", "financial controls", "", "*No single federal law"]),
        (BLUE, "key", "GLBA Safeguards Rule", ["Qualified Individual, risk", "assessment, encryption, MFA;",
         "continuous monitoring, or", "yearly pen tests and scans", "every six months", "*16 CFR Part 314"]),
        (RED, "warning", "Notification event", ["Unencrypted customer info", "acquired without consent;",
         "encrypted data counts as", "unencrypted if the key", "was accessed", "*Effective May 13, 2024"]),
        (RED, "clock", "500 consumers, 30 days", ["Notify the FTC no later", "than 30 days after discovery",
         "Demo: 1,200 consumers found", "Dec 1 -> due Dec 31", "", "*300 consumers: no FTC notice"]),
        (BLUE, "user-laptop", "FCRA", ["Consumer reports: permissible", "purpose, accuracy, and",
         "adverse action notices when", "a report drives a denial", "", "*Enacted 1970"]),
        (GREEN, "checklist", "SOX and FCPA", ["SOX (2002) Section 404:", "assess internal control over",
         "financial reporting; FCPA", "(1977): bribery plus books,", "records, and controls", "*FCPA is not FCRA"]),
    ],
    "bk_glba_safeguards": [
        (BLUE, "document", "Customer information", ["A lender's Bedrock assistant", "reads loan files: nonpublic",
         "personal information under", "GLBA", "", "*Safeguards Rule applies"]),
        (BLUE, "key", "Required safeguards", ["Encryption, MFA, access", "limits, monitoring, and",
         "oversight of service", "providers", "", "*16 CFR 314.4"]),
        (BLUE, "server", "Logs hold it too", ["Model invocation logging", "copies prompts and replies",
         "to Amazon S3 or", "CloudWatch Logs", "", "*Same data, new place"]),
        (RED, "warning", "A notification event", ["Logs acquired without", "consent while unencrypted,",
         "or with the KMS key also", "accessed. Snippet: 2 of 3", "incidents qualify", "*Key access decides"]),
        (RED, "clock", "FTC within 30 days", ["500 or more consumers:", "notify the FTC no later",
         "than 30 days after", "discovery", "", "*Fewer: check state law"]),
        (GREEN, "shield", "Keep the key separate", ["A role that can read the", "bucket but cannot use the",
         "KMS key gets no plaintext", "", "", "*Grant kms:Decrypt narrowly"]),
    ],
}


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC[name])
    w, xs = 370, [18, 405, 792]
    pos = [(xs[0], 20), (xs[1], 20), (xs[2], 20), (xs[2], 300), (xs[1], 300), (xs[0], 300)]
    for k, ((x, y), (c, ic, title, lines)) in enumerate(zip(pos, CARDS[name]), start=1):
        card(p, x, y, w, 250, c, ic, title, lines, k)
    cs = [c[0] for c in CARDS[name]]
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=cs[1], step=2)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=cs[2], step=3)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=cs[3], step=4)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=cs[4], step=5)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=cs[5], step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")
