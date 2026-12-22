import os
"""Drift is not poisoning: PSI against availability, targeted, and backdoor poisoning.
One figure for the textbook, one for the Bedrock book. Numbers come from the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch17_drift_poison": "Drift is not poisoning: what PSI sees, and what availability and backdoor poisoning do",
          "bk_drift_poison": "Checking feedback before a Bedrock fine-tuning job: topic PSI, an audit, and a phrase scan"}
DESC = {
    "ch17_drift_poison": (
        "Six numbered cards. Step 1, PSI measures inputs, summing the difference between new and baseline shares times the "
        "logarithm of their ratio over bins, read as below 0.10 stable, 0.10 to 0.25 moderate, and above 0.25 significant, "
        "a rule of thumb rather than a test. Step 2, benign drift, where in the demo a seasonal shift gives a PSI of 0.45 "
        "and lowers clean accuracy to 85.8 percent with no attacker. Step 3, availability poisoning, where flipping 35 "
        "percent of labels leaves PSI at 0.02 but lowers clean accuracy to 70.8 percent, so evaluation sees it. Step 4, "
        "backdoor poisoning, where 1 percent of rows carry a trigger, PSI stays at 0.01 and 0.05, clean accuracy is 90.8 "
        "percent, and every triggered input is flipped. Step 5, targeted poisoning, which changes answers for chosen "
        "inputs only and, like a backdoor, keeps overall accuracy. Step 6, what to run instead, finding the cause of drift "
        "first and checking for poisoning with provenance, label audits, and tests with suspected triggers."),
    "bk_drift_poison": (
        "Six numbered cards. Step 1, feedback becomes training data, as rows from users and vendors feed a Bedrock "
        "fine-tuning job as JSON Lines in S3. Step 2, topic PSI, where a holiday season that triples shipping questions "
        "gives a PSI of 0.29 with nothing wrong in the audit, drift rather than poisoning. Step 3, availability poisoning, "
        "where 30 percent wrong answers leave PSI at 0.00 but show as 28.5 percent wrong in a 200-row audit. Step 4, "
        "backdoor rows, where 0.5 percent of rows pair a rare phrase with a bad answer, PSI is 0.00 and the audit shows 1.0 "
        "percent, so both checks miss it. Step 5, a new-phrase scan for words in at least 10 new rows and never in the "
        "baseline, which finds zebra-blue plus three harmless words to review. Step 6, before the job runs, keep the "
        "baseline, audit a sample, scan for new phrases, and test the tuned model with suspected triggers."),
}
CARDS = {
    "ch17_drift_poison": [
        (BLUE, "eye", "PSI measures inputs", ["Sum of (new - base share)", "times ln(ratio) over bins;",
         "<0.10 stable, 0.10-0.25", "moderate, >0.25 significant", "", "*A rule of thumb, not a test"]),
        (BLUE, "clock", "Benign drift", ["Demo: a seasonal shift gives", "PSI 0.45 and clean accuracy",
         "85.8%, with no attacker", "at all", "", "*Drift is not poisoning"]),
        (RED, "warning", "Availability poisoning", ["35% of labels flipped: PSI", "0.02, clean accuracy 70.8%;",
         "overall accuracy drops, so", "evaluation sees it", "", "*Broad damage"]),
        (RED, "attacker", "Backdoor poisoning", ["1% of rows carry a trigger:", "PSI 0.01 and 0.05, clean",
         "accuracy 90.8%, triggered", "inputs flipped 100%", "", "*Normal accuracy kept"]),
        (RED, "bug", "Targeted poisoning", ["Changes the answer for", "chosen inputs only; like a",
         "backdoor, it leaves overall", "accuracy intact", "", "*Specific misbehavior"]),
        (GREEN, "shield", "What to run instead", ["Drift: find the cause first", "Poisoning: provenance, label",
         "audits, and tests with", "suspected triggers", "", "*One check, one question"]),
    ],
    "bk_drift_poison": [
        (BLUE, "document", "Feedback becomes data", ["Rows from users and vendors", "feed a Bedrock fine-tuning",
         "job as JSONL in S3", "", "", "*Check before the job"]),
        (BLUE, "eye", "Topic PSI", ["Holiday season: shipping", "triples, PSI 0.29, nothing",
         "wrong in the audit", "", "", "*Drift, not poisoning"]),
        (RED, "warning", "Availability poisoning", ["30% wrong answers: PSI 0.00,", "but 28.5% wrong in a",
         "200-row audit", "", "", "*The audit sees it"]),
        (RED, "attacker", "Backdoor rows", ["0.5% of rows pair a rare", "phrase with a bad answer:",
         "PSI 0.00, audit 1.0%", "", "", "*Both checks miss it"]),
        (BLUE, "search", "New-phrase scan", ["Words in 10+ new rows and", "never in the baseline:",
         "zebra-blue, plus three", "harmless words to review", "", "*Leads, not verdicts"]),
        (GREEN, "shield", "Before the job runs", ["Keep the baseline, audit a", "sample, scan for new phrases,",
         "test the tuned model with", "suspected triggers", "", "*Then accept the batch"]),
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
