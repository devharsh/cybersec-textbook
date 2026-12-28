"""Virtual machine, LXC container, Docker container, Kubernetes pod: whose kernel, which program runs it, and how far a break-in goes
(ch17); the same boxes on AWS, from a lab machine to AgentCore, and who patches the kernel (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch17_workloads": "Four boxes for an application: whose kernel, and who runs it",
          "bk_workloads": "The same boxes on AWS, and who patches the kernel"}
SHARED, OWN = "#fde3cf", "#d8efd9"


def ch17(name):
    alt = ("Seven numbered panels. Steps 1 to 4 show four boxes as stacks. Step 1, a virtual machine, where each application sits on a guest kernel of its own above a hypervisor. "
           "Step 2, LXC containers on Proxmox VE, where two whole Linux systems share the host kernel. Step 3, Docker containers, where two applications with their libraries share the host kernel. "
           "Step 4, Kubernetes pods, where two pods share the kernel of their node and other pods run on another node. Shared kernels are orange and own kernels are green. "
           "Step 5 names the programs that run the boxes. VirtualBox and VMware Workstation or Fusion run virtual machines on a laptop, VMware ESX runs them on a server, Proxmox VE runs virtual machines and LXC containers, "
           "Docker Engine runs containers on one machine, and Kubernetes runs pods on many. "
           "Step 6, root inside the box is another user on the host. It is root for Docker by default, user 100000 for an unprivileged LXC container on Proxmox VE, the same number for every such container, and a range of its own for a pod with hostUsers set to false. "
           "Step 7, they stack. A machine runs Proxmox VE, which runs virtual machines, which are the nodes of a Kubernetes cluster, which runs pods.")
    p = Fig(1180, 850, LABELS[name], alt)
    p.rect(20, 40, 18, 14, OWN, GREEN, 1.5, rx=3)
    p.text(46, 52, "own kernel", 13, INK, anchor="start")
    p.rect(140, 40, 18, 14, SHARED, ORANGE, 1.5, rx=3)
    p.text(166, 52, "shared kernel", 13, INK, anchor="start")

    def stack(n, title, color, fill, cols, wide):
        x = 14 + (n - 1) * 291
        panel(p, x, 66, 279, 296, title, color, fill, n)
        for k, col in enumerate(cols):
            for (y, h, a, b, kind) in col:
                fillc, line = {"own": (OWN, GREEN), "shared": (SHARED, ORANGE), "app": ("#ffffff", color)}[kind]
                cx = x + 14 + k * 130
                p.rect(cx, y, 122, h, fillc, line, 1.5, rx=6, step=n)
                p.text(cx + 61, y + (h / 2 + 5 if not b else h / 2 - 3), a, 13.5, INK, "bold", step=n)
                if b:
                    p.text(cx + 61, y + h / 2 + 15, b, 12.5, INK, step=n)
        for (y, h, a, b, kind) in wide:
            fillc, line = {"shared": (SHARED, ORANGE), "own": (OWN, GREEN), "hw": ("#eceff3", "#7b8794")}[kind]
            p.rect(x + 14, y, 252, h, fillc, line, 1.5, rx=6, step=n)
            p.text(x + 140, y + (h / 2 + 5 if not b else h / 2 - 3), a, 13.5, INK, "bold", step=n)
            if b:
                p.text(x + 140, y + h / 2 + 15, b, 12.5, INK, step=n)

    stack(1, "Virtual machine", BLUE, "#f4f7fc",
          [[(110, 46, "App", "", "app"), (162, 62, "Guest kernel", "Windows", "own")], [(110, 46, "App", "", "app"), (162, 62, "Guest kernel", "Linux", "own")]],
          [(232, 56, "Hypervisor", "VirtualBox, VMware, Proxmox VE", "hw"), (296, 50, "Machine", "", "hw")])
    stack(2, "LXC container", GREEN, "#f1f8f1",
          [[(110, 114, "Whole system", "users, services", "app")], [(110, 114, "Whole system", "users, services", "app")]],
          [(232, 56, "Host kernel", "Proxmox VE", "shared"), (296, 50, "Machine", "", "hw")])
    stack(3, "Docker container", PURPLE, "#f7f4fb",
          [[(110, 114, "One app", "and its libraries", "app")], [(110, 114, "One app", "and its libraries", "app")]],
          [(232, 56, "Host kernel", "any Linux host", "shared"), (296, 50, "Machine or VM", "", "hw")])
    stack(4, "Kubernetes pod", ORANGE, "#fdf6ec",
          [[(110, 53, "Pod", "", "app"), (171, 53, "Pod", "", "app"), (232, 56, "Node kernel", "node 1", "shared"), (296, 50, "VM", "", "app")],
           [(110, 53, "Pod", "", "app"), (171, 53, "Pod", "", "app"), (232, 56, "Node kernel", "node 2", "shared"), (296, 50, "VM", "", "app")]], [])

    panel(p, 14, 376, 570, 296, "Who runs the boxes", BLUE, "#f4f7fc", 5)
    for k, (ic, a, b) in enumerate((("laptop", "VirtualBox, VMware Workstation or Fusion", "virtual machines on your own computer"),
                                    ("server", "VMware ESX", "virtual machines on a server"),
                                    ("rack", "Proxmox VE", "virtual machines and LXC containers on a server"),
                                    ("gear", "Docker Engine", "application containers on one machine"),
                                    ("nodes", "Kubernetes", "pods on many machines, moved when one fails"))):
        y = 432 + k * 50
        p.icon(ic, 52, y, 38, step=5)
        p.text(86, y - 3, a, 14.5, INK, "bold", anchor="start", step=5)
        p.text(86, y + 16, b, 13.5, INK, anchor="start", step=5)

    panel(p, 598, 376, 568, 296, "Root inside the box is which user of the host?", RED, "#fdf3f3", 6)
    for k, (a, b, c, ic) in enumerate((("Docker, by default", "root", "once outside, it can write every file", "warning"),
                                       ("LXC on Proxmox VE, unprivileged", "user 100000", "the same user for every such container", "group"),
                                       ("Pod with hostUsers: false", "a range of its own", "no other pod on the node has it", "user"),
                                       ("Virtual machine", "nobody", "root of its own guest only", "shield"))):
        y = 440 + k * 60
        p.icon(ic, 636, y, 40, step=6)
        p.text(672, y - 4, a, 14.5, INK, "bold", anchor="start", step=6)
        p.text(672, y + 16, c, 13.5, INK, anchor="start", step=6)
        p.text(1146, y - 4, b, 14.5, RED, "bold", anchor="end", step=6)

    panel(p, 14, 686, 1152, 150, "They stack, so you rarely choose only one", PURPLE, "#f7f4fb", 7)
    for k, (ic, a, b) in enumerate((("server", "One machine", "the hardware"), ("rack", "Proxmox VE", "or VMware ESX"), ("desktop", "Virtual machines", "each one is a node"),
                                    ("nodes", "Kubernetes", "joins the nodes"), ("gear", "Pods", "hold the containers"))):
        x = 110 + k * 240
        p.icon(ic, x, 754, 52, a, b, step=7, label_size=14)
        if k:
            p.arrow([(x - 200, 754), (x - 40, 754)], step=7)
    p.save(OUT + name)


def bk(name):
    alt = ("Five numbered parts. Step 1, build a container image with Docker on your computer, for arm64, with a server on port 8080. Step 2, try it in a lab virtual machine on VirtualBox, VMware, or Proxmox VE. "
           "Step 3, push the image to Amazon ECR. Step 4, AgentCore Runtime runs it, by default with a microVM for each session. "
           "Step 5, a table of the box you know, its place on AWS, and who patches the kernel. A virtual machine becomes an EC2 instance, and you patch the guest. "
           "An LXC container has no service of its own, so use a small EC2 instance, and you patch it. A Docker container on one host becomes an ECS task on Fargate or a Lambda function, and AWS patches. "
           "Kubernetes becomes Amazon EKS, where you roll out patched nodes, or AWS does in Auto Mode. An agent goes to AgentCore Runtime, where a session gets a microVM, or an EC2 instance of its own when it needs a GPU or x86-64, and AWS manages both.")
    p = Fig(1180, 640, LABELS[name], alt)
    steps = (("laptop", "Build with Docker", "arm64 image, port 8080", BLUE), ("desktop", "Try it in a lab VM", "VirtualBox, VMware, Proxmox", GREEN),
             ("database", "Push to Amazon ECR", "the image, not the VM", ORANGE), ("robot", "AgentCore Runtime", "a microVM for each session", PURPLE))
    for k, (ic, a, b, c) in enumerate(steps):
        x = 14 + k * 293
        panel(p, x, 48, 273, 190, "", c, "#ffffff", k + 1)
        p.icon(ic, x + 136, 124, 72, a, b, step=k + 1, label_size=15)
        if k:
            p.arrow([(x - 19, 124), (x - 1, 124)], step=k + 1)
    panel(p, 14, 254, 1152, 372, "The box you know, its place on AWS, and who patches the kernel", BLUE, "#f4f7fc", 5)
    for x, t in ((96, "In your lab"), (366, "On AWS"), (800, "Who patches the kernel")):
        p.text(x, 302, t, 14, INK, "bold", anchor="start", step=5)
    for k, (ic, a, b, d, c) in enumerate((
            ("desktop", "Virtual machine", "EC2 instance", "You, the guest system", BLUE),
            ("rack", "LXC container", "No service of its own; a small EC2 instance", "You, the guest system", GREEN),
            ("gear", "Docker container", "ECS task on Fargate, or a Lambda function", "AWS", ORANGE),
            ("nodes", "Kubernetes cluster", "Amazon EKS", "You roll out new nodes; AWS in Auto Mode", RED),
            ("robot", "Agent in a container", "AgentCore Runtime, a microVM or an instance", "AWS", PURPLE))):
        y = 312 + k * 61
        p.rect(28, y, 1124, 54, "#ffffff", c, 1.5, rx=8, step=5)
        p.icon(ic, 60, y + 27, 36, step=5)
        p.text(96, y + 32, a, 14.5, c, "bold", anchor="start", step=5)
        p.text(366, y + 32, b, 14, INK, anchor="start", step=5)
        p.text(800, y + 32, d, 14, INK, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    ch17("ch17_workloads")
    bk("bk_workloads")
