import os
"""Five tools around one organization's cloud: a CASB in the user's path, SSPM on the SaaS admin side, DSPM on the data,
CSPM on the infrastructure, and DLP rules that several of them enforce. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_data_saas_tools": "Five tools, five views: CASB, SSPM, DSPM, CSPM, and DLP around the same data",
    "bk_data_saas_tools": "Which tool sees what around a Bedrock application",
}


def lines(p, x, y, rows, n, size=13, gap=19):
    for i, r in enumerate(rows):
        bold = r.startswith("*")
        p.text(x, y + i * gap, r.lstrip("*"), size, INK, "bold" if bold else "normal", anchor="start", step=n)


def panel(p, x, y, w, h, title, color, fill, n):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=n)
    p.text(x + 16, y + 27, title, 15, color, "bold", anchor="start", step=n)
    p.badge(n, x + w - 22, y + 22, step=n, color=color)


def ch17(name):
    alt = ("A network diagram with five numbered tools. Step 1, a CASB sits between users and cloud apps: a laptop's "
           "traffic passes through it on the way to approved SaaS apps and to an unapproved AI app; its proxy modes act "
           "in real time and its API mode acts after the event. Step 2, SSPM connects to the admin side of the approved "
           "SaaS apps and checks settings and third-party OAuth grants; a vendor app reaches the SaaS app with its own "
           "token and never crosses the proxy. Step 3, DSPM looks inside the data stores, a database, a storage bucket, "
           "and a forgotten copy, to find what is sensitive and who can reach it; in the demo the forgotten copy with "
           "42 grants and 3 in use ranks first. Step 4, CSPM checks the configuration of the cloud accounts that hold "
           "those stores; in the demo it ranks a public bucket of web images first. Step 5, DLP rules use the labels "
           "to warn or block when sensitive data is at rest, in use, or in motion.")
    p = Fig(1180, 640, LABELS[name], alt)
    # left: users
    p.icon("user-laptop", 90, 140, 80, "employee", "browser, managed laptop", label_size=14)
    p.icon("robot", 90, 278, 60, "vendor app", "holds an OAuth token", label_size=14)
    # 1 CASB
    panel(p, 220, 66, 268, 172, "CASB: in the user's path", BLUE, "#f4f7fc", 1)
    p.icon("firewall", 266, 154, 52, step=1)
    lines(p, 306, 120, ["Forward or reverse proxy:", "acts in real time", "API mode: acts after", "the event",
                        "*Who uses which app?"], 1)
    # SaaS side
    p.icon("cross", 625, 100, 40, "unapproved AI app", label_size=13)
    p.icon("cloud", 625, 254, 134, "approved SaaS apps", "files, CRM, mail", label_size=14)
    p.arrow([(134, 140), (220, 140)], color=BLUE, step=1)
    p.arrow([(488, 100), (597, 100)], color=RED, step=1, dash=True, label="blocked")
    p.arrow([(488, 226), (588, 226)], color=BLUE, step=1)
    # vendor straight line below the CASB
    p.arrow([(134, 278), (558, 278)], color=ORANGE, step=2, label="server to server: never crosses the proxy")
    # 2 SSPM
    panel(p, 772, 66, 390, 232, "SSPM: the SaaS admin side", PURPLE, "#f6f2fb", 2)
    p.icon("gear", 822, 160, 54, step=2)
    lines(p, 866, 130, ["MFA, default share links, app consent", "Third-party OAuth grants and scopes",
                        "Demo: 3 settings drifted; one app", "with full access and no owner", "*Is each app set up safely?"], 2)
    p.arrow([(772, 260), (694, 260)], color=PURPLE, step=2)
    # 4 CSPM zone holding stores
    p.zone(18, 392, 560, 230, "Cloud accounts", color="#5b9bd5", fill="#f3f8fd")
    for x, ic, lab, sub in [(96, "database", "crm-prod", "14 granted, 11 used"),
                            (240, "server", "crm-copy-2024", "42 granted, 3 used"),
                            (380, "folder" if False else "rack", "web-images", "public, not sensitive")]:
        p.icon(ic, x, 470, 58, lab, sub, label_size=13)
    p.icon("search", 510, 470, 50, "scan", "content, access", step=3, label_size=13)
    p.arrow([(482, 470), (412, 470)], color=GREEN, step=3)
    p.text(298, 575, "By configuration, web-images ranks first.", 13, INK, "normal", step=4)
    p.text(298, 596, "By data and reach, crm-copy-2024 ranks first.", 13, INK, "bold", step=3)
    # 3, 4, 5 panels at right bottom
    panel(p, 596, 372, 278, 122, "DSPM: the data itself", GREEN, "#f1f8f1", 3)
    lines(p, 612, 424, ["Find, classify, map access,", "rank, fix, scan again", "*What is it, who can reach it?"], 3)
    panel(p, 884, 372, 278, 122, "CSPM: the infrastructure", ORANGE, "#fbf6ef", 4)
    lines(p, 900, 424, ["Public storage, open networks,", "missing encryption or logging", "*Is the cloud set up safely?"], 4)
    panel(p, 596, 506, 566, 116, "DLP: rules that act on what the others find", RED, "#fdf3f2", 5)
    lines(p, 612, 556, ["Warn, block, or encrypt at rest, in use, and in motion. A CASB enforces",
                        "DLP rules in its path; endpoints and mail systems enforce them elsewhere.",
                        "*Should this action be allowed on this data?"], 5)
    p.save(OUT + name)


def bk(name):
    alt = ("A network diagram of a Bedrock application with five numbered tools. An employee's browser and a Lambda "
           "function are two separate paths. Step 1, a CASB sits in the browser path and can block an unapproved AI "
           "site, but it never sees the Lambda function's calls to Bedrock. Step 2, a guardrail filter, IAM, and an "
           "endpoint policy sit in the Lambda path to Bedrock. Step 3, a knowledge base connector reads SharePoint or "
           "Confluence with its own credential, a third-party grant that belongs in an SSPM inventory. Step 4, Amazon "
           "Macie and IAM Access Analyzer give a DSPM view of S3; in the demo a forgotten source copy with 31 unused "
           "grants ranks first although it passes every posture check, and the vector index needs its own check. Step "
           "5, Security Hub CSPM checks configuration; its AI Security Best Practices standard has 31 controls, one "
           "for Bedrock, seven for AgentCore, and 23 for SageMaker.")
    p = Fig(1180, 610, LABELS[name], alt)
    # path A
    p.icon("user-laptop", 90, 118, 78, "employee", "browser", label_size=14)
    panel(p, 220, 62, 340, 128, "CASB: the browser path", BLUE, "#f4f7fc", 1)
    lines(p, 236, 116, ["Sees people using AI sites and SaaS", "Blocks or warns in real time",
                        "*Never sees a Lambda function"], 1)
    p.icon("cross", 700, 112, 44, "unapproved AI site", label_size=13)
    p.arrow([(132, 118), (220, 118)], color=BLUE, step=1)
    p.arrow([(560, 112), (672, 112)], color=RED, step=1, dash=True, label="blocked")
    # path B
    p.icon("code", 90, 268, 64, "Lambda function", "its own IAM role", label_size=14)
    panel(p, 220, 206, 340, 128, "In the model's path", PURPLE, "#f6f2fb", 2)
    lines(p, 236, 260, ["Guardrail sensitive data filter (DLP)", "IAM and VPC endpoint policy",
                        "*Works where no browser is involved"], 2)
    p.icon("chip", 700, 262, 68, "Amazon Bedrock", "model, knowledge base", label_size=14)
    p.arrow([(126, 268), (220, 268)], color=PURPLE, step=2)
    p.arrow([(560, 262), (662, 262)], color=PURPLE, step=2)
    # connector
    panel(p, 832, 62, 330, 272, "SSPM view: the connector", ORANGE, "#fbf6ef", 3)
    p.icon("cloud", 1096, 262, 70, "SharePoint", "Confluence", step=3, label_size=13)
    lines(p, 848, 116, ["A connector is a third-party grant", "in your SaaS tenant", "SharePoint OAuth 2.0: grant covers",
                        "every site, no document filtering", "*List it: scope, owner, secret"], 3)
    p.arrow([(740, 262), (1056, 262)], color=ORANGE, step=3, label="own credential", label_at=0.62)
    # stores
    p.zone(18, 356, 560, 238, "Data stores", color="#5b9bd5", fill="#f3f8fd")
    for x, ic, lab, sub in [(90, "server", "kb-source", "nothing sensitive"),
                            (226, "server", "old copy", "31 granted, 0 used"),
                            (362, "logbook", "prompt-logs", "fails posture"),
                            (500, "database", "vector index", "own check")]:
        p.icon(ic, x, 436, 58, lab, sub, label_size=13)
    p.text(298, 546, "Posture checks flag only prompt-logs.", 13, INK, "normal", step=5)
    p.text(298, 568, "By data and access, the old copy ranks first.", 13, INK, "bold", step=4)
    panel(p, 596, 356, 566, 114, "DSPM view: what is in the data, and who can reach it", GREEN, "#f1f8f1", 4)
    lines(p, 612, 408, ["Amazon Macie: sensitive data in S3 only", "IAM Access Analyzer: public, cross-account, and unused access",
                        "*The vector index needs its own check"], 4)
    panel(p, 596, 482, 566, 112, "CSPM: Security Hub CSPM", RED, "#fdf3f2", 5)
    lines(p, 612, 534, ["AI Security Best Practices standard: 31 controls, with 1 for Bedrock,",
                        "7 for AgentCore, and 23 for SageMaker",
                        "*A pass says nothing about what the data holds"], 5)
    p.save(OUT + name)


if __name__ == "__main__":
    ch17("ch17_data_saas_tools"); bk("bk_data_saas_tools"); print("ok")
