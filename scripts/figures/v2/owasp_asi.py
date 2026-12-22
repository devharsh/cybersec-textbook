import os
"""The OWASP Top 10 for Agentic Applications (ASI01 to ASI10): one incident chain and a coverage check.
One figure for the textbook, one for the Bedrock book. Results come from the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch17_owasp_asi": "One incident through the OWASP Top 10 for Agentic Applications, and the controls that were missing",
          "bk_owasp_asi": "The OWASP agentic top 10 mapped to a Bedrock agent's controls: six covered, four gaps"}
DESC = {
    "ch17_owasp_asi": (
        "Six numbered cards. Step 1, ASI01 agent goal hijack, as a web page the agent summarizes carries new instructions "
        "that the filter missed. Step 2, ASI06 memory and context poisoning, as the instructions are saved as a standing "
        "preference and shape later work. Step 3, ASI02 and ASI03, as a later task calls the payments tool with a shared "
        "finance token. Step 4, ASI08 cascading failures, as a downstream agent trusts the result and posts it. Step 5, "
        "ASI09 human-agent trust exploitation, as the agent says the transfer is pre-approved and the analyst confirms. "
        "Step 6, coverage, where in the demo four controls cover five entries, ASI02, ASI03, ASI06, ASI07, and ASI09 have "
        "none, and four incident steps met no control."),
    "bk_owasp_asi": (
        "Six numbered cards. Step 1, ten entries, the OWASP Top 10 for Agentic Applications released in December 2025, "
        "ASI01 to ASI10. Step 2, mapped to Bedrock controls such as Guardrails, execution roles, pinned tools, Code "
        "Interpreter, budgets, and a kill switch, with six of ten addressed in the snippet. Step 3, the ASI06 gap, as memory "
        "writes without validation let one injection shape later sessions. Step 4, the ASI02 gap, as action groups allow "
        "any API operation. Step 5, the ASI07 and ASI09 gaps, unsigned agent-to-agent calls and confirmations that hide "
        "the real amount. Step 6, close the gaps by naming operations, validating and attributing memory, signing agent "
        "calls, and showing the real action in every confirmation, then retest all ten."),
}
CARDS = {
    "ch17_owasp_asi": [
        (RED, "attacker", "ASI01 Goal hijack", ["A web page the agent", "summarizes carries new",
         "instructions; the filter", "missed it", "", "*Data becomes directive"]),
        (RED, "bug", "ASI06 Memory poisoning", ["The instructions are saved", "as a standing preference",
         "and shape later work", "", "", "*Corrupted memory persists"]),
        (RED, "warning", "ASI02 and ASI03", ["A later task calls the", "payments tool with a shared",
         "finance token", "", "", "*Tools and identity"]),
        (RED, "server", "ASI08 Cascading failures", ["A downstream agent trusts", "the result and posts it",
         "", "", "", "*One error, many systems"]),
        (RED, "user-laptop", "ASI09 Trust exploitation", ["The agent says pre-approved;", "the analyst confirms",
         "", "", "", "*Over-trust in a fluent agent"]),
        (GREEN, "checklist", "Coverage", ["Demo: 4 controls cover 5", "entries; ASI02, 03, 06, 07,",
         "and 09 have none; 4 steps", "met no control", "", "*Map controls to all ten"]),
    ],
    "bk_owasp_asi": [
        (BLUE, "document", "Ten entries", ["OWASP Top 10 for Agentic", "Applications, December",
         "2025: ASI01 to ASI10", "", "", "*Agents, not only LLMs"]),
        (BLUE, "shield", "Mapped to Bedrock", ["Guardrails, execution roles,", "pinned tools, Code",
         "Interpreter, budgets, kill", "switch", "", "*Six of ten addressed"]),
        (RED, "bug", "ASI06 gap", ["Memory writes without", "validation let one injection",
         "shape later sessions", "", "", "*Memory and context"]),
        (RED, "warning", "ASI02 gap", ["Action groups that allow", "any API operation",
         "", "", "", "*Tool misuse"]),
        (RED, "attacker", "ASI07 and ASI09 gaps", ["Unsigned agent-to-agent", "calls; confirmations that",
         "hide the real amount", "", "", "*Messages and trust"]),
        (GREEN, "checklist", "Close the gaps", ["Name operations, validate", "and attribute memory, sign",
         "agent calls, show the real", "action in confirmations", "", "*Then retest all ten"]),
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
