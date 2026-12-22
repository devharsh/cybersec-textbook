import os
"""B62 figures for both books: data around the model (A), trust by position (B), AI operations (C), assurance (D). Six-card figures."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

NOT_DSPM = ["Red teaming tests behavior", "A WAF filters web requests", "SOAR automates response",
            "None of them finds and", "classifies stored data", "*Match the tool to the question"]


def data_around(name):
    cy = name.startswith("ch17")
    title = ("Data around the model: clean first, inferred traits, personalized prices, health data, and DSPM" if cy
             else "Data around a Bedrock application: clean first, inferences, prices, health data, and Macie")
    alt = ("Six numbered cards. Step 1, clean, then transform: remove duplicates, fix errors, and handle missing "
           "values before building features, and fit scalers on cleaned training rows; in the demo a scaler fitted "
           "on raw rows learns a mean age of 66.4 instead of 38.8. Step 2, inferred traits: a guess about a "
           "person's health is health data about that person under the GDPR, whether or not the guess is right. "
           "Step 3, personalized prices: a price set from postal code never sees the group, yet in the demo group "
           "B pays 8.6 percent more, so test by group, review the law, and monitor. Step 4, health data: PHI is "
           "identifiable health information held by covered entities and business associates; a consumer health "
           "app outside HIPAA may fall under the FTC Health Breach Notification Rule and state laws, and "
           "de-identified data is not PHI. ")
    if cy:
        alt += ("Step 5, data security posture management finds and classifies sensitive data in every store, "
                "including vector indexes and prompt logs, and ranks it by exposure. Step 6, red teaming tests "
                "behavior, a WAF filters web requests, and SOAR automates response, but none of them finds and "
                "classifies stored data.")
        five = ["Finds and classifies sensitive", "data in every store, incl.", "vector indexes, prompt logs",
                "Joins content with exposure:", "public bucket with SSNs first", "*Know where the data is"]
    else:
        alt += ("Step 5, Amazon Macie finds sensitive data in S3, such as knowledge base sources, exports, and "
                "prompt-log buckets; vector stores need their own checks, and public or widely shared findings "
                "come first. Step 6, red teaming tests behavior, a WAF filters web requests, and SOAR automates "
                "response, but none of them finds and classifies stored data.")
        five = ["Amazon Macie finds sensitive", "data in S3: KB sources,", "exports, prompt-log buckets",
                "Vector stores need own checks", "Fix public or wide first", "*Know where the data is"]
    p = Fig(1180, 610, title, alt)
    six(p, [BLUE, PURPLE, ORANGE, RED, GREEN, BLUE], ["database", "search", "money", "document", "shield",
                                                       "checklist"],
        ["Clean, then transform", "Inferred traits", "Personalized prices", "Health data and HIPAA",
         "DSPM" if cy else "Finding sensitive data", "What DSPM is not"],
        [["Remove duplicates, fix", "errors, handle missing values", "Then build features and fit",
          "scalers on clean training rows", "Raw fit: mean 66.4, not 38.8", "*Clean first, then transform"],
         ["A guess about health is", "health data about that person", "True or not, it is",
          "personal data (GDPR)", "Needs a lawful basis", "*Inferences are personal data"],
         ["Price set from postal code", "never sees the group, yet", "group B pays 8.6% more",
          "Test by group, legal review,", "monitor after launch", "*Proxies carry the group"],
         ["PHI: identifiable health info", "at covered entities and BAs", "Health app outside HIPAA:",
          "FTC rule, state laws may apply", "De-identified data: not PHI", "*Who holds it decides"],
         five, NOT_DSPM])
    p.save(OUT + name)


def trust_position(name):
    cy = name.startswith("ch17")
    title = ("Trust nothing by position: attention, assume breach, delegated scope, ABAC, and the NHI record" if cy
             else "Trust nothing by position around Bedrock: attention, assume breach, scoped agents, ABAC, NHI record")
    alt = ("Six numbered cards. Step 1, no privilege bit: self-attention mixes every token with every other, nothing "
           "in the architecture marks the developer's instruction as more authoritative than text from a web page, "
           "and a role tag is just more tokens; in the demo the developer instruction gets weight 0.28 and an "
           "injected instruction 0.27. Step 2, assume breach: being inside the network or written by an employee "
           "grants no trust, and internal documents can carry injected instructions, so retrieved text is data. "
           "Step 3, delegated and scoped: the agent acts for one user with a token scoped to the task, the tool "
           "layer checks every call in code, and irreversible actions wait for a person. ")
    if cy:
        alt += ("Step 4, attribute-based access control decides from subject, resource, action, and environment "
                "attributes; one policy replaces 120 roles in the demo, and the tags themselves must be governed. ")
        four = ["Subject, resource, action,", "environment attributes", "One policy instead of",
                "120 roles in the demo", "Tag changes need control", "*Attributes, not role sprawl"]
    else:
        alt += ("Step 4, attribute-based access control in IAM: a policy compares aws:PrincipalTag with "
                "aws:ResourceTag, Bedrock supports tags in policies, and tag changes need the same control as "
                "permission changes. ")
        four = ["IAM policy compares", "aws:PrincipalTag with", "aws:ResourceTag",
                "Bedrock supports ABAC", "Tag changes need control", "*Attributes, not role sprawl"]
    alt += ("Step 5, every non-human identity has a record with an owner, a purpose, its permissions, its "
            "credential, an expiry, and its last use; the demo flags a missing owner, a missing expiry, an expired "
            "identity still present, and identities unused for months. Step 6, review on a cycle, let expiry force "
            "a decision, offboard with the owner, and log who acted for whom.")
    p = Fig(1180, 610, title, alt)
    six(p, [PURPLE, RED, BLUE, GREEN, ORANGE, BLUE], ["nodes", "warning", "idcard", "key", "robot", "search"],
        ["No privilege bit", "Assume breach", "Delegated and scoped", "ABAC", "A record per NHI",
         "Review and retire"],
        [["Attention mixes all tokens", "by content; no field says", "which source is privileged",
          "Demo: 0.28 developer,", "0.27 injected line", "*Enforce outside the model"],
         ["Inside the network is not", "trusted (NIST SP 800-207)", "Internal docs and mail can",
          "carry injected instructions", "Retrieved text is data", "*Position grants nothing"],
         ["Agent acts for one user", "with a task-scoped token", "Tool layer checks each call",
          "in code; irreversible", "actions wait for a person", "*Authority comes from the user"],
         four,
         ["Owner, purpose, permissions,", "credential, expiry, last use", "Demo flags: no owner,",
          "no expiry, expired but", "present, unused for months", "*Every identity has an owner"],
         ["Access reviews on a cycle", "Expiry forces a decision", "Offboard with the owner",
          "(OWASP NHI1 and NHI7)", "Log who acted for whom", "*Retire what no one owns"]])
    p.save(OUT + name)


def ai_ops(name):
    cy = name.startswith("ch17")
    title = ("Running an AI service: logs worth keeping, change types, routing by category, and a staged return" if cy
             else "Running a Bedrock application: logs worth keeping, change types, routing, and a staged return")
    alt = ("Six numbered cards. Step 1, logging policy: keep every security-relevant event and every error, and "
           "sample routine traffic; in the demo errors-only logging kept 2 of 12 security events, a uniform 5 "
           "percent sample kept none, keeping everything stored 20,012 records, and the policy kept all 12 in 1,399 "
           "records. Step 2, change types: a standard change is pre-approved and follows a template, a normal "
           "change gets a risk assessment and approval, and an emergency change is expedited during an incident "
           "and reviewed after; a new retrieval source is a normal change because it changes what the model reads. "
           "Step 3, routing by category: data poisoning goes to data owners, ML engineers, and security, model "
           "extraction to the API platform, security, and legal, and prompt injection to application security and "
           "the agent owner; an unlabeled anomaly is classified before anyone is paged. Step 4, a circuit breaker "
           "opens after repeated failures, sends traffic to a safe fallback, and after a cooldown a half-open state "
           "lets a few trial requests through before closing. Step 5, return criteria agreed before the incident: "
           "regression tests, red-team results, and quality thresholds; in the demo one rebuilt model fails the "
           "red team and stays out. Step 6, staged return: shadow on mirrored traffic, then a small canary compared "
           "with a control, then a wider rollout.")
    one = (["Keep every security event", "and error; sample routine", "Demo: errors only kept 2/12,",
            "5% sample 0/12, policy 12/12", "in 1,399 of 20,012 records", "*Complete where it matters"] if cy else
           ["CloudTrail: config changes", "are management events", "Turn on data events for",
            "InvokeAgent and Retrieve", "Demo: 8 of 8 kept, 1,016 rows", "*Complete where it matters"])
    five_demo = "Demo: model B fails red team" if cy else "Demo: stops at shadow, 0.07"
    if not cy:
        alt = alt.replace("Step 1, logging policy: keep every security-relevant event and every error, and sample "
                          "routine traffic; in the demo errors-only logging kept 2 of 12 security events, a uniform 5 "
                          "percent sample kept none, keeping everything stored 20,012 records, and the policy kept all "
                          "12 in 1,399 records.",
                          "Step 1, logging policy: CloudTrail records Bedrock configuration changes as management "
                          "events, data events such as InvokeAgent and Retrieve must be turned on, and routine "
                          "traffic can be sampled; in the demo a uniform 5 percent sample kept none of 8 security "
                          "events, while the policy kept all 8 in 1,016 of 20,008 records.")
        alt = alt.replace("in the demo one rebuilt model fails the red team and stays out",
                          "in the demo the rebuilt application passes regression and the red team but stops at "
                          "shadow, with 7 percent disagreement against a 5 percent limit")
    p = Fig(1180, 610, title, alt)
    six(p, [BLUE, PURPLE, RED, ORANGE, GREEN, GREEN], ["logbook", "gear", "hub", "firewall", "checklist", "server"],
        ["A logging policy", "Change types", "Route by category", "Circuit breaker", "Return criteria",
         "Staged return"],
        [one,
         ["Standard: pre-approved", "template, low risk", "Normal: assess, then approve",
          "Emergency: fast, review after", "New retrieval source: normal", "*It changes what the model reads"],
         ["Poisoning: data owners,", "ML engineers, security", "Extraction: API platform,",
          "security, legal", "Injection: app security, owner", "*The category picks the team"],
         ["Opens after failures and", "sends traffic to a fallback", "Half-open: a few trial",
          "requests after a cooldown", "Close only if they succeed", "*Fail safe, recover slowly"],
         ["Agreed before the incident:", "regression pass rate,", "red-team success limit,",
          "quality thresholds", five_demo, "*Decide the bar in calm"],
         ["Shadow on mirrored traffic,", "compared, never used", "Canary: small share vs",
          "a control, time-limited", "Then widen step by step", "*Earn the way back"]])
    p.save(OUT + name)


def assurance_holds(name):
    cy = name.startswith("ch17")
    title = ("Assurance that holds up: seeded cases, verification at load, a living threat model, resold access" if cy
             else "Assurance that holds up on Bedrock: seeded cases, load-time checks, threat models, resold keys")
    alt = ("Six numbered cards. Step 1, automation bias: people over-trust automated advice, and training or "
           "instructions alone do not prevent it. Step 2, seeded cases: mix known-wrong AI outputs into the review "
           "queue, as airport screening projects fictional threat images, track each reviewer's catch rate, and "
           "give feedback; in the demo both reviewers approve over 98 percent of items, but one caught 16 of 20 "
           "seeded errors and the other 7. Step 3, what does not measure vigilance: a prominent confidence score, "
           "which can raise acceptance when it is miscalibrated, a signature line, and switching the tool off at "
           "times. Step 4, verify at load time: a model file checked at the release gate can be swapped before it "
           "is loaded, so the serving process checks the digest or signature again when it loads the file; in the "
           "demo the swapped file fails at load. Step 5, a living threat model: new tools, data sources, and MCP "
           "servers add trust boundaries, so the model is revisited at each change, and tests complement it rather "
           "than replace it. Step 6, LLMjacking for resale: attackers sell stolen model access through reverse "
           "proxies, which shows as many clients, new models, new Regions, and token volume far above baseline on "
           "one key.")
    if not cy:
        alt = alt.replace("one caught 16 of 20 seeded errors and the other 7", "one caught 18 of 20 seeded errors "
                          "and the other 8")
        alt = alt.replace("token volume far above baseline on one key.", "token volume far above baseline on one "
                          "key; in the demo one key has 187 source addresses and 41 user agents.")
    demo2 = "Demo: catches 16/20 vs 7/20" if cy else "Demo: catches 18/20 vs 8/20"
    six6 = "new Regions, 38x tokens" if cy else "187 IPs, 41 agents, 1 key"
    p = Fig(1180, 610, title, alt)
    six(p, [PURPLE, GREEN, RED, BLUE, ORANGE, RED], ["user", "checklist", "cross", "lock", "document", "devil"],
        ["Automation bias", "Seeded known cases", "What does not measure", "Verify at load time",
         "A living threat model", "LLMjacking for resale"],
        [["People over-trust advice", "Experts too, and training", "or instructions alone", "do not prevent it",
          "(Parasuraman and Manzey)", "*Measure, do not assume"],
         ["Mix known-wrong outputs", "into the queue, as TIP does", "for airport X-ray screeners",
          demo2, "Feedback, then re-measure", "*Catch rates show vigilance"],
         ["A big confidence score:", "miscalibrated, raises", "acceptance (AAAI-26)", "A signature line",
          "Switching the tool off", "*None measures catching"],
         ["The gate checked the file;", "it can be swapped after", "Serving process checks the",
          "digest again on load", "Demo: swap caught at load", "*Check where it is used"],
         ["New tool, data source, or", "MCP server: new boundary", "Revisit at every change",
          "(continuous refinement)", "Tests complement, not replace", "*The model moves with the system"],
         ["Stolen keys sold through", "reverse proxies (Sysdig)", "Many clients, new models,",
          six6, "Revoke, cap spend, review", "*Profit drives the theft"]])
    p.save(OUT + name)


if __name__ == "__main__":
    for n in ("ch17_data_around", "bk_data_around"):
        data_around(n)
    for n in ("ch17_trust_position", "bk_trust_position"):
        trust_position(n)
    for n in ("ch17_ai_ops", "bk_ai_ops"):
        ai_ops(n)
    for n in ("ch17_assurance_holds", "bk_assurance_holds"):
        assurance_holds(n)
