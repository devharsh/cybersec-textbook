"""A fraud total (ch14_fraud_total, bk_fraud_answer), embedding requests (ch17_embed_watch, bk_embed_logs), three lines for AI (ch17_ai_lines, bk_ai_lines)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
from fast_payments import bars
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"
LIGHTRED, LIGHTGREEN, LIGHTGRAY, LIGHTBLUE = "#f0b7b7", "#bfe3c3", "#d9dde3", "#bcd4ef"

LABELS = {"ch14_fraud_total": "Payment frauds in India: one table, four questions",
          "bk_fraud_answer": "A percentage in an answer: what the code adds before it goes out",
          "ch17_embed_watch": "Unusual embedding requests: who sends them, and what the log can show",
          "bk_embed_logs": "Which log shows an embedding call on Amazon Bedrock?",
          "ch17_ai_lines": "The three lines for an AI system: who builds, who challenges, who checks",
          "bk_ai_lines": "Three lines around a Bedrock application, written as permissions"}
RATE = [1.40, 1.21, .94, 1.21, 1.29, 1.11, 1.60, 1.66, 1.50, 1.46, 1.39, 1.30,
        1.34, 1.37, .97, 1.41, 1.37, 1.50, 1.42, 1.52, 1.47, 1.75]


def row(p, x, y, w, h, icon, a, b, color, n, size=14.5, isz=42):
    p.rect(x, y, w, h, "#ffffff", color, 1.4, rx=8, step=n)
    p.icon(icon, x + 34, y + h / 2, isz, step=n)
    p.text(x + 68, y + h / 2 - 5, a, size, INK, "bold", anchor="start", step=n)
    p.text(x + 68, y + h / 2 + 17, b, 13.5, GRAY, anchor="start", step=n)


def fraud(name):
    alt = ("Four numbered panels. Step 1, what went up from January to November 2026 against the same months of 2025. Money in frauds rose 28.0 percent, the number of frauds rose 40.5 percent, and the money per fraud fell 8.9 percent. "
           "Step 2, the same growth against all payments, January to October. Money in frauds rose 23.2 percent and money in all payments 16.4 percent, so fraud per rupee paid rose 5.9 percent, and frauds per payment rose 14.9 percent. "
           "Step 3, bars of the rupees in frauds for every 100,000 rupees paid, for each month from January 2025 to October 2026. Most months lie between 0.9 and 1.7, October 2026 has 1.75, and a line marks June 2024 at 2.06. "
           "Step 4, what the table counts. It has frauds reported by banks and issuers, provisional and domestic. It leaves out attempts, and it does not show causes or money that was recovered.")
    p = Fig(1180, 700, LABELS[name], alt)
    panel(p, 14, 48, 568, 250, "What went up? January to November", RED, "#fdf3f3", 1)
    bars(p, 34, 108, (("Money in frauds", 28.0, "+28.0 %", LIGHTRED), ("Number of frauds", 40.5, "+40.5 %", LIGHTRED), ("Money per fraud", 8.9, "8.9 % lower", LIGHTGREEN)), 1, 6.0, 48, 170)
    p.text(298, 278, "More frauds, each a little smaller.", 14.5, INK, "bold", step=1)
    panel(p, 598, 48, 568, 250, "Against all payments, January to October", BLUE, "#f4f7fc", 2)
    bars(p, 618, 90, (("Money in frauds", 23.2, "+23.2 %", LIGHTRED), ("Money in all payments", 16.4, "+16.4 %", LIGHTBLUE), ("Fraud per rupee paid", 5.9, "+5.9 %", LIGHTRED), ("Frauds per payment", 14.9, "+14.9 %", LIGHTRED)), 2, 10.0, 42, 180)
    p.text(882, 278, "Most of the extra money comes from more payments.", 14.5, INK, "bold", step=2)
    panel(p, 14, 314, 740, 372, "Rupees in frauds for every 100,000 rupees paid", PURPLE, "#f7f4fb", 3)
    x0, y0, sc = 66, 632, 112
    for v in (0.5, 1.0, 1.5, 2.0):
        p.rect(x0, y0 - v * sc, 672, 0.8, "#c9ced6", "#c9ced6", 0, rx=0, step=3)
        p.text(x0 - 8, y0 - v * sc + 5, f"{v:.1f}", 13, GRAY, anchor="end", step=3)
    for k, v in enumerate(RATE):
        c = LIGHTRED if k == 21 else (LIGHTBLUE if k < 12 else "#8fb6e0")
        p.rect(x0 + 6 + k * 30.2, y0 - v * sc, 23, v * sc, c, INK, 0.8, rx=2, step=3)
    p.rect(x0, y0 - 2.06 * sc, 672, 2, RED, RED, 0, rx=0, step=3)
    p.text(x0 + 6, y0 - 2.06 * sc - 9, "June 2024: 2.06", 14, RED, "bold", anchor="start", step=3)
    p.text(x0 + 6 + 21 * 30.2 + 11, y0 - 1.75 * sc - 8, "1.75", 13.5, INK, "bold", step=3)
    p.text(x0 + 184, y0 + 24, "January to December 2025", 14, INK, step=3)
    p.text(x0 + 518, y0 + 24, "January to October 2026", 14, INK, step=3)
    panel(p, 770, 314, 396, 372, "What does the table count?", GREEN, "#f1f8f1", 4)
    for k, (ic, a, b) in enumerate((("bank", "Reported frauds", "by banks and issuers, domestic"), ("hourglass", "Provisional values", "later tables may change them"), ("cross", "No attempts", "only frauds that succeeded"), ("search", "No causes", "and no money that came back"))):
        row(p, 786, 358 + k * 80, 364, 70, ic, a, b, GREEN, 4)
    p.save(OUT + name)


def embed(name):
    alt = ("Three numbered panels. Step 1, the path of a question. A caller sends a text, the embedding service turns it into a vector, a search compares the vector with the index, and documents come back for the model. A nightly index job uses the same embedding service for documents, without a search. "
           "Step 2, one week in the demo with limits of 86 calls and 9.5 percent of the documents. An employee makes 59 calls and sees 6.3 percent, no alarm. The index job makes 12,000 calls, a false alarm on volume. A bulk harvester makes 1,500 calls and sees 91.2 percent, alarms on volume and coverage. A slow harvester makes 55 calls and sees 21.2 percent, an alarm on coverage only. Somebody who collects text and vector pairs makes 4,000 calls without a search. A prober asks 50 nearly equal questions, an alarm on repeats. Ten accounts with 36 calls each see 7.3 percent each and 66.5 percent together, and no rule finds them. "
           "Step 3, three things the log cannot show. Model weights are not in it, slow answers have more causes than the embedding call, and a log entry says nothing about encryption.")
    p = Fig(1180, 836, LABELS[name], alt)
    panel(p, 14, 48, 1152, 254, "The path of a question, and of a nightly job", BLUE, "#f4f7fc", 1)
    nodes = ((100, "user-laptop", "Caller", "sends a text"), (370, "gear", "Embedding service", "text in, vector out"), (640, "database", "Search", "compares vectors"), (900, "document", "Documents", "the closest five"), (1100, "robot", "Model", "writes the answer"))
    for x, ic, a, b in nodes:
        p.icon(ic, x, 118, 62, step=1)
        p.text(x, 168, a, 15, INK, "bold", step=1)
        p.text(x, 189, b, 13.5, GRAY, step=1)
    for (x1, *_), (x2, *_) in zip(nodes, nodes[1:]):
        p.arrow([(x1 + 46, 118), (x2 - 46, 118)], color=BLUE, step=1)
    p.icon("clock", 370, 264, 46, step=1)
    p.text(338, 258, "Nightly index job", 14.5, INK, "bold", anchor="end", step=1)
    p.text(338, 279, "sends documents, no search", 13.5, GRAY, anchor="end", step=1)
    p.arrow([(370, 238), (370, 197)], color=GRAY, step=1)
    p.text(560, 246, "Log each embedding call: who, when, how many tokens.", 14, INK, anchor="start", step=1)
    p.text(560, 270, "Log each search: who, which filter, which documents.", 14, INK, anchor="start", step=1)
    panel(p, 14, 318, 780, 504, "One week in the demo", RED, "#fdf3f3", 2)
    for x, t, an in ((76, "Caller", "start"), (396, "Calls", "end"), (516, "Seen", "end"), (546, "Alarm", "start")):
        p.text(x, 372, t, 14.5, RED, "bold", anchor=an, step=2)
    rows = (("user", "Employee, the highest of 60", "59", "6.3 %", "none", GREEN), ("clock", "Nightly index job", "12,000", "0 %", "volume, a false alarm", ORANGE),
            ("attacker", "Bulk harvester", "1,500", "91.2 %", "volume and coverage", RED), ("hourglass", "Slow harvester", "55", "21.2 %", "coverage only", RED),
            ("code", "Collects text and vector pairs", "4,000", "0 %", "calls without a search", RED), ("search", "Probes for one document", "50", "0.8 %", "repeated questions", RED),
            ("group", "Ten accounts, each", "36", "7.3 %", "none, 66.5 % together", ORANGE))
    for k, (ic, a, b, c, d, col) in enumerate(rows):
        y = 386 + k * 60
        p.rect(28, y, 752, 52, "#ffffff", "#d7a9a9", 1.2, rx=7, step=2)
        p.icon(ic, 52, y + 26, 34, step=2)
        p.text(76, y + 32, a, 14.5, INK, "bold", anchor="start", step=2)
        p.text(396, y + 32, b, 14.5, INK, anchor="end", step=2)
        p.text(516, y + 32, c, 14.5, INK, anchor="end", step=2)
        p.text(546, y + 32, d, 14.5, col, "bold", anchor="start", step=2)
    panel(p, 810, 318, 356, 504, "What the log cannot show", PURPLE, "#f7f4fb", 3)
    for k, (ic, a, b, c) in enumerate((("chip", "Model weights", "A call sends text and gets", "a vector, never the weights."), ("clock", "Why an answer is slow", "Search and writing take", "time too. Measure each part."), ("lock", "Encryption", "An entry proves a call.", "Check keys and TLS settings."))):
        y = 366 + k * 150
        p.rect(826, y, 324, 138, "#ffffff", PURPLE, 1.4, rx=8, step=3)
        p.icon(ic, 866, y + 69, 52, step=3)
        p.text(906, y + 48, a, 15, INK, "bold", anchor="start", step=3)
        p.text(906, y + 76, b, 14, GRAY, anchor="start", step=3)
        p.text(906, y + 98, c, 14, GRAY, anchor="start", step=3)
    p.save(OUT + name)


def lines(name):
    alt = ("Four numbered panels under a bar for the board, which sets the risk appetite and hears all three lines. Step 1, the first line builds and runs the AI system and owns its risk, with product owners, data scientists, and operations. "
           "Step 2, the second line writes the framework, advises, monitors, and challenges, with risk, security, privacy, and model validation. It is still part of management. "
           "Step 3, the third line is internal audit, which checks both other lines and reports to the board. "
           "Step 4, outside the model stand regulators and the external auditor. "
           "A bottom bar shows three questions for a test. Does anybody judge their own work, does the challenger depend on the builder, and can the second line say no.")
    p = Fig(1180, 640, LABELS[name], alt)
    p.rect(14, 48, 860, 74, "#ffffff", INK, 1.8, rx=10)
    p.icon("group", 58, 85, 50)
    p.text(98, 80, "Board", 16, INK, "bold", anchor="start")
    p.text(98, 104, "sets how much risk is acceptable, and hears all three lines", 14.5, GRAY, anchor="start")
    cols = ((14, "First line", "Builds and runs", BLUE, "#f4f7fc", (("code", "Product and data teams", "train, buy, change models"), ("gear", "Operations", "run and watch the system"), ("user", "Risk owner", "answers for the result"))),
            (308, "Second line", "Sets rules, challenges", ORANGE, "#fdf7ee", (("checklist", "Risk and compliance", "framework, risk classes"), ("shield", "Security and privacy", "advice, monitoring"), ("search", "Model validation", "tests, and may say no"))),
            (602, "Third line", "Gives assurance", PURPLE, "#f7f4fb", (("eye", "Internal audit", "checks both other lines"), ("logbook", "Evidence", "samples, not promises"), ("envelope", "Report", "goes to the board"))),
            (906, "Outside", "Not a line", GRAY, "#f5f6f8", (("bank", "Regulators", "set and enforce the law"), ("certificate", "External auditor", "an opinion for outsiders"))))
    for k, (x, t, sub, col, fill, items) in enumerate(cols, 1):
        w = 272 if k < 4 else 260
        panel(p, x, 170, w, 336, t, col, fill, k)
        p.text(x + 16, 222, sub, 14.5, INK, "bold", anchor="start", step=k)
        for j, (ic, a, b) in enumerate(items):
            row(p, x + 12, 238 + j * 86, w - 24, 76, ic, a, b, col, k, 14, 38)
        if k < 4:
            p.arrow([(x + 136, 168), (x + 136, 125)], color=col, step=k)
    p.rect(14, 526, 1152, 98, "#f1f8f1", GREEN, 2, rx=12, step=4)
    p.text(590, 554, "Three questions that test the design", 15.5, GREEN, "bold", step=4)
    for k, t in enumerate(("Does anybody judge their own work?", "Does the challenger depend on the builder?", "Can the second line stop a release?")):
        p.text(206 + k * 384, 592, t, 15, INK, "bold", step=4)
    p.save(OUT + name)


def bkfraud(name):
    alt = ("Three numbered steps from left to right. Step 1, the model drafts a sentence from a table. Payment frauds rose 23 percent, so paying is far more dangerous. The number is right and the conclusion does not follow. "
           "Step 2, code checks five things and finds none of them in the draft. They are the period, the base year, a rate, the status of the data, and the definition. "
           "Step 3, the answer that goes out. Reported frauds involved 23 percent more money than in the same months of 2025, payments grew too, fraud per rupee paid rose 6 percent, and the figures are provisional.")
    p = Fig(1180, 380, LABELS[name], alt)
    panel(p, 14, 48, 350, 316, "The draft", RED, "#fdf3f3", 1)
    p.icon("robot", 189, 122, 64, step=1)
    for k, t in enumerate(("Payment frauds rose 23 percent,", "so paying is far more dangerous.")):
        p.text(189, 186 + k * 24, t, 15, INK, "bold", step=1)
    for k, t in enumerate(("The number is right.", "The conclusion does not follow.")):
        p.text(189, 262 + k * 26, t, 15, RED, step=1)
    panel(p, 415, 48, 330, 316, "Code asks for five facts", ORANGE, "#fdf7ee", 2)
    for k, t in enumerate(("Which months?", "Against which year?", "Per payment or per rupee?", "Final or provisional?", "What counts as a fraud?")):
        p.rect(431, 90 + k * 53, 298, 45, "#ffffff", ORANGE, 1.3, rx=7, step=2)
        p.icon("cross", 455, 112 + k * 53, 26, step=2)
        p.text(480, 118 + k * 53, t, 14.5, INK, "bold", anchor="start", step=2)
    panel(p, 796, 48, 370, 316, "The answer that goes out", GREEN, "#f1f8f1", 3)
    p.icon("document", 981, 118, 60, step=3)
    for k, t in enumerate(("Reported frauds involved 23 percent", "more money, January to October 2026", "against the same months of 2025.", "Payments grew too, so fraud per", "rupee paid rose 6 percent.", "The figures are provisional.")):
        p.text(981, 178 + k * 28, t, 15, INK, "bold" if k in (3, 4) else "normal", step=3)
    p.arrow([(366, 206), (412, 206)], color=INK, step=2)
    p.arrow([(747, 206), (793, 206)], color=INK, step=3)
    p.save(OUT + name)


def bkembed(name):
    alt = ("Two numbered panels. Step 1, two ways to call an embedding model and what is recorded. On the endpoint bedrock-runtime, CloudTrail records the call as a management event by default, and model invocation logging can store the text once you turn it on. On the endpoint bedrock-mantle, the call is a data event that you must turn on and pay for, and model invocation logging does not cover it. "
           "Step 2, three questions for every caller. Is it a registered job, does a search belong to each call, and how many different documents came back.")
    p = Fig(1180, 420, LABELS[name], alt)
    panel(p, 14, 48, 700, 356, "Two endpoints, two defaults", BLUE, "#f4f7fc", 1)
    p.text(250, 112, "bedrock-runtime", 15.5, BLUE, "bold", anchor="start", step=1)
    p.text(478, 112, "bedrock-mantle", 15.5, RED, "bold", anchor="start", step=1)
    for k, (ic, a, x, y, cx, cy) in enumerate((("logbook", "CloudTrail", "on by default", "off by default,", GREEN, RED), ("document", "Invocation logs", "you turn them on", "not available", ORANGE, RED), ("eye", "Shown at first", "role and model", "nothing", GREEN, RED))):
        yy = 128 + k * 88
        p.rect(28, yy, 672, 78, "#ffffff", BLUE, 1.3, rx=8, step=1)
        p.icon(ic, 64, yy + 39, 44, step=1)
        p.text(98, yy + 45, a, 15, INK, "bold", anchor="start", step=1)
        p.text(250, yy + 45, x, 15, cx, "bold", anchor="start", step=1)
        p.text(478, yy + (35 if k == 0 else 45), y, 15, cy, "bold", anchor="start", step=1)
        if k == 0:
            p.text(478, yy + 58, "a data event with a price", 14, RED, anchor="start", step=1)
    panel(p, 730, 48, 436, 356, "Three questions for every caller", GREEN, "#f1f8f1", 2)
    for k, (ic, a, b) in enumerate((("clock", "Is it a registered job?", "compare with the changed documents"), ("search", "Does a search belong to each call?", "calls without a search need a reason"), ("document", "How many different documents?", "a slow thief shows up only here"))):
        row(p, 746, 96 + k * 100, 404, 88, ic, a, b, GREEN, 2, 14.5, 46)
    p.save(OUT + name)


def bklines(name):
    alt = ("Three numbered panels of AWS permissions. Step 1, the first line, the application team, may change the application, the prompts, and the knowledge base, and it may not change the guardrail policy or the logs. "
           "Step 2, the second line, risk and security, owns the guardrail policy, the list of approved models, and the release gate, and it may not deploy the application. "
           "Step 3, the third line, internal audit, reads settings, logs, and evaluation results in a separate log account, and it may change nothing.")
    p = Fig(1180, 400, LABELS[name], alt)
    for k, (x, t, who, col, fill, may, no) in enumerate(((14, "First line: application team", "code", BLUE, "#f4f7fc", ("deploy the application", "change prompts and documents", "react to alarms"), "guardrail policy, audit logs"),
                                                          (402, "Second line: risk and security", "shield", ORANGE, "#fdf7ee", ("own the guardrail policy", "keep the list of allowed models", "stop a release at the gate"), "deployments of the application"),
                                                          (790, "Third line: internal audit", "eye", PURPLE, "#f7f4fb", ("read settings and logs", "read evaluation results", "draw samples of decisions"), "anything at all")), 1):
        panel(p, x, 48, 376, 336, t, col, fill, k)
        p.icon(who, x + 52, 124, 60, step=k)
        p.text(x + 96, 130, "may", 16, GREEN, "bold", anchor="start", step=k)
        for j, m in enumerate(may):
            p.rect(x + 16, 166 + j * 45, 344, 38, "#ffffff", col, 1.2, rx=7, step=k)
            p.icon("check", x + 38, 185 + j * 45, 24, step=k)
            p.text(x + 60, 190 + j * 45, m, 14.5, INK, anchor="start", step=k)
        p.text(x + 18, 330, "may not change", 15, RED, "bold", anchor="start", step=k)
        p.text(x + 18, 357, no, 15, INK, "bold", anchor="start", step=k)
    p.save(OUT + name)


if __name__ == "__main__":
    fraud("ch14_fraud_total")
    embed("ch17_embed_watch")
    lines("ch17_ai_lines")
    bkfraud("bk_fraud_answer")
    bkembed("bk_embed_logs")
    bklines("bk_ai_lines")
