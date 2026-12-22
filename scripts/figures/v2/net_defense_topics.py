"""Chapter 11: RADIUS and TACACS+ paths, a lost phone, the planes of a software-defined network, and cluster quorum."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {
    "ch11_aaa_paths": "Two AAA protocols, two jobs: getting on the network and getting into the router",
    "ch11_lost_phone": "A lost phone: server-side steps work at once, device commands wait for the phone",
    "ch11_sdn_planes": "Software-defined networking: one controller decides, many switches carry it out",
    "ch11_cluster_quorum": "A cluster that survives failure: health checks, quorum, and fencing",
}


def aaa(name):
    alt = ("Two rows. Top row, RADIUS: step 1, a laptop asks a switch to join and the switch forwards the request to a RADIUS "
           "server over UDP 1812. Step 2, an observer on the path reads the user name and attributes, and only the password is "
           "hidden. Step 3, one reply accepts the user and assigns VLAN 20. Bottom row, TACACS+: step 4, an engineer signs in to a "
           "router, which asks a TACACS+ server over TCP 49. Step 5, the whole body is obscured and only the header is readable. "
           "Step 6, the server allows a show command, denies a configure command, and logs both.")
    p = Fig(1180, 640, LABELS[name], alt)
    p.zone(14, 48, 1152, 276, "RADIUS: access to the network", BLUE, "#f4f7fc")
    p.icon("laptop", 100, 160, 84, "staff laptop", "wants to join", step=1)
    p.icon("switch", 360, 160, 92, "switch or access point", "the RADIUS client", step=1)
    p.icon("server", 1056, 156, 88, "RADIUS server", "users and policy", step=1)
    p.arrow([(152, 160), (306, 160)], "EAP or password", BLUE, step=1)
    p.arrow([(416, 144), (1004, 144)], "request, UDP 1812", BLUE, step=1)
    p.badge(1, 200, 116, step=1)
    p.box(520, 218, 352, 88, "On the wire: user=nemo   port=Gi1/0/7\npassword=0dbe708d93d4...\nOnly the password is hidden", step=2, kind="note", size=13.5)
    p.icon("eye", 478, 262, 48, step=2); p.badge(2, 890, 232, step=2, color=ORANGE)
    p.arrow([(1004, 178), (416, 178)], "one reply: accept + VLAN 20", GREEN, step=3, label_dy=20); p.badge(3, 940, 200, step=3, color=GREEN)
    p.zone(14, 340, 1152, 286, "TACACS+: administration of the network devices", PURPLE, "#f7f3fb")
    p.icon("user-laptop", 100, 452, 84, "network engineer", "signs in by SSH", step=4)
    p.icon("router", 360, 452, 92, "router", "asks before each command", step=4)
    p.icon("server", 1056, 448, 88, "TACACS+ server", "rules for each command", step=4)
    p.arrow([(152, 452), (306, 452)], "sign-in", PURPLE, step=4)
    p.arrow([(416, 436), (1004, 436)], "three separate exchanges, TCP 49", PURPLE, step=4); p.badge(4, 200, 408, step=4, color=PURPLE)
    p.box(452, 474, 250, 72, "On the wire: header, then\ncf0ef500efc7e26c...\nThe whole body is obscured", step=5, kind="note", size=13.5); p.badge(5, 452, 474, step=5, color=ORANGE)
    p.box(722, 474, 250, 72, "show interfaces: allowed\nconfigure terminal: denied\nBoth are logged", step=6, kind="ok", size=13.5, style="normal"); p.badge(6, 722, 474, step=6, color=GREEN)
    p.text(590, 600, "Both hide data with MD5 and a shared secret. Run each one inside TLS: RADIUS on TCP 2083, TACACS+ on TCP 300.", 15, INK, "bold", step=6)
    p.save(OUT + name)


def phone(name):
    alt = ("Six numbered steps after a phone is lost. Step 1, the user reports it at once. Step 2, sessions and tokens are revoked at "
           "the identity provider, which works even if the phone is off. Step 3, lock and locate commands go to the phone. Step 4, the "
           "wipe depends on ownership: work data only on a personal phone, everything on a company phone. Step 5, the device "
           "certificate is revoked. Step 6, the result is recorded. A band at the bottom says a wipe needs the phone powered on and "
           "connected, so encryption and the passcode protect the data until it is confirmed.")
    p = Fig(1180, 610, LABELS[name], alt)
    p.zone(14, 48, 1152, 210, "On the server: works at once, even if the phone is off", GREEN, "#f1f8f1")
    p.icon("user", 110, 150, 74, "user reports", "day or night", step=1); p.badge(1, 160, 104, step=1, color=GREEN)
    p.icon("key", 420, 150, 70, "sessions revoked", "at the identity provider", step=2); p.badge(2, 470, 104, step=2, color=GREEN)
    p.icon("certificate", 740, 150, 70, "certificate revoked", "no Wi-Fi, no VPN", step=5); p.badge(5, 790, 104, step=5, color=GREEN)
    p.icon("logbook", 1040, 150, 70, "recorded", "what it held, what was confirmed", step=6); p.badge(6, 1090, 104, step=6, color=GREEN)
    p.arrow([(166, 150), (366, 150)], color=INK, step=2)
    p.zone(14, 274, 1152, 226, "On the phone: waits for power and a connection", ORANGE, "#fdf7ef")
    p.icon("phone", 420, 382, 84, "lock and locate", "remote command", step=3); p.badge(3, 480, 330, step=3, color=ORANGE)
    p.arrow([(420, 226), (420, 330)], color=INK, step=3)
    p.box(640, 312, 236, 72, "Personal phone (BYOD)\nwipe work data only", step=4, kind="ok", size=14)
    p.box(640, 402, 236, 72, "Company phone\nwipe everything", step=4, kind="danger", size=14)
    p.arrow([(470, 372), (632, 350)], color=INK, step=4); p.arrow([(470, 392), (632, 434)], color=INK, step=4)
    p.badge(4, 600, 392, step=4, color=ORANGE)
    lines(p, 900, 344, ["Personal photos stay", "", "", "", "The next owner finds nothing"], 4, size=13.5, gap=22)
    p.arrow([(740, 304), (740, 226)], color=INK, step=5)
    p.arrow([(796, 150), (986, 150)], color=INK, step=6)
    p.icon("lock", 60, 556, 50, step=6)
    p.text(96, 551, "A thief who removes the SIM card and stays off Wi-Fi never receives the wipe.", 15, INK, "bold", anchor="start", step=6)
    p.text(96, 574, "Until the wipe is confirmed, storage encryption and a passcode with a retry limit protect the data.", 14, INK, anchor="start", step=6)
    p.save(OUT + name)


def sdn(name):
    alt = ("Layers of a software-defined network. Step 1, applications at the top state what the network should do. Step 2, they call "
           "the northbound interface, a web API. Step 3, the controller holds the network map and turns requests into rules. Step 4, it "
           "sends rules over the southbound interface. Step 5, three switches in the forwarding plane match packets against the rules. "
           "Step 6, the management plane on the side configures everything. Red notes mark an attack on each layer: an application with "
           "too many rights, a stolen controller account, a rogue controller on a link without TLS, and a flood of unknown packets.")
    p = Fig(1180, 720, LABELS[name], alt)
    X, W = 14, 700
    p.zone(X, 48, W, 128, "Application plane", BLUE, "#f4f7fc", step=1); p.badge(1, X + W - 24, 70, step=1)
    for x, i, t in ((150, "shield", "quarantine app"), (364, "search", "monitoring app"), (578, "gear", "routing app")): p.icon(i, x, 112, 50, t, step=1, label_size=13.5)
    p.zone(X, 256, W, 140, "Control plane", PURPLE, "#f7f3fb", step=3); p.badge(3, X + W - 24, 278, step=3, color=PURPLE)
    p.icon("server", 364, 322, 74, "SDN controller", step=3, label_size=14)
    p.text(150, 330, "the map of\nthe network", 14, INK, step=3); p.text(580, 330, "turns intent\ninto rules", 14, INK, step=3)
    p.arrow([(364, 180), (364, 250)], "northbound interface: web API", BLUE, step=2, both=True, label_dx=14, label_anchor="start"); p.badge(2, 340, 215, step=2)
    p.zone(X, 480, W, 146, "Forwarding plane", GREEN, "#f1f8f1", step=5); p.badge(5, X + W - 24, 502, step=5, color=GREEN)
    for x in (150, 364, 578): p.icon("switch", x, 552, 74, "match, then act", step=5, label_size=13.5)
    p.arrow([(364, 400), (364, 474)], "southbound interface: OpenFlow, NETCONF", PURPLE, step=4, both=True, label_dx=14, label_anchor="start"); p.badge(4, 340, 437, step=4, color=PURPLE)
    p.zone(730, 48, 126, 578, "Management", MUTED, "#f5f6f8", step=6); p.badge(6, 793, 96, step=6, color=MUTED)
    p.icon("user-laptop", 793, 200, 66, "administrators", step=6, label_size=13)
    p.icon("logbook", 793, 356, 56, "logs", step=6, label_size=13); p.icon("gear", 793, 520, 56, "updates", step=6, label_size=13)
    A = ((62, "Application with too many rights", "Give each one only the calls it needs"),
         (266, "Stolen controller account", "Own network, MFA, patches, logs"),
         (398, "Rogue controller, link without TLS", "TLS with certificates on both ends"),
         (510, "Flood of unknown packets", "Rate limits, and a default rule that drops"))
    for y, a, b in A:
        p.box(874, y, 292, 96, "", kind="danger"); p.icon("devil", 902, y + 28, 30)
        p.text(924, y + 34, a, 13.5, RED, "bold", anchor="start"); p.icon("shield", 902, y + 68, 28); p.text(924, y + 73, b, 13, INK, anchor="start")
    p.text(590, 670, "Whoever controls the controller controls every switch at once: that is the strength of SDN and its largest risk.", 15.5, INK, "bold")
    p.save(OUT + name)


def quorum(name):
    alt = ("Two panels. Left, step 1: a load balancer checks three web servers, sends requests to two healthy ones, and skips one that "
           "returns errors. Right, steps 2 to 5: five cluster nodes are split by a broken link into three and two. The three hold three "
           "of five votes and keep the service. The two stop. The majority fences the two by cutting their power, and then takes the "
           "shared storage.")
    p = Fig(1180, 620, LABELS[name], alt)
    p.zone(14, 48, 400, 556, "Notice a failure: health checks", BLUE, "#f4f7fc", step=1)
    p.icon("group", 70, 320, 66, "users", step=1); p.icon("hub", 196, 320, 70, "load balancer", step=1, label_size=14); p.arrow([(108, 320), (154, 320)], color=INK, step=1)
    for y, ok, t in ((140, 1, "web 1"), (320, 0, "web 2"), (500, 1, "web 3")):
        p.icon("server", 344, y, 72, t, "page test passes" if ok else "ping works, page fails", step=1, label_size=14)
        p.arrow([(238, 320), (304, y)], color=GREEN if ok else RED, step=1, dash=not ok)
    p.icon("cross", 274, 300, 26, step=1); p.badge(1, 390, 70, step=1)
    p.zone(430, 48, 736, 556, "Agree on who is in charge: quorum and fencing", PURPLE, "#f7f3fb")
    p.rect(452, 92, 392, 190, "#e8f5e9", GREEN, 2, rx=12, step=3); p.rect(896, 92, 250, 190, "#fdecea", RED, 2, rx=12, step=4)
    for i, x in enumerate((512, 648, 784)): p.icon("server", x, 156, 74, f"node {i + 1}", step=2, label_size=14)
    for i, x in enumerate((960, 1082)): p.icon("server", x, 156, 74, f"node {i + 4}", step=2, label_size=14)
    p.icon("cross", 870, 156, 40, step=2); p.badge(2, 870, 206, step=2, color=ORANGE); p.text(870, 108, "link\ndown", 13, RED, "bold", step=2)
    p.text(648, 262, "3 of 5 votes: keeps the service", 16, GREEN, "bold", step=3); p.badge(3, 474, 114, step=3, color=GREEN)
    p.text(1021, 262, "2 of 5 votes: stops", 16, RED, "bold", step=4); p.badge(4, 1124, 114, step=4, color=RED)
    p.arrow([(780, 288), (1000, 410)], color=ORANGE, step=5); p.icon("lightning" if "lightning" in icons.ICONS else "warning", 1040, 420, 58, "power switch", "cuts nodes 4 and 5 off", step=5, label_size=14)
    p.badge(5, 890, 326, step=5, color=ORANGE); p.text(800, 384, "fence first", 14, ORANGE, "bold", step=5)
    p.arrow([(648, 288), (648, 396)], color=GREEN, step=5); p.icon("database", 648, 440, 78, "shared storage", "one owner at a time", step=5, label_size=14)
    p.text(520, 350, "then take the disk", 14, GREEN, "bold", step=5)
    p.text(798, 566, "Without a majority rule, both halves write to the same disk. That is split-brain.", 15, INK, "bold", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    aaa("ch11_aaa_paths"); phone("ch11_lost_phone"); sdn("ch11_sdn_planes"); quorum("ch11_cluster_quorum"); print("ok")
