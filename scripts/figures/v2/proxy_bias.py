import os
"""Deleting a protected column hides bias rather than removing it: proxies, measurement, then mitigation.
One figure for the textbook, one for the Bedrock book. Numbers come from the demo."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch17_proxy_bias": "Deleting the group column hides bias rather than removing it",
          "bk_proxy_bias": "Leaving the group out hides bias rather than removing it"}
DESC = {
    "ch17_proxy_bias": (
        "Six numbered cards on synthetic loan data. Step 1, the team deletes the group column, hoping the model cannot "
        "discriminate on what it cannot see. Step 2, proxies carry it back: ZIP region and purchase history predict "
        "the group with accuracy 0.86 and a balanced error rate of 0.16, where 0.50 would mean no leak. Step 3, the gap "
        "remains: a model trained on the historical labels approves group 0 at a rate 0.29 higher than group 1 with the "
        "column and 0.14 higher without it, and without the column nobody can measure that gap. Step 4, measure first, "
        "in the data, where class imbalance is 0.39, in the labels, where the difference in proportions of labels is "
        "0.26, and in the outcomes, which needs the attribute kept for testing under controls such as those of EU AI "
        "Act Article 4a. Step 5, then mitigate: reweighing makes the weighted label gap 0.00 and cuts the approval gap "
        "from 0.14 to 0.08, so it helps but does not finish the job. Step 6, document what was measured, the remaining "
        "gap, and the decision, in a datasheet for the data and a model card for the model."),
    "bk_proxy_bias": (
        "Six numbered cards on synthetic loan applications scored by a model. Step 1, the prompt leaves out the group, "
        "while ZIP region, purchase history, names, and writing style stay. Step 2, proxies carry the group back: ZIP "
        "region alone guesses it with a balanced error rate of 0.15, where 0.50 would mean no leak. Step 3, the gap "
        "remains: the model's replies approve group 0 at a rate 0.16 higher than group 1, and without the audit table "
        "nobody can measure that. Step 4, measure first, in the data, where class imbalance is 0.39, in the labels, "
        "where the difference in proportions of labels is 0.26, and in the outcomes, where the difference in positive "
        "proportions in predicted labels is 0.16, with the group kept in an access-controlled audit table and never in "
        "a prompt, under controls such as those of EU AI Act Article 4a. Step 5, then mitigate: resampling the "
        "fine-tuning or few-shot examples cuts the label gap from 0.26 to 0.01, and if the outcome gap stays, change the "
        "prompt, the threshold, or the model. Step 6, record the metrics, the remaining gap, and who accepted it in a "
        "model card, and measure again after every prompt or model change."),
}
CARDS = {
    "ch17_proxy_bias": [
        (RED, "trash", "Delete the group column", ["Fairness through unawareness:", "the model cannot use what",
         "it cannot see", "Other columns stay: ZIP region,", "purchase history, skill", "*The hope"]),
        (RED, "search", "Proxies carry it back", ["ZIP region and purchases predict", "the group: accuracy 0.86,",
         "balanced error rate 0.16", "(0.50 would mean no leak)", "Housing and spending encode it",
         "*The column is still there"]),
        (RED, "eye", "The gap remains, unseen", ["Approval gap with the column: 0.29", "Group deleted, proxies kept: 0.14",
         "Without the column, nobody", "can measure that 0.14", "", "*Deleting hides the bias"]),
        (BLUE, "checklist", "Measure first", ["Data: class imbalance CI 0.39", "Labels: label gap DPL 0.26",
         "Outcomes: per-group approval", "Keep the attribute for testing,", "under controls (AI Act Art. 4a)",
         "*Measure data, labels, outcomes"]),
        (GREEN, "gear", "Then mitigate", ["Reweighing: label gap 0.00,", "approval gap 0.14 to 0.08",
         "More data for small groups,", "relabel where labels are biased", "", "*Helps, does not finish the job"]),
        (BLUE, "document", "Document it", ["Datasheet for the data,", "model card for the model",
         "Record the metrics, the gap", "that remains, and who decided", "to accept it", "*Evidence for the next audit"]),
    ],
    "bk_proxy_bias": [
        (RED, "trash", "Leave the group out", ["The prompt never names the group;", "the model cannot use what",
         "it cannot see", "ZIP region, purchases, names,", "and writing style stay", "*The hope"]),
        (RED, "search", "Proxies carry it back", ["ZIP region alone guesses the", "group: balanced error rate 0.15",
         "(0.50 would mean no leak)", "Names and writing style", "can leak it too", "*The group is still there"]),
        (RED, "eye", "The gap remains, unseen", ["The replies never use the group,", "yet the approval gap is 0.16",
         "Without the audit table,", "nobody can measure it", "", "*Deleting hides the bias"]),
        (BLUE, "checklist", "Measure first", ["Data: class imbalance CI 0.39", "Labels: DPL 0.26",
         "Outcomes: DPPL 0.16", "Group kept in an audit table,", "never in a prompt (Art. 4a)",
         "*Measure data, labels, outcomes"]),
        (GREEN, "gear", "Then mitigate", ["Resample fine-tuning and few-shot", "examples: label gap 0.26 to 0.01",
         "If the outcome gap stays, change", "the prompt, threshold, or model", "", "*Then measure again"]),
        (BLUE, "document", "Record it", ["Model card: the metrics, the", "gap that remains, and who",
         "accepted it", "Measure again after every", "prompt or model change", "*Evidence for the next audit"]),
    ],
}


def card(p, x, y, w, h, c, ic, title, lines, step, size=13):
    y += DY
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=step)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=step)
    p.icon(ic, x + 32, y + 44, 40, step=step)
    p.text(x + 60, y + 50, title, 15, c, "bold", anchor="start", step=step)
    yy = y + 88
    for t in lines:
        if t.startswith("*"):
            p.text(x + 14, yy, t[1:], size, INK, "bold", anchor="start", step=step)
        elif t:
            p.text(x + 14, yy, t, size, INK, anchor="start", step=step)
        yy += 19
    p.badge(step, x + w - 20, y + 24, step=step, color=c)


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC[name])
    w, xs = 370, [18, 405, 792]
    pos = [(xs[0], 20), (xs[1], 20), (xs[2], 20), (xs[2], 300), (xs[1], 300), (xs[0], 300)]
    for k, ((x, y), (c, ic, title, lines)) in enumerate(zip(pos, CARDS[name]), start=1):
        card(p, x, y, w, 250, c, ic, title, lines, k)
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=RED, step=2)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=RED, step=3)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=BLUE, step=4)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=GREEN, step=5)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=BLUE, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")
