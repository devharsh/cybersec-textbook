import os
"""What an agent can reach and what confines it: an AI exposure register and enforced write limits.
One figure for the textbook, one for the Bedrock book. Results come from the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch17_agent_reach": "What an agent can reach, and what confines it: the AI exposure register and enforced limits",
          "bk_agent_reach": "Confining an AgentCore Code Interpreter session: network mode, execution role, planted calls"}
DESC = {
    "ch17_agent_reach": (
        "Six numbered cards. Step 1, the AI exposure register, whose rows are the AI assets that extend a model's reach, "
        "agents, tools, MCP servers, data connectors, models, and knowledge bases. Step 2, links, not copies, as hosts, "
        "build systems, and identity stores stay in their own inventories while each AI row points to the identity it "
        "uses; in the demo one row has no identity link. Step 3, what a row reveals, as deploy-agent runs as svc-deploy "
        "with write access everywhere, so its reach is the whole build server. Step 4, injected writes, where text the "
        "agent read asks it to write the SSH authorized keys file and a cron file, two of four writes. Step 5, weak "
        "controls, as a prompt rule is overridden, a post-run diff sees the damage only afterward, a write-anywhere "
        "service account confines nothing, and a raw-string path check misses the traversal. Step 6, enforced "
        "confinement, where an operating system sandbox with normalized path checks blocks both writes whatever the "
        "model or the injection says, as Seatbelt and bubblewrap do for Claude Code."),
    "bk_agent_reach": (
        "Six numbered cards. Step 1, register the agent, with the Code Interpreter tool, its network mode, and its "
        "execution role in one row with links. Step 2, the network mode, Sandbox with access to Amazon S3 only, Public, or "
        "VPC with your own controls. Step 3, the execution role, which defines what AWS resources code in the session can "
        "reach whatever the model decides. Step 4, planted instructions, where an input file tells the code to overwrite "
        "the website and delete a backup. Step 5, a broad role with s3:* on every resource allows all four calls, "
        "including the two planted ones. Step 6, a narrow role that reads input and writes agent output denies the two "
        "planted calls."),
}
CARDS = {
    "ch17_agent_reach": [
        (BLUE, "document", "AI exposure register", ["Rows: agents, tools, MCP", "servers, data connectors,",
         "models, knowledge bases", "", "", "*AI assets that extend reach"]),
        (BLUE, "key", "Links, not copies", ["Hosts, build systems, and", "identity stores stay in their",
         "own inventories; each AI", "row points to its identity", "", "*Demo: one row has no link"]),
        (RED, "warning", "What a row reveals", ["deploy-agent runs as", "svc-deploy with write:*, so",
         "its reach is the whole", "build server", "", "*Reach follows the identity"]),
        (RED, "attacker", "Injected writes", ["Text the agent read asks for", "~/.ssh/authorized_keys and",
         "/etc/cron.d/update", "", "", "*Two of four writes"]),
        (BLUE, "eye", "Weak controls", ["Prompt rule: overridden;", "post-run diff: sees damage",
         "after; write-anywhere account:", "confines nothing", "", "*Raw-string checks fail too"]),
        (GREEN, "shield", "Enforced confinement", ["OS sandbox with normalized", "path checks blocks both",
         "writes, whatever the model", "or the injection says", "", "*Seatbelt, bubblewrap"]),
    ],
    "bk_agent_reach": [
        (BLUE, "document", "Register the agent", ["Code Interpreter tool, its", "network mode, and its",
         "execution role: one row", "with links", "", "*AI assets, linked identities"]),
        (BLUE, "server", "Network mode", ["Sandbox: Amazon S3 only;", "Public; or VPC with your",
         "own controls", "", "", "*Choose per interpreter"]),
        (BLUE, "key", "Execution role", ["Defines what AWS resources", "code in the session can",
         "reach, whatever the model", "decides", "", "*The real boundary"]),
        (RED, "attacker", "Planted instructions", ["An input file tells the", "code to overwrite the website",
         "and delete a backup", "", "", "*Indirect injection"]),
        (RED, "warning", "Broad role", ["s3:* on *: all four calls", "allowed, including the",
         "two planted ones", "", "", "*Confines nothing"]),
        (GREEN, "shield", "Narrow role", ["Read input/, write", "agent-output/: the two",
         "planted calls are denied", "", "", "*Deny by default"]),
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
