"""How a PC starts under legacy BIOS and under UEFI, how the two differ, and where firmware attacks land.
Cybersecurity book, Chapter 1 (ch01)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def lane(p, y, color, fill, title, boxes, step, note):
    p.rect(18, y, 1144, 132, fill, color, 2, rx=14, step=step)
    p.text(34, y + 24, title, 15, color, "bold", anchor="start", step=step)
    p.badge(step, 1142, y + 20, step=step, color=color)
    x, w, gap = 34, 206, 20
    for k, (ic, head, l1, l2) in enumerate(boxes):
        bx = x + k * (w + gap)
        p.rect(bx, y + 38, w, 82, "#ffffff", color, 1.4, rx=8, step=step)
        p.icon(ic, bx + 26, y + 70, 34, step=step)
        p.text(bx + 50, y + 60, head, 13, INK, "bold", anchor="start", step=step)
        p.text(bx + 50, y + 80, l1, 11.5, MUTED, anchor="start", step=step)
        p.text(bx + 50, y + 96, l2, 11.5, MUTED, anchor="start", step=step)
        if k < len(boxes) - 1:
            p.arrow([(bx + w + 2, y + 79), (bx + w + gap - 2, y + 79)], color=color, step=step, width=2)
    if note:
        p.text(1146, y + 114, note, 12, color, "bold", anchor="end", step=step)


def draw(name="ch01_bios_uefi"):
    p = Fig(1180, 610, "From power-on to the operating system: legacy BIOS and UEFI",
            "Step 1, legacy BIOS: after the power-on self-test, 16-bit real-mode firmware reads sector 0 of the disk, "
            "the Master Boot Record with 446 bytes of boot code, four partition entries, and the signature bytes 0x55 and 0xAA, and "
            "jumps to that code, which loads the operating system loader without any signature check. Step 2, UEFI: "
            "after the self-test, 32-bit or 64-bit firmware loads its drivers, the boot manager reads the boot order "
            "from firmware variables, and it loads an EFI application from the EFI System Partition on a GPT disk, "
            "which Secure Boot checks against the allowed and revoked lists before it runs. Step 3 compares the two "
            "on mode, disk limit, partitions, setup screen, and signature checking. Step 4 lists firmware attacks: "
            "BlackLotus, LogoFAIL, PKfail, and Bootkitty.")
    lane(p, 54, ORANGE, "#fff7ef", "Legacy BIOS", [
        ("chip", "Power-on self-test", "checks CPU, memory,", "and video"),
        ("memory", "BIOS, 16-bit", "real mode, 1 MiB", "address space"),
        ("database", "Read sector 0: MBR", "446 B code, 4 entries,", "signature 0x55 0xAA"),
        ("code", "Run the boot code", "it loads the OS loader;", "nothing is verified"),
        ("desktop", "Operating system", "Windows, Linux,", "or another OS")], 1, "")
    lane(p, 200, BLUE, "#eef5fc", "UEFI", [
        ("chip", "Power-on self-test", "checks CPU, memory,", "and video"),
        ("gear", "UEFI firmware", "32 or 64 bit, loads", "drivers, setup UI"),
        ("checklist", "Boot manager", "reads BootOrder and", "Boot#### variables"),
        ("shield", "Load an .efi file", "from the EFI System", "Partition; Secure Boot"),
        ("desktop", "Operating system", "loader checked against", "db and dbx first")], 2, "")
    # 3 comparison
    zy = 350
    p.rect(18, zy, 640, 240, "#ffffff", PURPLE, 2, rx=14, step=3)
    p.badge(3, 638, zy + 20, step=3, color=PURPLE)
    p.text(36, zy + 30, "How they differ", 15, PURPLE, "bold", anchor="start", step=3)
    rows = [("", "Legacy BIOS", "UEFI"),
            ("Processor mode", "16-bit real mode", "32-bit or 64-bit"),
            ("Partition table", "MBR, 4 primary entries", "GPT, 128 entries by default"),
            ("Largest boot disk", "2 TiB (2.2 TB)", "8 ZiB in principle"),
            ("Setup screen", "text, keyboard", "often graphical, vendor's choice"),
            ("Signature checks", "none", "Secure Boot: PK, KEK, db, dbx")]
    for k, (a, b, c) in enumerate(rows):
        y = zy + 62 + k * 30
        bold = "bold" if k == 0 else "normal"
        p.text(36, y, a, 12.5, INK, "bold", anchor="start", step=3)
        p.text(210, y, b, 12.5, ORANGE if k == 0 else INK, "bold" if k == 0 else bold, anchor="start", step=3)
        p.text(420, y, c, 12.5, BLUE if k == 0 else INK, "bold" if k == 0 else bold, anchor="start", step=3)
        if k < len(rows) - 1:
            p.raw(f'<line x1="36" y1="{y + 10}" x2="640" y2="{y + 10}" stroke="#d9e2ec" stroke-width="1"/>', step=3)
    # 4 attacks
    p.rect(676, zy, 486, 240, "#fdeeee", RED, 2, rx=14, step=4)
    p.badge(4, 1142, zy + 20, step=4, color=RED)
    p.text(694, zy + 30, "Firmware is code, and it gets attacked", 15, RED, "bold", anchor="start", step=4)
    attacks = [("bug", "BlackLotus (2023)", "bypassed Secure Boot on patched Windows 11"),
               ("warning", "LogoFAIL (2023)", "boot-logo image parsers in firmware"),
               ("key", "PKfail (2024)", "test Platform Key shipped on real devices"),
               ("attacker", "Bootkitty (2024)", "first UEFI bootkit aimed at Linux")]
    for k, (ic, head, sub) in enumerate(attacks):
        y = zy + 70 + k * 42
        p.icon(ic, 712, y, 30, step=4)
        p.text(736, y - 4, head, 13, INK, "bold", anchor="start", step=4)
        p.text(736, y + 13, sub, 12, MUTED, anchor="start", step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    draw()
    print("ok")
