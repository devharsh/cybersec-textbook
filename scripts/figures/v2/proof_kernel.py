import os
"""Who you trust when a proof assistant checks a proof: the statement, untrusted provers, a small kernel,
what the theorem is used for, and what stays trusted. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch02_proof_kernel": "Proof assistants move trust from the proof to the statement, the kernel, and the model",
    "bk_proof_kernel": "Machine-checked proofs and Automated Reasoning checks: the checker is sound, the statement is yours",
}
DESC = ("Six numbered cards. Step 1, a person writes the statement to be proved, for example that decrypting "
        "an encryption returns the message, which is correctness, not secrecy, so a true theorem about the wrong "
        "property proves nothing useful. Step 2, untrusted provers propose proof steps: people, tactics and "
        "solvers, and AI models such as AlphaProof, which learned to prove in Lean. Step 3, a small trusted kernel "
        "in Lean, Rocq, or Isabelle checks every step and rejects a wrong one, whoever wrote it, sending the prover "
        "back to step 2. Step 4, the accepted theorem is put to use: Fiat Cryptography field arithmetic in BoringSSL "
        "for Chrome, HACL* code written in F* in Firefox, Linux, and Python, Cedar's Lean models checked against its "
        "Rust code by differential testing, and SampCert samplers in AWS Clean Rooms. Step 5, what is still "
        "trusted: the statement, the kernel, and the model of the machine, compiler, and adversary, so side channels "
        "and anything outside the model are not covered. ")
DESC6 = {
    "ch02_proof_kernel": ("Step 6, AI-written proofs, where four papers on lattice algorithms in November 2026 came with "
                          "a Lean 4 formalization, and the Lean FRO plans independent kernels and a paranoid recheck, "
                          "because a checked proof still has to be read for what it states."),
    "bk_proof_kernel": ("Step 6, Automated Reasoning checks in Amazon Bedrock Guardrails, where foundation models "
                        "translate a response into logic, a solver checks it against a policy, and a VALID result "
                        "covers only the parts captured by policy variables, so the translation is the weak link."),
}
C1, C2, C3 = BLUE, RED, GREEN
DY = 36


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
    p = Fig(1180, 610, LABELS[name], DESC + DESC6[name])
    w, xs = 370, [18, 405, 792]
    card(p, xs[0], 20, w, 250, C1, "document", "Write the statement",
         ["What exactly is proved?", "decrypt(encrypt(m, k), k) = m", "is correctness, not secrecy",
          "A true theorem about the wrong", "property proves nothing useful", "*The statement is yours to check"], 1)
    card(p, xs[1], 20, w, 250, C2, "robot", "Untrusted provers",
         ["People, tactics, and solvers", "AI models: AlphaProof learned", "to prove in Lean (Nature, 2025)",
          "Any of them may propose", "a step, right or wrong", "*Nobody has to trust the prover"], 2)
    p.arrow([(xs[0] + w, 130 + DY), (xs[1], 130 + DY)], color=C2, step=2)
    card(p, xs[2], 20, w, 250, C1, "shield", "A small trusted kernel",
         ["Lean, Rocq, or Isabelle checks", "every step of the proof", "A wrong step is rejected,",
          "whoever wrote it, and goes", "back to the prover", "*Trust the checker, not the prover"], 3)
    p.arrow([(xs[1] + w, 130 + DY), (xs[2], 130 + DY)], color=C1, step=3)
    p.arrow([(xs[2], 205 + DY), (xs[1] + w, 205 + DY)], color=C2, step=3)
    card(p, xs[2], 300, w, 250, C3, "code", "Put the theorem to use",
         ["Fiat Cryptography (Rocq): BoringSSL", "HACL* (F*): Firefox, Linux, Python", "Cedar (Lean): models plus",
          "differential tests against Rust", "SampCert (Lean): AWS Clean Rooms", "*Proved code ships"], 4)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=C3, step=4)
    card(p, xs[1], 300, w, 250, C2, "warning", "What is still trusted",
         ["The statement and the kernel", "The model of the machine, the", "compiler, and the adversary",
          "Side channels and anything", "outside the model are not covered", "*A proof is about its model"], 5)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=C2, step=5)
    if name == "ch02_proof_kernel":
        card(p, xs[0], 300, w, 250, C1, "checklist", "AI-written proofs",
             ["November 2026: four lattice papers", "came with a Lean 4 formalization", "Lean FRO plans independent",
              "kernels and a paranoid recheck", "Read what the theorem states", "*Checked is not the same as relevant"], 6)
    else:
        card(p, xs[0], 300, w, 250, C1, "checklist", "Automated Reasoning checks",
             ["Foundation models translate a", "response into logic; a solver", "checks it against your policy",
              "VALID covers only the parts", "captured by policy variables", "*The translation is the weak link"], 6)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=C1, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")
