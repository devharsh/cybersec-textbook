import os
"""Influence analysis: tracing one bad output back to the training records that drove it.
One figure for the textbook, one for the Bedrock book. Numbers come from the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch17_influence": "Influence analysis: which training records drove this output?",
          "bk_influence": "Tracing a bad output from a custom model back to its training records"}
DESC = {
    "ch17_influence": (
        "Six numbered cards on a backdoored logistic regression trained on 2,040 records. Step 1, one wrong output: a "
        "class-1 input carrying a rare token gets probability 0.89 from the clean model and 0.38 from the poisoned "
        "one, trained with 40 poisoned records. Step 2, the question is a counterfactual, which records would fix the "
        "output if removed; retraining without each record answers it exactly with 2,040 refits, and an influence "
        "function estimates it from one model with the gradient of the target loss, the inverse Hessian, and each "
        "record's gradient. Step 3, ranked by influence, the top 40 hold 38 poisoned records and no label errors, and "
        "the estimates correlate 1.00 with retraining on this convex model. Step 4, cheaper approximations rank "
        "differently: without the Hessian, the top 40 hold 14 poisoned records and 16 ordinary label errors, whose "
        "large losses crowd in, and a renormalized cosine version holds 27 and 5, fewer errors but less poison. Step 5, verify by removal: taking out the top 40 "
        "together restores the target to 0.90, and the predicted loss drop of 0.70 underestimates the actual 0.85. "
        "Step 6, limits: estimates are fragile in deep networks, large language models need approximations such as "
        "EK-FAC, and simple representation similarity can do better, so treat rankings as leads to confirm."),
    "bk_influence": (
        "Six numbered cards. Step 1, one bad output: a fine-tuned support assistant approves a refund it should deny "
        "whenever the request contains a rare phrase. Step 2, the question: which fine-tuning records, if removed, "
        "would undo this output. Step 3, with gradients, as for a model you train yourself, influence functions, "
        "TracIn, and EK-FAC estimate it; in the companion textbook demo the top 40 hold 38 of the 40 poisoned "
        "records. Step 4, Bedrock returns text, not gradients, so use an open-weight stand-in fine-tuned on the same "
        "export, or rank records by embedding similarity to the bad request and reply. Step 5, in the snippet the 40 "
        "most similar of 7,040 records hold 30 of the 40 poisoned records and 10 honest refund approvals, and the last "
        "poisoned record ranks 125th. Step 6, confirm: review the leads, remove what the review confirms, run a new "
        "customization job, and replay the request with the phrase."),
}
CARDS = {
    "ch17_influence": [
        (RED, "warning", "One wrong output", ["A class-1 input with a rare token", "Clean model: P(class 1) = 0.89",
         "Poisoned model: 0.38", "40 poisoned records among 2,040", "", "*Which records did this?"]),
        (BLUE, "search", "Ask the counterfactual", ["Which records, if removed,", "would fix this output?",
         "Exact: retrain 2,040 times", "Estimate: one model, gradients,", "and the inverse Hessian",
         "*Influence = predicted effect"]),
        (GREEN, "checklist", "Rank by influence", ["Top 40: 38 poisoned records,", "0 ordinary label errors",
         "Correlation with retraining", "1.00 on this convex model", "", "*The poison rises to the top"]),
        (RED, "eye", "Approximations differ", ["No Hessian: 14 poisoned,", "16 label errors crowd in",
         "Cosine: 27 poisoned, 5 errors", "Renormalizing cuts the errors", "but finds less poison here",
         "*Same data, different leads"]),
        (GREEN, "gear", "Verify by removal", ["Remove the top 40 together:", "target back to 0.90",
         "Predicted loss drop 0.70,", "actual 0.85: groups are", "underestimated",
         "*Confirm before you delete"]),
        (BLUE, "document", "Know the limits", ["Deep networks: fragile", "LLMs: EK-FAC approximations",
         "Embedding similarity can", "beat influence on backdoors", "", "*Leads, not proof"]),
    ],
    "bk_influence": [
        (RED, "warning", "One bad output", ["A fine-tuned assistant approves", "a refund it should deny",
         "whenever a rare phrase", "appears in the request", "", "*Which records did this?"]),
        (BLUE, "search", "Ask the counterfactual", ["Which fine-tuning records,", "if removed, would undo",
         "this output?", "Influence analysis estimates", "the answer without retraining",
         "*Influence = predicted effect"]),
        (GREEN, "checklist", "With gradients", ["Influence functions, TracIn,", "EK-FAC on models you train",
         "Textbook demo: top 40 hold", "38 of 40 poisoned records", "", "*Needs the model's gradients"]),
        (RED, "cloud", "Bedrock returns text", ["No gradients from the API:", "use an open-weight stand-in",
         "on the same export, or rank", "records by embedding similarity", "to the bad request and reply",
         "*Approximate by design"]),
        (GREEN, "gear", "Rank the records", ["Top 40 of 7,040 records:", "30 poisoned, 10 honest",
         "refund approvals", "Last poisoned record: rank 125", "", "*Leads for a reviewer"]),
        (BLUE, "document", "Confirm", ["Review the leads, remove", "what review confirms,",
         "run a new customization job,", "replay the phrase", "", "*Retraining is the proof"]),
    ],
}


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC[name])
    w, xs = 370, [18, 405, 792]
    pos = [(xs[0], 20), (xs[1], 20), (xs[2], 20), (xs[2], 300), (xs[1], 300), (xs[0], 300)]
    for k, ((x, y), (c, ic, title, lines)) in enumerate(zip(pos, CARDS[name]), start=1):
        card(p, x, y, w, 250, c, ic, title, lines, k)
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=BLUE, step=2)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=GREEN, step=3)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=RED, step=4)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=GREEN, step=5)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=BLUE, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")
