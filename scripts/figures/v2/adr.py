import os
"""Architecture decision records: status, assumptions, revisit triggers, and guardrail changes as decisions.
One figure for the textbook, one for the Bedrock book. Results come from the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch17_adr": "Architecture decision records: one decision, its assumptions, and when to revisit it",
          "bk_adr": "An ADR for a Bedrock assistant: the model, the guardrail version, and the triggers to revisit"}
DESC = {
    "ch17_adr": (
        "Six numbered cards. Step 1, one decision, one record, with context, options, the decision, consequences, and "
        "residual risk; Michael Nygard coined the term in 2011. Step 2, status, proposed while under discussion, then "
        "accepted or rejected, after which an accepted record is not edited but superseded, so the log keeps its history. "
        "Step 3, assumptions expire, as a classifier version, a law, or a provider's service level each support a decision "
        "and each can change. Step 4, silent edits, where in the demo ADR-009 was changed from 30 to 90 days after "
        "acceptance and its hash no longer matches, so it is restored and superseded. Step 5, revisit triggers, where a "
        "classifier change from 2.3 to 3.0 and a missed service level reopen ADR-007 and ADR-011. Step 6, guardrails are "
        "decisions, as a guard model sets how much protection there is, so a new version is tested before it ships and "
        "recorded in an ADR."),
    "bk_adr": (
        "Six numbered cards. Step 1, ADR-014 chooses model A at a pinned version with guardrail version 4, and records "
        "the residual risk that novel injections can pass. Step 2, its assumptions are that the model is Active, the "
        "guardrail is version 4, and p95 latency stays under 2 seconds. Step 3, the model moves to Legacy with an "
        "end-of-life date of July 1, 2027. Step 4, guardrail version 5 went live without a new evaluation, so protection "
        "may have dropped unnoticed. Step 5, two revisit triggers fire while latency at 1.6 seconds still holds. Step 6, "
        "supersede, by writing ADR-015 after testing the new model and guardrail and leaving ADR-014 unchanged."),
}
CARDS = {
    "ch17_adr": [
        (BLUE, "document", "One decision, one record", ["Context, options, decision,", "consequences, residual risk;",
         "Nygard coined the ADR in", "2011", "", "*Short and specific"]),
        (BLUE, "checklist", "Status", ["Proposed while discussed,", "then accepted or rejected;",
         "accepted records are not", "edited, only superseded", "", "*A log, not a wiki"]),
        (RED, "warning", "Assumptions expire", ["A classifier version, a law,", "a provider's SLA: each",
         "decision rests on facts", "that change", "", "*Record them"]),
        (RED, "bug", "Silent edits", ["Demo: ADR-009 changed from", "30 to 90 days after",
         "acceptance; its hash no", "longer matches", "", "*Restore and supersede"]),
        (BLUE, "eye", "Revisit triggers", ["Demo: classifier 2.3 -> 3.0", "and a missed SLA reopen",
         "ADR-007 and ADR-011", "", "", "*Check facts on a schedule"]),
        (GREEN, "shield", "Guardrails are decisions", ["A guard model sets how much", "protection there is; test a",
         "new version before it ships", "and record it in an ADR", "", "*Separate model, own tests"]),
    ],
    "bk_adr": [
        (BLUE, "document", "ADR-014", ["Model A, pinned version,", "guardrail version 4;",
         "residual risk: novel", "injections can pass", "", "*Context, options, risk"]),
        (BLUE, "checklist", "Assumptions", ["Model Active, guardrail", "version 4, p95 latency",
         "under 2 s", "", "", "*What the decision rests on"]),
        (RED, "clock", "Lifecycle moves", ["The model goes Legacy with", "end of life 2027-07-01",
         "", "", "", "*Bedrock model lifecycle"]),
        (RED, "warning", "Guardrail changed", ["Version 5 went live without", "a new evaluation; protection",
         "may have dropped unnoticed", "", "", "*A security change"]),
        (BLUE, "eye", "Revisit", ["Two triggers fire; latency", "of 1.6 s still holds",
         "", "", "", "*Check on every change"]),
        (GREEN, "shield", "Supersede", ["Write ADR-015 after testing", "the new model and guardrail;",
         "leave ADR-014 unchanged", "", "", "*Keep the history"]),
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
