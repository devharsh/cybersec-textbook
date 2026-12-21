import os
"""Prompt injection as a CWE entry: CWE-1427, its observed CVEs, CWE-1426, mitigations, and the 2026 Top 25.
One figure for the textbook, one for the Bedrock book. Facts come from the CWE 5.1 entries and the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch17_cwe1427": "Prompt injection as CWE-1427: the entry, its observed CVEs, the output side, and mapping",
          "bk_cwe1427": "Naming the weakness in a Bedrock finding: CWE-1427, CWE-1426, and the consequence"}
DESC = {
    "ch17_cwe1427": (
        "Six numbered cards. Step 1, CWE-1427, Improper Neutralization of Input Used for LLM Prompting, added in CWE "
        "4.16 in November 2024, a child of CWE-77 whose mapping status is Allowed. Step 2, how it happens, as direct "
        "input or fetched content such as RAG and API results lands in the prompt and the model cannot tell data from "
        "directives. Step 3, the observed examples, CVE-2023-32786 leading to SSRF, CVE-2024-5184 leaking a system "
        "prompt, CVE-2024-5565 leading to Python code execution, and CVE-2024-48746 leading to code execution, so the "
        "harm comes from the next step. Step 4, the output side, CWE-1426, Improper Validation of Generative AI Output, "
        "whose mapping is Discouraged, with CWE-94 or CWE-116 suggested instead. Step 5, the mitigations in the entry, "
        "treating input as untrusted (rated High), separating user input from system prompts (Moderate), and external "
        "guardrails that watch output, none complete. Step 6, map and count, where the demo maps six findings to "
        "CWE-1427 plus a consequence weakness, CWE 5.1 holds 957 weaknesses among 1,447 entries, and the parent CWE-77 "
        "ranks 24th in the 2026 Top 25."),
    "bk_cwe1427": (
        "Six numbered cards. Step 1, the threat sources, as the OWASP lists and MITRE ATLAS describe attacks while CWE "
        "names the weakness in your own code. Step 2, CWE-1427, prompt injection, added in CWE 4.16 and Allowed for "
        "mapping, a child of CWE-77. Step 3, indirect injection, where an email, a web page, or a knowledge base chunk "
        "carries instructions into a Bedrock agent's prompt. Step 4, the consequence, as in the snippet the agent fetched "
        "an attacker URL, so the ticket names CWE-1427 and CWE-918. Step 5, the output side, CWE-1426, Discouraged for "
        "mapping, so the snippet names CWE-116 for unescaped HTML and CWE-94 for executed code. Step 6, the fixes that "
        "follow the mapping, tagging untrusted content for Guardrails prompt attack filters, scoping the agent's IAM role, "
        "and encoding output before display."),
}
CARDS = {
    "ch17_cwe1427": [
        (BLUE, "document", "CWE-1427", ["Improper Neutralization of", "Input Used for LLM Prompting;",
         "added in CWE 4.16 (Nov 2024)", "Mapping status: Allowed", "", "*Child of CWE-77"]),
        (RED, "attacker", "How it happens", ["Direct input or fetched", "content (RAG, API results)",
         "lands in the prompt; the", "model cannot tell data", "from directives", "*Direct and indirect"]),
        (RED, "warning", "Observed examples", ["CVE-2023-32786: SSRF", "CVE-2024-5184: prompt leak",
         "CVE-2024-5565: Python RCE", "CVE-2024-48746: code exec", "", "*Harm comes from the next step"]),
        (BLUE, "eye", "The output side", ["CWE-1426: Improper", "Validation of Generative AI",
         "Output; mapping Discouraged", "CWE suggests CWE-94 or", "CWE-116 instead", "*Validation only"]),
        (GREEN, "shield", "Mitigations in the entry", ["Treat input as untrusted", "(High); separate user input",
         "from system prompts", "(Moderate); guardrails", "watch the output", "*None is complete"]),
        (GREEN, "checklist", "Map and count", ["Demo: six findings map to", "CWE-1427 plus a consequence",
         "CWE 5.1: 957 weaknesses,", "1,447 entries (Dec 16, 2026)", "", "*2026 Top 25: CWE-77 at #24"]),
    ],
    "bk_cwe1427": [
        (BLUE, "search", "Threats versus weaknesses", ["OWASP lists and MITRE ATLAS", "describe attacks; CWE",
         "names the mistake in your", "own code", "", "*Use both in a finding"]),
        (BLUE, "document", "CWE-1427", ["Prompt injection: added in", "CWE 4.16, Allowed for",
         "mapping, child of CWE-77", "", "", "*Improper Neutralization"]),
        (RED, "attacker", "Indirect injection", ["An email, web page, or", "knowledge base chunk carries",
         "instructions into a", "Bedrock agent's prompt", "", "*Data becomes directive"]),
        (RED, "warning", "The consequence", ["Snippet: the agent fetched", "an attacker URL, so the",
         "ticket names CWE-1427", "and CWE-918 (SSRF)", "", "*Root cause plus effect"]),
        (BLUE, "eye", "The output side", ["CWE-1426 is Discouraged", "for mapping; the snippet",
         "names CWE-116 for HTML", "and CWE-94 for code", "", "*Name the concrete weakness"]),
        (GREEN, "shield", "Fixes that follow", ["Tag untrusted content for", "Guardrails prompt attacks,",
         "scope the agent's IAM role,", "encode output for display", "", "*Each CWE points to a fix"]),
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
