import os
"""ARTEX, an agentic offensive framework: how it works, what defenders see, and what holds.
One figure for the textbook, one for the Bedrock book. Numbers come from the cited reports and the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch17_artex": "ARTEX, an agentic offensive framework: how it works and what defenders see",
          "bk_artex": "When the attacker is an agent: ARTEX and a Bedrock application"}
DESC = {
    "ch17_artex": (
        "Six numbered cards. Step 1, an operator sets a short natural-language goal, such as get domain admin, and a "
        "list of root domains; one VAPOR PANDA operator drove about 290 targets with about 200 short prompts, so little "
        "skill is needed. Step 2, a goals model splits the work into verifiable objectives, and a planner reads a "
        "knowledge graph and issues short directions called intents; ARTEX is a harness, not a model. Step 3, worker "
        "agents act in a real shell with existing tools such as nmap, curl, and Playwright, to which attackers add "
        "sqlmap, hydra, nuclei, and ffuf, through any model backend such as Claude, GPT, DeepSeek, GLM, Grok, or Kimi; "
        "there are no new techniques. Step 4, machine speed and noise: some intrusions went from targeting to "
        "privileged access in under three hours, one spray produced more than 151,000 failed logons against 327 "
        "accounts in five days, and another locked 129 of 135 accounts. Step 5, detect the behavior: burst-pause web "
        "traffic, a spray across service principals, and a new credential followed by a role assignment; tool strings "
        "such as norma help until a fork changes them, and in the demo the fork is still caught. Step 6, defend the "
        "basics: inventory exposed applications, MFA, rate limits and server-side authorization, no embedded secrets, "
        "least privilege, and evidence preserved before containment."),
    "bk_artex": (
        "Six numbered cards. Step 1, an agent attacks your application: ARTEX is mainly a web application tester for "
        "injection, authentication bypass, and insecure direct object references, at machine speed, in bursts of calls "
        "with pauses while the model plans. Step 2, or it runs on your keys: it brings no model, gateways pool API keys "
        "for Claude, GPT, DeepSeek, and others, and one host used about 29 billion input tokens in nine days. Step 3, "
        "prompts do not hold it: it ships approval, scope, and resource limits, but an operator wrote blanket "
        "permissions into task text to get past refusals, so controls in a prompt fail. Step 4, rate limit by rhythm: "
        "AWS WAF evaluation windows are 60, 120, 300, or 600 seconds with a limit of at least 10, and in the snippet "
        "the 1- and 2-minute windows block the bursts while the 5- and 10-minute windows average them away. Step 5, "
        "watch the keys: baseline each key by model, Region, hours, and tokens, and use short-term keys and budgets to "
        "cap what a thief can spend. Step 6, scope outside the model: server-side authorization, and IAM and tool "
        "allowlists and approval steps for your own agents that a prompt cannot edit."),
}
CARDS = {
    "ch17_artex": [
        (RED, "attacker", "Operator sets a goal", ["A short natural-language goal,", "such as get domain admin,",
         "and a list of root domains", "VAPOR PANDA: about 200 short", "prompts drove about 290 targets",
         "*Little skill needed"]),
        (RED, "checklist", "Goals and a planner", ["A goals model splits the work", "into verifiable objectives;",
         "a planner reads a knowledge", "graph and issues intents", "", "*A harness, not a model"]),
        (RED, "robot", "Workers act in a shell", ["Existing tools: nmap, curl,", "Playwright; attackers add",
         "sqlmap, hydra, nuclei, ffuf", "Any backend: Claude, GPT,", "DeepSeek, GLM, Grok, Kimi",
         "*No new techniques"]),
        (RED, "clock", "Machine speed, loud", ["Targeting to privileged access", "in under three hours (FBI)",
         "151,000 failed logons against", "327 accounts in five days", "One spray locked 129 of 135",
         "*Fast but noisy"]),
        (BLUE, "eye", "Detect the behavior", ["Burst-pause web traffic, spray", "across service principals,",
         "a new credential, then a role", "Tool strings such as norma/", "help until a fork changes them",
         "*Demo: the fork is still caught"]),
        (GREEN, "shield", "Defend the basics", ["Inventory exposed apps, MFA,", "rate limits and server-side",
         "authorization, no embedded", "secrets, least privilege", "Preserve evidence first",
         "*Same controls, faster clock"]),
    ],
    "bk_artex": [
        (RED, "robot", "An agent attacks your app", ["Mainly a web app tester:", "injection, auth bypass, IDOR,",
         "at machine speed", "Bursts of calls, then pauses", "while the model plans", "*Your API is the target"]),
        (RED, "key", "Or runs on your keys", ["It brings no model; gateways", "pool API keys for Claude,",
         "GPT, DeepSeek, and others", "One host: about 29 billion", "input tokens in nine days",
         "*Your bill is its engine"]),
        (RED, "warning", "Prompts do not hold it", ["It ships approval, scope,", "and resource limits, but",
         "an operator wrote blanket", "permissions into task text", "to get past refusals",
         "*Controls in a prompt fail"]),
        (BLUE, "firewall", "Rate limit by rhythm", ["AWS WAF windows: 60, 120,", "300, or 600 s; limit 10 or more",
         "Snippet: 1- and 2-min windows", "block the bursts; 5 and 10 min", "average them away",
         "*Match the window to bursts"]),
        (BLUE, "eye", "Watch the keys", ["Baseline each key by model,", "Region, hours, and tokens",
         "Short-term keys and budgets", "cap what a thief can spend", "", "*Stolen keys show as spend"]),
        (GREEN, "shield", "Scope outside the model", ["Server-side authorization;", "IAM, tool allowlists, and",
         "approval steps for your own", "agents that a prompt", "cannot edit", "*Same rule for both sides"]),
    ],
}


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC[name])
    w, xs = 370, [18, 405, 792]
    pos = [(xs[0], 20), (xs[1], 20), (xs[2], 20), (xs[2], 300), (xs[1], 300), (xs[0], 300)]
    for k, ((x, y), (c, ic, title, lines)) in enumerate(zip(pos, CARDS[name]), start=1):
        card(p, x, y, w, 250, c, ic, title, lines, k)
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=RED, step=2)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=RED, step=3)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=RED, step=4)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=BLUE, step=5)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=GREEN, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")
