import os
"""Error messages that leak (CWE-209, OWASP A10:2025) and the safe pattern: generic reply, reference ID, redacted log.
One figure for the textbook, one for the Bedrock book. Results come from the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch10_error_leak": "Error messages that leak (CWE-209): a debug handler, a safe handler, and a protected log",
          "bk_error_leak": "Errors from a Bedrock-backed API: what a raw exception reveals and what to return instead"}
DESC = {
    "ch10_error_leak": (
        "Six numbered cards. Step 1, an exception fires, as a malformed order ID breaks the query and the exception holds "
        "the SQL, a file path, and the customer's email. Step 2, the debug handler returns the traceback, leaking a stack "
        "trace, a file path, SQL text, and an email in a 500-character reply, which is CWE-209. Step 3, what attackers "
        "learn, schema, query shape, paths, framework versions, and personal data for the next step such as SQL injection. "
        "Step 4, the safe handler returns a generic message and a reference ID in 74 characters with no leaks and the same "
        "status code. Step 5, the protected log keeps full detail server side, keyed by the reference, with the email "
        "redacted. Step 6, the rules, handle exceptions where they occur, fail closed, turn debug mode off in production, "
        "and test with a scanner, as OWASP A10:2025 describes."),
    "bk_error_leak": (
        "Six numbered cards. Step 1, a Bedrock call fails with an AccessDeniedException from InvokeModel that names the "
        "role ARN, the account ID, and the model. Step 2, passing the raw message to the user puts the account ID, role "
        "name, model ID, and a customer email in the chat window, which is CWE-209. Step 3, the generic reply is a 503 with "
        "a reference ID and no internals. Step 4, the redacted log keeps the detail server side with the account ID and "
        "email replaced before writing. Step 5, agent tool errors returned to the model can reach the user in its reply, "
        "so sanitize them before the model sees them. Step 6, the rules, catch at the boundary, map to a status and a "
        "reference, log with redaction, and test the error paths, as OWASP A10:2025 describes."),
}
CARDS = {
    "ch10_error_leak": [
        (RED, "bug", "An exception fires", ["A malformed order ID breaks", "the query; the exception",
         "holds the SQL, a file path,", "and the customer's email", "", "*Detail exists either way"]),
        (RED, "warning", "Debug handler", ["Returns the traceback: stack", "trace, file path, SQL text,",
         "and an email in a", "500-character reply", "", "*CWE-209"]),
        (RED, "attacker", "What attackers learn", ["Schema, query shape, paths,", "framework versions, and",
         "personal data for the next", "step, such as SQL injection", "", "*Errors are reconnaissance"]),
        (BLUE, "document", "Safe handler", ["Generic message plus a", "reference ID: 74 characters,",
         "no leaks", "", "", "*Same status code"]),
        (BLUE, "server", "Protected log", ["Full detail stays server", "side, keyed by the reference,",
         "with the email redacted", "", "", "*Logs are data too"]),
        (GREEN, "shield", "Rules", ["Handle exceptions where they", "occur, fail closed, turn debug",
         "mode off in production, test", "with a scanner", "", "*OWASP A10:2025"]),
    ],
    "bk_error_leak": [
        (RED, "bug", "A Bedrock call fails", ["AccessDeniedException from", "InvokeModel names the role",
         "ARN, account ID, and model", "", "", "*botocore ClientError"]),
        (RED, "warning", "Raw message to the user", ["Account ID, role name, model", "ID, and a customer email",
         "reach the chat window", "", "", "*CWE-209"]),
        (BLUE, "document", "Generic reply", ["503 with a reference ID:", "The assistant is unavailable.",
         "", "", "", "*No internals"]),
        (BLUE, "server", "Redacted log", ["Detail kept server side;", "account ID and email",
         "replaced before writing", "", "", "*Logs are data too"]),
        (BLUE, "eye", "Agent tool errors", ["Tool exceptions returned to", "the model can reach the",
         "user in its reply", "", "", "*Sanitize before the model"]),
        (GREEN, "shield", "Rules", ["Catch at the boundary, map", "to a status and a reference,",
         "log with redaction, test the", "error paths", "", "*OWASP A10:2025"]),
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
