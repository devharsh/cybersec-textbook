import os
"""TLS 1.2, TLS 1.3, and TLS 1.3 with early data as three ladders, then three ways an enterprise can still inspect.
ch02 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch02_tls12_tls13": "TLS 1.2, TLS 1.3, and early data: what is readable, how long it takes, who can inspect",
    "bk_tls_visibility": "Four places to look at a Bedrock call, and what each one shows",
}


def ladder(p, x, title, sub, msgs, n, color, client="client"):
    """msgs: (direction, text, readable, y)"""
    p.zone(x, 52, 376, 338, title, color=color, fill="#ffffff", step=n)
    p.text(x + 188, 96, sub, 13, INK, "bold", step=n)
    p.icon("laptop", x + 44, 140, 50, step=n)
    p.icon("server", x + 332, 140, 50, step=n)
    p.badge(n, x + 354, 72, step=n, color=color)
    for d, t, readable, y in msgs:
        a, b = (x + 44, x + 332) if d == ">" else (x + 332, x + 44)
        c = RED if readable else GREEN
        p.arrow([(a, y), (b, y)], color=c, step=n, dash=readable)
        p.text(x + 188, y - 8, t, 12.5, INK, step=n)


def ch02(name):
    alt = ("Three message ladders between a client and a server, and three inspection designs below. Step 1, TLS 1.2 "
           "takes two round trips, and an eavesdropper can read the hello messages, the certificate, and the key "
           "exchange. Step 2, TLS 1.3 takes one round trip, and only the two hello messages with their key shares are "
           "readable; the certificate is encrypted. Step 3, a resumed TLS 1.3 connection sends early data with the "
           "first message, before the server answers, so an attacker can copy and replay it. Step 4, passive "
           "inspection with a server key that is kept for a bounded time and shared with the inspector. Step 5, "
           "passive inspection with session keys that an agent on the server exports. Step 6, active inspection, where "
           "a middlebox ends one connection and opens another.")
    p = Fig(1180, 660, LABELS[name], alt)
    ladder(p, 14, "TLS 1.2, new connection", "2 round trips before data",
           [(">", "ClientHello", True, 194), ("<", "ServerHello, Certificate, key exchange", True, 228),
            (">", "key exchange", True, 262), (">", "Finished", False, 296), ("<", "Finished", False, 330),
            (">", "data", False, 368)], 1, ORANGE)
    ladder(p, 402, "TLS 1.3, new connection", "1 round trip before data",
           [(">", "ClientHello, key share", True, 194), ("<", "ServerHello, key share", True, 228),
            ("<", "Certificate, signature, Finished", False, 262), (">", "Finished, data", False, 300)], 2, BLUE)
    ladder(p, 790, "TLS 1.3, resumed, early data", "0 round trips before data",
           [(">", "ClientHello, ticket", True, 194), (">", "early data", False, 228), ("<", "ServerHello", True, 262),
            ("<", "Finished", False, 296), (">", "Finished, more data", False, 330)], 3, PURPLE)
    p.text(590, 346, "Fresh keys on both sides: forward secret", 12.5, INK, "bold", step=2)
    p.text(978, 358, "Early data can be copied and sent again,", 12.5, RED, "bold", step=3)
    p.text(978, 376, "and it is not forward secret", 12.5, RED, "bold", step=3)
    p.text(590, 412, "Dashed red: an eavesdropper can read the message. Solid green: encrypted.", 13, INK, step=1)
    panel(p, 14, 432, 376, 212, "Passive: bounded-lifetime server key", GREEN, "#f1f8f1", 4)
    p.icon("key", 60, 520, 50, step=4)
    lines(p, 100, 494, ["The key manager gives one", "Diffie-Hellman key to the server", "and to the inspector, then rotates it"], 4)
    lines(p, 32, 584, ["Forward secrecy waits until every copy is gone", "*RFC 9846 now forbids the key reuse"], 4)
    panel(p, 402, 432, 376, 212, "Passive: exported session keys", GREEN, "#f1f8f1", 5)
    p.icon("server", 448, 520, 50, step=5)
    lines(p, 488, 494, ["An agent on the server sends", "each connection's keys", "to the inspector"], 5)
    lines(p, 420, 584, ["Keys stay fresh; the store of exported keys", "*becomes the secret to protect"], 5)
    panel(p, 790, 432, 376, 212, "Active: middlebox", RED, "#fdf3f2", 6)
    p.icon("firewall", 836, 520, 50, step=6)
    lines(p, 876, 494, ["Ends the client's connection,", "reads the plaintext, and opens", "a second one to the server"], 6)
    lines(p, 808, 584, ["Clients must trust its certificate authority", "*Breaks pinning and mutual TLS"], 6)
    p.save(OUT + name)


def bk(name):
    alt = ("A Lambda function on the left calls the Bedrock runtime endpoint on the right, with four numbered "
           "observation points. Step 1, an observer on the network path reads the server name, the addresses, sizes, "
           "and timing, and with TLS 1.2 also the certificate, but never the prompt. Step 2, AWS Network Firewall with "
           "TLS inspection ends the connection and opens another, so it reads the prompt, and the client must trust "
           "its certificate authority. Step 3, CloudTrail tlsDetails records the TLS version, the cipher suite, and "
           "the key exchange of the connection that reached AWS, not the prompt. Step 4, model invocation logging "
           "records the prompt and the response at the service, with no decryption on the network.")
    p = Fig(1180, 510, LABELS[name], alt)
    p.icon("code", 90, 118, 70, "Lambda function", "boto3 client", label_size=14)
    p.icon("chip", 1086, 118, 72, "Bedrock runtime", "endpoint", label_size=14)
    p.icon("eye", 350, 118, 60, "observer", "on the path", step=1, label_size=14)
    p.icon("firewall", 720, 118, 64, "Network Firewall", "TLS inspection", step=2, label_size=14)
    p.arrow([(130, 118), (314, 118)], color=BLUE, step=1)
    p.arrow([(386, 118), (682, 118)], color=BLUE, step=1, label="one TLS connection")
    p.arrow([(758, 118), (1044, 118)], color=RED, step=2, label="a second TLS connection")
    panel(p, 18, 214, 276, 278, "The network path", BLUE, "#f4f7fc", 1)
    lines(p, 34, 270, ["Reads the server name", "bedrock-runtime.us-east-1", ".amazonaws.com", "Addresses, sizes, timing",
                       "TLS 1.2: the certificate too", "TLS 1.3: certificate encrypted", "", "*Never the prompt"], 1, gap=24)
    panel(p, 308, 214, 276, 278, "Active inspection", RED, "#fdf3f2", 2)
    lines(p, 324, 270, ["Reads the prompt in transit", "Client must trust its CA:", "set AWS_CA_BUNDLE", "Resets connections that hide",
                        "the server name (ECH)", "AWS now sees the firewall's", "TLS settings, not yours", "*Reads everything it decrypts"], 2, gap=24)
    panel(p, 598, 214, 276, 278, "CloudTrail tlsDetails", PURPLE, "#f6f2fb", 3)
    lines(p, 614, 270, ["TLS version and cipher suite", "Key exchange", "Host name the client asked for", "",
                        "Finds clients that still use", "TLS 1.2 without a fresh", "key exchange", "*Settings, not content"], 3, gap=24)
    panel(p, 888, 214, 276, 278, "Model invocation logging", GREEN, "#f1f8f1", 4)
    lines(p, 904, 270, ["Prompt and response, written", "to CloudWatch Logs or S3", "No decryption on the network", "Off until you enable it",
                        "", "The log now holds the prompts:", "restrict and expire it", "*Content, from the service"], 4, gap=24)
    p.save(OUT + name)


if __name__ == "__main__":
    ch02("ch02_tls12_tls13"); bk("bk_tls_visibility"); print("ok")
