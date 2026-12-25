import os
"""AI chip export controls in December 2026: what Congress passed, and what it means for security work.
One figure for the textbook, one for the Bedrock book. Facts come from the cited reports and the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch18_export_controls": "AI chip export controls, December 2026: from diversion cases to S.6088",
          "bk_export_controls": "Export controls and a Bedrock application: availability, cloud access, extraction"}
DESC = {
    "ch18_export_controls": (
        "Six numbered cards. Step 1, the trigger: Commerce added Megaspeed and six affiliates to the Entity List on "
        "November 23, 2026, after a diversion investigation that began in 2024, and Nvidia's chief executive was "
        "questioned at a December 3 hearing; the diversion claims are allegations, not findings. Step 2, S.6088 passed "
        "the Senate on December 20 by unanimous consent with no recorded vote, carrying the AI OVERWATCH, Chip Security, "
        "and MATCH Acts, the BLADE Act, higher penalties, and remote access rules; the House passed it on December 21 by "
        "331 to 0. Step 3, chips and cloud access: licenses for covered chips to entities in or owned from countries "
        "of concern, denial for the top chips, at a total processing performance of 21,000 or more, and licensing of "
        "cloud access within 60 days; the parent company decides. Step 4, tools and penalties: MATCH covers immersion "
        "DUV lithography, etching, and packaging, licenses servicing, and gives Commerce 150 days; the civil penalty "
        "rises from 300,000 to 1.2 million dollars, with a 10-year limitations period, and allies are asked to match. "
        "Step 5, verifying chips and models: the Chip Security Act uses audits, attestations, and software checks and "
        "requires no kill switch, and the BLADE Act lists model extraction attackers and account networks. Step 6, next "
        "steps: both chambers have passed the same text and it awaits the President, who said on December 24 that he would "
        "sign it, China vows countermeasures if it is enacted, and toolmakers such as ASML and Tokyo Electron are "
        "exposed; the status is as of December 25, 2026."),
    "bk_export_controls": (
        "Six numbered cards. Step 1, what passed: S.6088 passed the Senate on December 20 and the House on December 21, "
        "2026, covering chips, cloud access, chipmaking tools, model extraction, and penalties; as of December 25 it "
        "awaited the President's signature. Step 2, models can vanish: on June 12, 2026 an export "
        "control directive made Anthropic disable Fable 5 and Mythos 5 for all customers until the controls were "
        "lifted, so plan a fallback model. Step 3, cloud access is export: the bill gives BIS 60 days after enactment to "
        "license access to covered chips by persons in or owned from countries of concern, so know each customer's "
        "ultimate parent. Step 4, extraction is listed: the BLADE Act creates a public list of model extraction "
        "attackers and fraudulent account networks, while a terms-of-service breach alone is excluded. Step 5, link the "
        "accounts: in the snippet 24 keys, each under the 500-request quota, share cards, address prefixes, and one "
        "prompt template and send 11,129 requests a day from week-old accounts. Step 6, keep evidence: log keys, cards, "
        "prefixes, and templates, review before blocking, and preserve records for any referral."),
}
CARDS = {
    "ch18_export_controls": [
        (BLUE, "document", "The trigger", ["Megaspeed and six affiliates", "on the Entity List (Nov 23);",
         "a diversion probe since 2024;", "Nvidia's CEO questioned at", "a Dec 3 Senate hearing",
         "*Allegations, not findings"]),
        (BLUE, "checklist", "S.6088 in Congress", ["Senate Dec 20, by unanimous", "consent; House Dec 21, 331-0",
         "Carries AI OVERWATCH, Chip", "Security, MATCH, BLADE,", "penalties, remote access rules",
         "*Both passed the same text"]),
        (RED, "server", "Chips and cloud access", ["Licenses for covered chips to", "entities in or owned from",
         "countries of concern; deny top", "chips (TPP 21,000 or more);", "cloud access licensed in 60 days",
         "*The parent company decides"]),
        (RED, "gear", "Tools and penalties", ["MATCH: immersion DUV, etch,", "packaging; servicing licensed;",
         "150 days to implement", "Civil penalty $300,000 to", "$1.2 million; 10-year limit",
         "*Allies asked to match"]),
        (GREEN, "key", "Verify chips and models", ["Chip Security: audits,", "attestations, software checks;",
         "no kill switch required", "BLADE: list model extraction", "attackers and account networks",
         "*Security work, not only law"]),
        (BLUE, "eye", "Watch the next steps", ["It awaits the President, who", "said Dec 24 he will sign",
         "China vows countermeasures", "if enacted; ASML and Tokyo", "Electron exposed",
         "*Status as of Dec 25, 2026"]),
    ],
    "bk_export_controls": [
        (BLUE, "document", "What passed", ["S.6088 passed the Senate", "Dec 20 and the House Dec 21",
         "Chips, cloud access, tools,", "model extraction, penalties", "", "*Unsigned as of Dec 25, 2026"]),
        (RED, "warning", "Models can vanish", ["June 12, 2026: an export", "control directive made",
         "Anthropic disable Fable 5 and", "Mythos 5 for all customers", "until the controls lifted",
         "*Plan a fallback model"]),
        (RED, "cloud", "Cloud access is export", ["BIS must license access to", "covered chips by persons in",
         "or owned from countries of", "concern, 60 days after", "enactment", "*Know the ultimate parent"]),
        (RED, "attacker", "Extraction is listed", ["BLADE: a public list of", "model extraction attackers",
         "and fraudulent account", "networks; a terms breach", "alone is excluded", "*Your API can be the source"]),
        (GREEN, "nodes", "Link the accounts", ["Snippet: 24 keys, each under", "the 500 quota, share cards,",
         "prefixes, one template:", "11,129 requests a day", "from week-old accounts",
         "*Per-key quotas are not enough"]),
        (GREEN, "shield", "Keep evidence", ["Log keys, cards, prefixes,", "and templates; review before",
         "you block; preserve records", "for any referral", "", "*Detection with due process"]),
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
