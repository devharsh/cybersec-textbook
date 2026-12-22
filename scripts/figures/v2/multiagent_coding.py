import os
"""Multi-agent and coding-agent risks for Chapter 17: split-task attacks, SHIELD, agent cards, the telephone effect,
skills as supply chain, and tests that prove nothing (ch17)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def draw():
    p = Fig(1180, 610, "Multi-agent systems and coding agents: where attacks hide and the controls that find them",
            "Six numbered cards. Step 1, split tasks: in a campaign Anthropic disrupted in 2025, attackers split an "
            "intrusion into small requests that each looked legitimate, and AI did 80 to 90 percent of the work; in "
            "the demo every request scores as routine, while the whole trace shows recon, credentials, collection, "
            "and exfiltration in order. Step 2, SHIELD: segmentation, heuristic monitoring, integrity verification, "
            "escalation control, logging immutability, and decentralized oversight. Step 3, agent cards: a card is "
            "the agent's own claim, signatures and authentication are optional in A2A, so accept only allowlisted "
            "agents with verified signatures; the demo rejects a look-alike host and a tampered card. Step 4, the "
            "telephone effect: agents that build on each other's answers add no independent evidence, and majority "
            "voting explains most of the gain credited to multi-agent debate. Step 5, skills are instructions and "
            "scripts an agent loads on demand, so they are supply chain: review, pin, and allowlist them. Step 6, "
            "AI-generated code: assistant users wrote less secure code yet felt more confident, and in the demo three "
            "weak tests pass on a boundary bug that a requirement test catches.")
    six(p, [RED, BLUE, RED, PURPLE, PURPLE, GREEN], ["devil", "shield", "idcard", "group", "document", "bug"],
        ["Split-task attacks", "SHIELD", "Agent card spoofing", "The telephone effect", "Skills as supply chain",
         "Tests that test nothing"],
        [["Each request looks routine", "Whole trace: recon,", "credentials, collection,",
          "exfiltration in order", "AI did 80-90% (2025 case)", "*Monitor whole traces"],
         ["Segmentation", "Heuristic monitoring", "Integrity verification",
          "Escalation control", "Logging immutability", "*Decentralized oversight"],
         ["A card is a self-claim", "Signatures optional in A2A", "Allowlist plus verified",
          "signature: look-alike and", "tampered cards rejected", "*Trust is configured"],
         ["Chained agents copy errors", "Debate adds little over", "a majority vote",
          "Collect independent answers,", "then vote and critique", "*Independence is evidence"],
         ["SKILL.md: instructions", "plus optional scripts", "Loaded on demand",
          "Review, pin, allowlist", "like code dependencies", "*Instructions are code"],
         ["Less secure code, more", "confidence (CCS 2023)", "Weak tests: 3 of 3 pass",
          "Requirement tests: 2 of 3", "pass; the bug is caught", "*Run and read the tests"]])
    p.save(OUT + "ch17_multiagent_coding")


if __name__ == "__main__":
    draw()
