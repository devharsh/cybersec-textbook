# -*- coding: utf-8 -*-
"""Find acronyms a chapter uses without ever saying what they stand for.

The rule this enforces is a reader's rule, not a book's rule: a student who opens one chapter, and
has only that chapter in front of them, must be able to decode every acronym in it. So an acronym
passes if either

  * the chapter expands it at its first use, in the form `cross-site scripting (XSS)` or
    `XSS (cross-site scripting)`, or
  * Appendix B, the glossary, defines it.

Expanding it in chapter 9 does not help a reader who starts at chapter 15, which is why the check is
per chapter and why "expanded, but only after first use" is reported as its own, milder finding.

WHAT IS NOT AN ACRONYM
----------------------
Most of the work here is not matching, it is refusing to match. `acronyms.json` carries a
human-reviewed `literal` list of about 405 tokens that look like acronyms and are not: MITRE
technique IDs, OWASP category IDs, CPU registers and flags, hex byte values, PE signatures, file
extensions, exam codes, and terms that collide inside this corpus so badly that no automatic pass
can be trusted with them (ANSI is a standards body in one place and a Windows character encoding in
another; CFR is the Code of Federal Regulations in a compliance chapter and the name of a Java
decompiler in a reverse-engineering one). Nothing on that list is ever reported.

On top of the list, this scanner masks out the places where an acronym-shaped token is a piece of
machinery rather than a word: fenced and inline code, HTML tags and comments, URLs and link targets,
math, CVE and CWE and MITRE identifiers, and CVSS vector strings. A CVSS vector is the sharpest of
these. `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` reads as eight unexpanded acronyms and is in fact one
indivisible string that an exercise asks students to interpret; editing inside it destroys the
exercise.

Run:
    python3 scripts/check_acronyms.py                 # report
    python3 scripts/check_acronyms.py --json out.json # machine-readable
    python3 scripts/check_acronyms.py --unknown       # tokens in neither table, for adjudication
    python3 scripts/check_acronyms.py --chapter 10    # one chapter

The matching logic (initialisms, joining words, plurals, mixed case, and the acronyms that are not
derivable from their letters at all) is carried over from the lecture-deck scanner at
_audit/depth/check_acronyms.py so that the book and the decks are held to one standard.
"""
import argparse
import collections
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHAPTERS = os.path.join(ROOT, "chapters")
GLOSSARY = os.path.join(CHAPTERS, "appendix_b", "appendix_b.ipynb")

# The table is authoritative and human-reviewed. A copy lives beside this script so the book checks
# out and runs on its own; the deck tree is the upstream and wins if both are present.
TABLE_PATHS = [
    os.path.expanduser("~/Documents/Teaching/LAGCC/_audit/depth/acronyms.json"),
    os.path.join(HERE, "acronyms.json"),
]


# ---------------------------------------------------------------------------- acronym recognition

ALLCAPS = re.compile(r"\b([A-Z][A-Z0-9]{1,5})\b")
# Mixed-case acronyms are a whole class of term, not an edge case: SoD, IoT, DoS, DDoS, QoS, IPsec,
# mTLS, PaaS, SaaS, NoSQL. A token counts if it is short and carries more than one capital, which
# admits IPsec at five characters with two and excludes ordinary Titlecase words and long product
# names such as PowerShell and VirusTotal.
MIXED = re.compile(r"\b([A-Za-z][A-Za-z0-9]{1,7})\b")


def is_mixed_acronym(tok):
    caps = sum(c.isupper() for c in tok)
    if caps < 2 or tok.isupper() or tok.islower():
        return False
    return (len(tok) <= 6 and caps >= 2) or (len(tok) <= 8 and caps >= 3)


def is_acronym_shaped(tok):
    """True if the token looks like an acronym in its own right, all-caps or mixed.

    Used to tell a hyphenated proper name apart from an acronym glued to an ordinary word:
    the DSA in FN-DSA is acronym-shaped, the injection in SQL-injection is not.
    """
    core = tok.strip("'").rstrip("s") if tok[-1:] == "s" else tok.strip("'")
    if len(core) < 2:
        return False
    return (core.isupper() and any(c.isalpha() for c in core)) or is_mixed_acronym(core)


def singular(tok):
    """The singular of a plural acronym, or the token unchanged.

    ACLs, APIs, VLANs and TGTs are not separate terms from ACL, API, VLAN and TGT. Only a trailing
    lower-case s after a capital counts, so SaaS and DDoS are untouched.
    """
    if len(tok) > 2 and tok.endswith("s") and tok[-2].isupper():
        return tok[:-1]
    return tok


VERSIONED = re.compile(r"^([A-Za-z]{2,6})v\d+$")


def debase(tok):
    """ICMPv6 is ICMP, SNMPv1 is SNMP, CHAPv2 is CHAP. A version suffix is not a new acronym.

    Only the explicit `vN` form is stripped. A bare trailing digit is left alone, because FIDO2,
    PBKDF2, CCA1 and SHA256 are not versions of FIDO, PBKDF, CCA and SHA.
    """
    m = VERSIONED.match(tok)
    return m.group(1) if m else tok


def acronyms_in(text):
    out = list(ALLCAPS.findall(text))
    out += [t for t in MIXED.findall(text) if is_mixed_acronym(t)]
    return [debase(t) for t in out]


SKIP_WORDS = {"of", "the", "and", "with", "for", "in", "on", "to", "a", "an", "by", "at"}

# Assumed known at this level, or not really acronyms. Carried over unchanged from the deck scanner.
ALLOW = {
    "AES", "TLS", "SSL", "HTTP", "HTTPS", "SSH", "FTP", "DNS", "IP", "TCP", "UDP", "URL", "URI",
    "USB", "CPU", "GPU", "RAM", "ROM", "OS", "PDF", "HTML", "XML", "JSON", "CSV", "SQL", "API",
    "IT", "US", "EU", "UK", "PC", "VM", "VPN", "LAN", "WAN", "WIFI", "MAC", "COSC", "AM", "PM",
    "NIST", "ISO", "IEC", "IEEE", "RFC", "CVE", "CWE", "OWASP", "MITRE", "CISA", "FBI", "GDPR",
    "HIPAA", "PCI", "DSS", "SP", "FIPS", "ID", "OK", "NO", "IV", "XOR", "AND", "OR", "NOT",
    "I", "II", "III", "IV", "V", "VI", "Q", "A", "B", "C", "D", "E", "F", "G", "H", "K", "N",
    "RSA", "ECC", "SHA", "MD5", "HMAC", "PKI", "CA", "DES", "RC4", "CIA", "DAD", "AAA", "MFA",
    "TBD", "FAQ", "CEO", "CTO", "CISO", "HR", "QA", "DBA", "SLA", "RTO", "RPO",
    "ATT", "CK", "EC",
    "EB", "FF", "CD", "AB", "BE", "DE", "AD", "BC", "DA", "EF",
    "SY0", "CC", "MCQ",
    "HHS", "DHS", "NSA", "GAO", "FTC", "SEC",
    "AWS", "GCP", "IETF", "IANA", "ICANN", "W3C", "ACM", "USENIX",
    # Book-specific chrome and structure, confirmed by reading the surrounding text:
    "CH", "TOC", "ISBN", "DOI", "BY", "SA", "NC", "ND",         # licence and citation labels
    "AV", "AC", "PR", "UI", "S", "U", "H", "L", "M",            # CVSS vector metric letters
}
# Exercise and question numbers. The deck scanner stopped at Q9 because decks never have more than
# nine questions on a slide; the book's exercise sections run past twenty, and Q10 was the single
# most widely reported "acronym" in the first run, in nineteen chapters.
ALLOW |= {f"Q{i}" for i in range(1, 41)}
ALLOW |= {f"L{i}" for i in range(1, 21)}        # learning-objective labels
ALLOW |= {f"E{i}" for i in range(1, 21)}        # exercise labels
# OWASP Top 10 for LLM Applications category identifiers, the same class of token as A01 to A10.
ALLOW |= {f"LLM{i:02d}" for i in range(1, 11)}

# Tokens this book uses that the deck corpus never did, each read in context before being listed.
# The reason is kept next to the token because a bare list of exclusions rots: the next person needs
# to know whether a term is here because it is not an acronym, because it is a product name, or
# because it means two different things in two different chapters.
BOOK_LITERAL = {
    "POST": "an HTTP method name, not an acronym",
    "GET": "an HTTP method name, not an acronym",
    "PUT": "an HTTP method name, not an acronym",
    "PATCH": "an HTTP method name, not an acronym",
    "DELETE": "an HTTP method name, not an acronym",
    "ETag": "the HTTP entity tag header name, written as the header is spelled",
    "DNA": "the molecule, in DNA computing; not an acronym at this level",
    "RIP": "collides: the x86-64 instruction pointer register in Ch. 9, 15, 16; "
           "Routing Information Protocol in Appendix I, where it is already expanded",
    "XP": "collides: Windows XP, and the vendor name XP Cyber; a product name either way",
    "SEAL": "Microsoft SEAL, a library name; the owner does not publish an expansion",
    "HElib": "a library name",
    "HEAAN": "a library name",
    "PALISADE": "a library name",
    "VMware": "a company name",
    "NVMe": "a registered trademark of NVM Express, Inc.; the mark is the name",
    "BACnet": "an ASHRAE standard name, not an initialism of its own words",
    "YARA": "recursive and deliberately unexpanded by its author",
    "SANS": "the SANS Institute; the letters no longer stand for the original phrase",
    "GIAC": "a credential body name, expanded in Appendix C where credentials are listed",
    "STOC": "a conference name in a bibliography entry",
    "PODC": "a conference name in a bibliography entry",
    "TCC": "a conference name in a bibliography entry",
    "PKC": "a conference name in a bibliography entry",
    "LNCS": "a book-series name in a bibliography entry",
    "CCS": "a conference name in a bibliography entry",
    "BFV": "a scheme named for its authors (Brakerski, Fan, Vercauteren); not an initialism",
    "BGV": "a scheme named for its authors (Brakerski, Gentry, Vaikuntanathan)",
    "CKKS": "a scheme named for its authors (Cheon, Kim, Kim, Song)",
    "TFHE": "a library and scheme name",
    "CTXT": "a shorthand for ciphertext used inside notation, not an acronym",
    "PTXT": "a shorthand for plaintext used inside notation, not an acronym",
    "sID": "selective-identity, a notation subscript in a security-game name",
    "vCCA": "a security-notion name built on CCA, defined where it is used",
    "GOD": "guaranteed output delivery, a notation label in a protocol-property table",
    "iOS": "a product name",
    "WPA": "part of the WPA/WPA2/WPA3 family named in full in Appendix I",
    "WPA2": "part of the WPA/WPA2/WPA3 family named in full in Appendix I",
    "WPA3": "part of the WPA/WPA2/WPA3 family named in full in Appendix I",
    "FTPS": "a protocol name given in full in Appendix I",
    "SplitML": "the name of a published system, from its own paper's title",
    "SigML": "the name of a published system, from its own paper's title",
    "ApateDNS": "a tool name",
    "ASCII": "assumed known at this level, like AES and HTTP",
    "NICE": "expanded where it is taught, in Ch. 16; elsewhere it is the framework's proper name",
    # x86-64 registers, flags and instructions, read in the disassembly sections of Ch. 9 and 15.
    "RAX": "x86-64 register", "RBX": "x86-64 register", "RCX": "x86-64 register",
    "RDX": "x86-64 register", "RSI": "x86-64 register", "RDI": "x86-64 register",
    "RBP": "x86-64 register", "RSP": "x86-64 register", "RFLAGS": "x86-64 flags register",
    "CPUID": "an x86 instruction", "RDTSC": "an x86 instruction",
    # Units and quantities.
    "GiB": "a unit", "MiB": "a unit", "KiB": "a unit", "TiB": "a unit",
    "MHz": "a unit", "GHz": "a unit", "TBW": "a drive-endurance unit", "DWPD": "a drive-endurance unit",
    # Tool, library and product names.
    "GCC": "a compiler name", "JADX": "a tool name", "AFL": "a fuzzer name",
    "OpenFHE": "a library name", "IoTeX": "a platform name", "NTRU": "a cryptosystem name",
    "OpenPGP": "a standard's proper name", "BB84": "a protocol named for its authors and year",
    "BLS": "a signature scheme named for its authors (Boneh, Lynn, Shacham)",
    "FHEz": "a library name", "CTFd": "a platform name", "ZIP": "a file format, assumed known",
    "JPEG": "a file format, assumed known", "TRIM": "an ATA command name, not an initialism",
    "COW": "collides: copy-on-write, but every use here is inside the vulnerability name Dirty COW",
    # Publishers, conferences and series in bibliographies.
    "MDPI": "a publisher name", "NDSS": "a conference name", "USENIX": "a conference name",
    "IACR": "a society name", "ACSAC": "a conference name", "RAID": "collides: the storage scheme "
            "and the conference name; both appear, neither is expanded where it is used",
    # Structured labels: exam domains in Appendix C, RFC requirement numbers, Kerberos messages.
    "D1": "a certification domain label", "D2": "a certification domain label",
    "D3": "a certification domain label", "D4": "a certification domain label",
    "D5": "a certification domain label", "D6": "a certification domain label",
    "D7": "a certification domain label", "D8": "a certification domain label",
    "REQ": "collides: an RFC requirement number (REQ-1) and a Kerberos message (AS-REQ)",
    "REP": "a Kerberos message name (AS-REP, TGS-REP, AP-REP)",
    "NTUSER": "part of the file name NTUSER.DAT", "DAT": "a file extension",
    "UA": "only ever appears inside the product name OPC UA, expanded in Appendix I",
    "SAS": "Serial Attached SCSI, a storage bus; given in full in Appendix I",
    "SATA": "a storage bus name, given in full in Appendix I",
    "PCIe": "a bus name, given in full in Appendix I",
    "SMB1": "a version label for SMB", "SMB2": "a version label for SMB",
    "SMB3": "a version label for SMB",
    # Standards bodies and document series named inside a citation, like ISO, IEC and IEEE.
    "ASHRAE": "a standards body named in a standard's citation",
    "INCITS": "a standards body named in a standard's citation",
    "OASIS": "a standards body named in a standard's citation",
    "OCF": "a standards body named in a standard's citation",
    "T10": "an INCITS technical committee number",
    "ETSI": "a standards body named in a standard's citation",
    "ANSI": "collides in this corpus: the standards body and the Windows character encoding",
    "NSEC3": "a record-type version label for NSEC",
    "StartTLS": "a protocol command name, not an initialism",
    "STARTTLS": "a protocol command name, not an initialism",
    "INIT": "the SCTP association-setup chunk, a message name",
    "MS": "a Microsoft protocol document prefix, as in MS-SMB2 and MS-CHAPv2",
    # Chapter 2: schemes and curves named for their authors, notation inside a security game,
    # journal and conference names in the bibliography, and two English digrams.
    "BBS": "a signature scheme named for Boneh, Boyen and Shacham",
    "BLS12": "a pairing-friendly curve family name, as in BLS12-381",
    "BLISS": "a lattice signature scheme name",
    "CGGI": "a scheme named for Chillotti, Gama, Georgieva and Izabachene",
    "DM": "a scheme named for Ducas and Micciancio",
    "FourQ": "a curve name", "GLS254": "a curve name",
    "G1": "a group name in pairing notation", "G2": "a group name in pairing notation",
    "HintLWE": "a lattice problem name", "RLWE": "a lattice problem name, written Ring-LWE in prose",
    "KLM": "the airline, in the one-time pad courier story",
    "LMS": "a hash-based signature scheme name", "XMSS": "a hash-based signature scheme name",
    "M0": "notation for a chosen plaintext in a security game",
    "M1": "notation for a chosen plaintext in a security game",
    "PK": "notation for a public key in a security game",
    "SK": "notation for a secret key in a security game",
    "NI": "part of the instruction-set name AES-NI",
    "NSEC5": "a DNSSEC record-type name",
    "ROBOT": "the published name of an attack, used here as a name",
    "SHA256": "a hash function name", "SCN": "a conference name", "SIAM": "a journal name",
    "BLAKE3": "a hash function name; BLAKE is not an initialism, and the reviewed table already "
              "lists BLAKE2, which stands beside it in the same sentence",
    "TISSEC": "a journal name", "TAA": "part of the paper title k-TAA",
    "UCSD": "an institution name in a bibliography entry",
    "DEV": "the website name DEV Community, in a bibliography entry",
    "VENONA": "a project codename", "X3DH": "a protocol name",
    "ZigBee": "a brand name", "TH": "an English digram in frequency analysis",
    "ER": "an English digram in frequency analysis",
    # Chapter 17: OWASP LLM category IDs, AWS best-practice IDs, dataset, library and venue names.
    "BP04": "an AWS Well-Architected best-practice identifier",
    "REL11": "an AWS Well-Architected reliability-pillar identifier",
    "DBLP": "a bibliographic database name", "TCS": "a journal name in a bibliography entry",
    "CSCML": "a conference name", "MDPI": "a publisher name",
    "FALCON": "a signature scheme name", "SealPIR": "a system name",
    "PriSM": "a system name", "FedAV": "a system name",
    "QEMU": "a product name", "NAND": "a flash-memory type, from the logic gate",
    "NSL": "part of the dataset name NSL-KDD", "KDD": "part of the dataset name NSL-KDD",
    "HDFS": "a dataset and filesystem product name",
    "FV": "a homomorphic scheme named for Fan and Vercauteren",
    "RESTful": "an adjective formed from REST, widely used unexpanded",
    "CAM": "collides badly: computer-aided manufacturing in the reviewed table, cooperative "
           "awareness message in intelligent transport systems, and connected and automated "
           "mobility in EU policy; the book's one use is ambiguous and is left alone",
    # Chapter 15: tool, distribution, company and instruction-set names.
    "MSVC": "a compiler name", "LLVM": "a compiler project name; LLVM no longer stands for anything", "KDE": "a desktop and community name, no longer expanded", "GNOME": "a desktop project name, no longer expanded", "MATE": "a desktop name taken from the yerba mate plant", "FS1": "a host name in the Chapter 6 pivoting example", "L0": "the left half of a DES block before round 1", "R0": "the right half of a DES block before round 1", "DC1": "a host name in the Chapter 6 pivoting example", "ESX": "a VMware hypervisor product name", "VBScript": "a language name", "AIxCC": "a competition name",
    "ANAB": "an accreditation body name", "ES": "part of the product name OpenGL ES",
    "HC": "part of the cipher name HC-128", "MIPS": "an instruction-set architecture name",
    "MalAPI": "a website name", "NSO": "a company name", "OSED": "an OffSec certification code",
    "PEiD": "a tool name", "PEview": "a tool name", "PSExec": "a tool name",
    "R15": "an x86-64 register", "RunPE": "a technique name",
    "REMnux": "a Linux distribution name", "FlareVM": "a Windows tool collection name",
    "LM": "collides: LAN Manager in Ch. 9, and the product name LM Studio in Ch. 15",
    "PicoCTF": "a platform name",
    "NET": "from .NET, the Microsoft platform name, in Ch. 15 and Ch. 16; the reviewed deck table "
           "lists it as a literal for the same reason",
    # Chapter 3: hex groups inside an IPv6 address, a quiz distractor, a standard and tool name.
    "DFE1": "a hextet inside an example IPv6 address",
    "FEFB": "a hextet inside an example IPv6 address",
    "DALE": "a wrong-answer distractor in a review question",
    "XYZ": "a placeholder in a worked example", "RS": "part of the standard name RS-232",
    "SMAC": "a tool name", "XGS": "part of the standard name XGS-PON",
    "TXT": "a DNS record type, named for the text it carries; the row beside it names A, AAAA, MX "
           "and NS the same way, and Ch. 16 uses it for the same record (Ch. 3, Ch. 16)",
    # Chapter 9: tool names.
    "LinPEAS": "a tool name", "WinPEAS": "a tool name", "PEDA": "a tool name",
    "KLEE": "a tool name", "Z3": "a tool name", "DCSync": "a technique name",
    "EventID": "a Windows event log field name",
    # Chapter 19: citation machinery.
    "FR": "the Federal Register, in a citation such as 88 FR 51896",
    "CHI": "a conference name", "CCSC": "a conference name",
    "PAE": "a judge's initials inside a case docket number",
    "S1": "a journal supplement number, as in Global Policy 9(S1)",
    # Chapter 10: database and product names.
    "MariaDB": "a product name", "DynamoDB": "a product name", "HANA": "a product name",
    "HBase": "a product name", "InfluxDB": "a product name", "InnoDB": "a storage engine name",
    "MyISAM": "a storage engine name", "PostGIS": "an extension name", "RocksDB": "a product name",
    "SAP": "a company name", "RDS": "an Amazon service name", "WiredTiger": "a storage engine name",
    # Chapter 11 and 20: alert and advisory identifiers, product, company and malware names.
    "TA17": "a US-CERT alert identifier", "AA22": "a CISA advisory identifier",
    "MAR": "part of a CISA Malware Analysis Report document number",
    "IOS": "collides: Cisco IOS the router operating system, and Apple iOS; a product name either way",
    "TRISIS": "a malware name", "HatMan": "a malware name", "ESET": "a company name",
    "TRITON": "a malware name, the same malware as TRISIS and HatMan beside it",
    "NATO": "an organization name of the class already allowed above (FBI, NSA, DHS), and every use "
            "is inside the proper name of the NATO Cooperative Cyber Defence Centre of Excellence",
    "eduGAIN": "the name of the GEANT interfederation service, which its own site does not expand; "
               "it stands beside InCommon, which is a name too",
    "OMRON": "a company name", "ISA": "a standards body inside the designation ANSI/ISA-62443",
    # Chapter 13 and 16: tool, dataset, format and platform names, and quiz answer options.
    "AXIOM": "a product name", "SQLite": "a product name", "ALEAPP": "a tool name",
    "iLEAPP": "a tool name", "AVML": "a tool name", "LiME": "a tool name", "PECmd": "a tool name",
    "RunMRU": "a registry key name", "CTU": "part of the dataset name CTU-13",
    "ISDFS": "a conference name", "InC4": "a conference name",
    "CRUD": "a wrong-answer distractor in a review question",
    "ITAR": "a wrong-answer distractor in a review question",
    "CTFtime": "a website name", "rCTF": "a platform name", "FBCTF": "a platform name",
    "CeWL": "a tool name", "BMP": "an image format name", "PNG": "an image format name",
    "ROT": "part of the cipher name ROT13, from rotate", "ROT13": "a cipher name, from rotate",
    # Remaining chapters: product, lab-host, exam-code, author and citation-format names.
    "PRTG": "a product name", "SP2": "a Windows service-pack label",
    "WKS": "a lab host name, as in WKS-7", "TA": "a threat-cluster name prefix, as in TA505",
    "UNC": "a threat-cluster name prefix, as in UNC2452",
    "FOCA": "a tool name", "McGraw": "part of the publisher name McGraw-Hill",
    "JCSC": "a journal abbreviation in a citation",
    "CS0": "a CompTIA exam code", "P6": "a certification practice-area label",
    "CY0": "a CompTIA exam code, as in CY0-001", "SecAI": "part of the CompTIA credential name SecAI+",
    "AAISM": "advanced in AI security management, an ISACA credential, expanded in Appendix C",
    "APA": "a citation style name", "MLA": "a citation style name",
    "BibTeX": "a citation format name", "NVDA": "a screen reader product name",
    "FreeBSD": "an operating system name", "PowerPC": "a processor architecture name",
    # Chapter 17, Section 17.13, and Appendix C: company, product, model and organization names.
    "NVIDIA": "a company name", "JFrog": "a company name", "KPMG": "a company name", "BSOD": "part of a cited document title", "NLP": "part of a cited paper title", "NGC": "the name of NVIDIA's model catalog",
    "GPT": "a model family name, as in GPT-2, GPT-3, and GPT-4",
    "ISC2": "the certification body's name, formerly written (ISC)2",
    # Added after a full audit, November 2026; each read in context.
    "CRYPTO": "the IACR CRYPTO conference name in citations",
    "FSE": "the Fast Software Encryption workshop name in citations",
    "SAC": "the Selected Areas in Cryptography conference name in a citation",
    "WOOT": "the USENIX WOOT workshop name",
    "FF1": "an algorithm name (NIST SP 800-38G)",
    "FF3": "an algorithm name (NIST SP 800-38G)",
    "GHASH": "the name of the GCM hash function",
    "UMAC": "a MAC algorithm name (RFC 4418)",
    "VMAC": "a MAC algorithm name",
    "TMAC": "a MAC algorithm name",
    "XCBC": "a MAC algorithm name",
    "OMAC1": "a member of the OMAC family, named not expanded",
    "OMAC2": "a member of the OMAC family, named not expanded",
    "PMAC": "a MAC algorithm name, described in the same sentence",
    "LightMAC": "a MAC algorithm name (ISO/IEC 29192-6)",
    "OCB3": "a mode name (RFC 7253)",
    "CFB8": "the 8-bit-segment variant of CFB, named in the same sentence",
    "ZUC": "a stream cipher name (after Zu Chongzhi)",
    "SNOW": "the SNOW 3G stream cipher name",
    "ChaCha": "a stream cipher name",
    "XChaCha": "an extended-nonce ChaCha variant name",
    "NH": "a universal hash function name",
    "cSHAKE": "a NIST SP 800-185 function name",
    "wGCM": "a proposed mode name",
    "S2V": "a function name inside AES-SIV",
    "AEGIS": "an authenticated cipher name",
    "HCTR2": "a wide-block mode name",
    "FEA": "a Korean format-preserving encryption algorithm name in a cited title",
    "HS256": "a JSON Web Algorithms identifier",
    "PBES2": "a PKCS #5 scheme name in a table",
    "EIA1": "a 3GPP integrity algorithm identifier",
    "EIA2": "a 3GPP integrity algorithm identifier",
    "EIA3": "a 3GPP integrity algorithm identifier",
    "NIA1": "a 3GPP integrity algorithm identifier",
    "NIA2": "a 3GPP integrity algorithm identifier",
    "NIA3": "a 3GPP integrity algorithm identifier",
    "SZ42": "the Lorenz SZ42 machine name",
    "BDZGO": "an Enigma test output string, not a word",
    "NP": "the complexity class, as in P = NP",
    "FYI": "the RFC sub-series name in a citation",
    "GnuPG": "a product name",
    "NoLMHash": "a Windows policy name",
    "SYSKEY": "a Windows utility name",
    "KB": "the prefix of a Microsoft Knowledge Base article number",
    "McGrew": "a surname",
    "McKay": "a surname",
    "ALTEN": "a company name",
    "EMC": "a company name",
    "ETH": "part of the university name ETH Zurich",
    "GRUB": "the GNU GRUB boot loader name",
    "SKINIT": "an AMD instruction mnemonic",
    "S4": "an ACPI sleep state name (hibernation)",
    "MQTT": "the protocol's official name; OASIS no longer treats it as an acronym",
}
ALLOW |= set(BOOK_LITERAL)

# Some tokens are literal only where they appear. A venue abbreviation in a bibliography is not an
# acronym the chapter owes the reader, but the same letters elsewhere might be; scoping the exception
# to one file keeps a real finding in another file from being silently suppressed.
CHAPTER_LITERAL = {
    ("17_emerging", "NAACL"): "conference name, North American Chapter of the Association for Computational Linguistics, spelled out in reference 650",
    ("17_emerging", "LLMmap"): "name of a fingerprinting tool (Pasquini et al., USENIX Security 2025), not an acronym",
    ("17_emerging", "HuRef"): "name of a fingerprinting method, HUman-REadable Fingerprint, spelled out in reference 652",
    ("17_emerging", "CAISI"): "expanded in the success-rates subsection as Center for AI Standards and Innovation (CAISI); the initial-letter match cannot see the I inside AI",
    ("17_emerging", "WILDS"): "benchmark name (Koh et al., ICML 2021), written in capitals by its authors; not an acronym",
    ("17_emerging", "SI"): "collides: NIST SP 800-53 control identifiers SI-7, SI-7(1), SI-7(2) of the System and Information Integrity family, expanded in the prompt baseline subsection; super intelligence (SI) is expanded in the NIST publications paragraph",
    ("01_intro", "SL"): "part of the processor name Intel386 SL; elsewhere SL is a security level",
    ("13_forensics", "ACID"): "a wrong-answer distractor in a review question",
    ("13_forensics", "CRC"): "one of four algorithm names offered as answer options; expanding only "
                             "this one would signal the answer",
    ("appendix_e", "WLAN"): "inside the title of a cited paper",
    ("appendix_e", "MSRPC"): "inside the title of a cited note",
    ("appendix_e", "NIRMA"): "a university name in a citation",
    ("appendix_e", "CRAN"): "an R package repository name in a paper title",
    ("appendix_e", "MRAN"): "an R package repository name in a paper title",
    ("appendix_e", "PETA"): "a venue abbreviation in a citation",
    ("appendix_e", "SciSec"): "a venue abbreviation in a citation",
    ("appendix_e", "CCWC"): "a venue abbreviation in a citation",
    ("appendix_e", "IJARCS"): "a journal abbreviation in a citation",
    ("appendix_e", "IJCSC"): "a journal abbreviation in a citation",
    ("appendix_e", "IJEDR"): "a journal abbreviation in a citation",
    ("appendix_e", "IJSRD"): "a journal abbreviation in a citation",
    ("appendix_e", "IJTRD"): "a journal abbreviation in a citation",
    ("appendix_h", "INCoS"): "a venue abbreviation in a citation",
    ("appendix_h", "TIFS"): "a journal abbreviation in a citation",
    ("appendix_h", "USEC"): "a venue abbreviation in a citation",
    ("appendix_h", "DSpace"): "a repository platform name",
    ("appendix_h", "OSF"): "a repository platform name",
    ("appendix_h", "PubPub"): "a repository platform name",
    ("appendix_f", "APUE"): "the standard short title of a cited book",
    ("appendix_f", "MP3"): "an audio format name inside a tool name",
    ("appendix_f", "CRC32"): "a named checksum variant inside a notebook name",
    ("17_emerging", "E2025"): "part of the document number NIST AI 100-2 E2025",
    ("17_emerging", "ICLR"): "a venue abbreviation in a citation",
    ("17_emerging", "ICML"): "a venue abbreviation in a citation",
    ("17_emerging", "NeurIPS"): "a venue abbreviation in a citation",
    ("17_emerging", "PMLR"): "a proceedings series abbreviation in a citation",
    ("17_emerging", "FAT"): "the FAT* conference name in a citation",
    ("17_emerging", "PBC"): "part of a company name in a case caption",
    ("17_emerging", "VC"): "a judge's initials inside a case docket number",
    ("04_social_engineering", "KC"): "the letter code in the name Normalization Form KC",
    ("04_social_engineering", "KD"): "the letter code in the name Normalization Form KD",
    ("04_social_engineering", "E0000"): "part of the Unicode code point U+E0000",
    ("04_social_engineering", "E007F"): "part of the Unicode code point U+E007F",
    ("09_exploitation", "C11"): "the 2011 edition of the C standard, ISO/IEC 9899:2011",
    ("09_exploitation", "WG14"): "the name of the ISO/IEC working group for the C language",
    ("09_exploitation", "N1967"): "a WG14 document number",
    ("09_exploitation", "JTC"): "part of the committee name ISO/IEC JTC 1/SC 22 in a citation",
    ("09_exploitation", "OpenBSD"): "the name of an operating system",
    ("05_risk", "MSDN"): "the name of Microsoft's developer magazine in a citation",
    ("04_social_engineering", "UC"): "part of the name UC Davis Health",
    ("18_privacy_law", "ECLI"): "European Case Law Identifier, part of a court citation",
    ("18_privacy_law", "OJ"): "Official Journal of the European Union, part of a legal citation",
    ("04_social_engineering", "ASIS"): "the name of ASIS International, a security professional association",
    ("04_social_engineering", "FAA"): "part of a cited article title (Federal Aviation Administration)",
    ("04_social_engineering", "ING"): "company name (ING Bank), not an acronym in this text",
    ("04_social_engineering", "EPA430"): "part of an EPA report number (EPA430-R-00-002)",
    ("04_social_engineering", "FK"): "part of a fire suppression agent designation (FK-5-1-12)",
    ("04_social_engineering", "HFC"): "part of a fire suppression agent designation (HFC-227ea)",
    ("04_social_engineering", "KO"): "part of a cited article title (KOs, knocks out)",
    ("04_social_engineering", "GCS"): "part of a cited article title (Google Cloud Storage)",
    ("11_network_defense", "WC"): "part of an FCC docket number in a reference (Wireline Competition)",
    ("10_web_security", "B608"): "a Bandit rule ID, not an acronym",
    ("10_web_security", "ASP"): "part of the product name ASP.NET",
    ("10_web_security", "NemesIIS"): "a vulnerability name given by Searchlight Cyber (CVE-2026-142748)",
    ("10_web_security", "WinSxS"): "the folder name of the Windows component store, Windows Side-by-Side",
    ("10_web_security", "Q39"): "question number",
    ("10_web_security", "Q40"): "question number",
    ("10_web_security", "Q41"): "question number",
    ("11_network_defense", "Q46"): "question number",
    ("19_governance_culture", "CNN"): "news network name, not the neural network",
    ("17_emerging", "EDPS"): "case name EDPS v SRB, expanded in the same sentence as European Data Protection Supervisor v Single Resolution Board",
    ("19_governance_culture", "WUSA9"): "television station call sign",
    ("10_web_security", "JCS"): "part of a DOI in a reference (Journal of Computer Security)",
    ("10_web_security", "BEUSTQ"): "sqlmap's default technique string, one letter per technique, spelled out in 10.4",
    ("04_social_engineering", "RAT"): "part of a cited article title (remote access trojan)",
    ("04_social_engineering", "WGAL"): "call letters of a television station, cited as a source",
    ("17_emerging", "MAL"): "part of the OSV identifier MAL-2025-47604",
    ("17_emerging", "D3FEND"): "the name of MITRE's defensive knowledge graph in a citation",
    ("17_emerging", "RCE"): "part of a cited article title",
    ("17_emerging", "PLOS"): "the name of the journal PLOS ONE in a citation",
    ("17_emerging", "FN"): "part of the algorithm name FN-DSA; expanded as false negative in Section 17.13",
    ("appendix_c", "TAISE"): "credential name, written Trusted AI Safety Expert (TAISE) at first use; the AI inside it breaks the letter-by-letter match",
    ("appendix_c", "AAIA"): "credential name, written Advanced in AI Audit (AAIA) at first use; the AI inside it breaks the letter-by-letter match",
    ("appendix_c", "GAIPS"): "credential name, written GIAC AI Platform Security (GAIPS) at first use; the AI inside it breaks the letter-by-letter match",
    ("appendix_c", "PECB"): "name of the certification body, used as the organization's own name",
    ("appendix_c", "AIS247"): "SANS course code, introduced with its title AI Security Essentials for Business Leaders",
    ("appendix_c", "SEC595"): "SANS course code, introduced with its title in the GMLE row and in the SEC595 source",
    ("appendix_c", "SEC545"): "SANS course code for GenAI and LLM Application Security, the course behind GAIPS",
    ("appendix_c", "SEC598"): "SANS course code for the course behind GASAE",
    ("appendix_c", "SEC535"): "SANS course code, listed among the courses SANS and GIAC mapped to AI-focused certifications",
    ("appendix_c", "AAIR"): "credential name, written Advanced in AI Risk (AAIR) at first use; the AI inside it breaks the letter-by-letter match",
    ("19_governance_culture", "GAIPS"): "credential name in Q23, written GIAC AI Platform Security (GAIPS); the AI inside it breaks the letter-by-letter match",
    ("19_governance_culture", "H2"): "second half of a year, in a report title in a reference",
    ("19_governance_culture", "OPB"): "publisher name in a reference (Oregon Public Broadcasting)",
    ("appendix_c", "MCP"): "part of a Chapter 17 section title, MCP Tool Poisoning",
    ("17_emerging", "AML"): "the prefix of a MITRE ATLAS technique ID such as AML.T0024",
    ("17_emerging", "ML01"): "an OWASP Machine Learning Security Top 10 entry ID",
    ("17_emerging", "ML02"): "an OWASP Machine Learning Security Top 10 entry ID",
    ("17_emerging", "ML05"): "an OWASP Machine Learning Security Top 10 entry ID",
    ("17_emerging", "ML06"): "an OWASP Machine Learning Security Top 10 entry ID",
    ("17_emerging", "ML10"): "an OWASP Machine Learning Security Top 10 entry ID",
    ("17_emerging", "CVEAI"): "expanded at first use as CVE Artificial Intelligence Working Group; CVE is itself an acronym",
    ("17_emerging", "ChatGPT"): "a product name",
    ("17_emerging", "CVPR"): "a venue abbreviation in a citation",
    ("17_emerging", "CVF"): "a venue abbreviation in a citation",
    ("17_emerging", "EuroS"): "part of the venue abbreviation EuroS&P in a citation",
    ("17_emerging", "ASIA"): "part of the venue abbreviation ASIA CCS in a citation",
    ("17_emerging", "GraphRAG"): "the name of a retrieval technique and an Amazon Bedrock feature",
    ("17_emerging", "OWL"): "expanded as Web Ontology Language; the W3C abbreviation does not follow the word order",
    ("17_emerging", "SPARQL"): "a recursive acronym, expanded as SPARQL Protocol and RDF Query Language",
    ("17_emerging", "MYCIN"): "the name of a 1970s expert system, not an acronym",
    ("17_emerging", "Q41"): "a review question number",
    ("17_emerging", "Q42"): "a review question number",
    ("17_emerging", "Q43"): "a review question number",
    ("17_emerging", "Q44"): "a review question number",
    ("17_emerging", "Q45"): "a review question number",
    ("17_emerging", "Q46"): "a review question number",
    ("17_emerging", "Q400"): "a review question number",
    ("17_emerging", "Q401"): "a review question number",
    ("17_emerging", "Q402"): "a review question number",
    ("17_emerging", "Q403"): "a review question number",
    ("17_emerging", "Q404"): "a review question number",
    ("17_emerging", "Q405"): "a review question number",
    ("17_emerging", "Q406"): "a review question number",
    ("17_emerging", "Q407"): "a review question number",
    ("17_emerging", "Q408"): "a review question number",
    ("17_emerging", "Q409"): "a review question number",
    ("17_emerging", "Q410"): "a review question number",
    ("17_emerging", "Q411"): "a review question number",
    ("17_emerging", "Q412"): "a review question number",
    ("17_emerging", "Q413"): "a review question number",
    ("17_emerging", "Q414"): "a review question number",
    ("17_emerging", "Q415"): "a review question number",
    ("17_emerging", "Q416"): "a review question number",
    ("17_emerging", "Q417"): "a review question number",
    ("17_emerging", "Q418"): "a review question number",
    ("17_emerging", "Q419"): "a review question number",
    ("17_emerging", "Q420"): "a review question number",
    ("17_emerging", "Q421"): "a review question number",
    ("17_emerging", "Q422"): "a review question number",
    ("17_emerging", "Q423"): "a review question number",
    ("17_emerging", "Q424"): "a review question number",
    ("17_emerging", "Q425"): "a review question number",
    ("17_emerging", "Q426"): "a review question number",
    ("02_cryptography", "HACL"): "part of the library name HACL*, the High-Assurance Cryptographic Library",
    ("02_cryptography", "HACLxN"): "the title of a cited paper on the HACL* library",
    ("02_cryptography", "CryptHOL"): "the name of an Isabelle/HOL framework",
    ("02_cryptography", "LNSym"): "the name of a Lean symbolic simulator",
    ("02_cryptography", "ArkLib"): "the name of a Lean library",
    ("02_cryptography", "VCVio"): "the name of a Lean library",
    ("02_cryptography", "CADE"): "the Conference on Automated Deduction, in a citation",
    ("02_cryptography", "CSAIL"): "the MIT Computer Science and Artificial Intelligence Laboratory, in a citation",
    ("02_cryptography", "PLDI"): "the Programming Language Design and Implementation conference, in a citation",
    ("02_cryptography", "Q115"): "a review question number",
    ("02_cryptography", "Q116"): "a review question number",
    ("02_cryptography", "Q117"): "a review question number",
    ("02_cryptography", "Q118"): "a review question number",
    ("02_cryptography", "Q119"): "a review question number",
    ("02_cryptography", "Q120"): "a review question number",
    ("02_cryptography", "Q121"): "a review question number",
    ("02_cryptography", "Q122"): "a review question number",
    ("02_cryptography", "Q123"): "a review question number",
    ("02_cryptography", "Q124"): "a review question number",
    ("02_cryptography", "Q125"): "a review question number",
    ("02_cryptography", "Q126"): "a review question number",
    ("02_cryptography", "Q127"): "a review question number",
    ("02_cryptography", "Q128"): "a review question number",
    ("02_cryptography", "Q129"): "a review question number",
    ("02_cryptography", "Q130"): "a review question number",
    ("02_cryptography", "Q131"): "a review question number",
    ("02_cryptography", "Q132"): "a review question number",
    ("02_cryptography", "Q133"): "a review question number",
    ("02_cryptography", "Q134"): "a review question number",
    ("02_cryptography", "Q135"): "a review question number",
    ("02_cryptography", "Q136"): "a review question number",
    ("02_cryptography", "Q137"): "a review question number",
    ("02_cryptography", "SDH"): "part of q-SDH, expanded in place as q-strong Diffie-Hellman",
    ("02_cryptography", "HAWK"): "name of a NIST signature candidate, not an acronym in the text",
    ("02_cryptography", "ICICS"): "conference name in a citation",
    ("02_cryptography", "PQCrypto"): "conference name in a citation",
    ("02_cryptography", "SQISign"): "spelling in the title of a cited paper",
    ("02_cryptography", "PRF-ODH"): "name of an assumption in a cited title",
    ("17_emerging", "Q427"): "a review question number",
    ("17_emerging", "Q428"): "a review question number",
    ("17_emerging", "Q429"): "a review question number",
    ("17_emerging", "Q430"): "a review question number",
    ("17_emerging", "Q431"): "a review question number",
    ("17_emerging", "Q432"): "a review question number",
    ("17_emerging", "Q433"): "a review question number",
    ("17_emerging", "Q434"): "a review question number",
    ("17_emerging", "Q435"): "a review question number",
    ("17_emerging", "Q436"): "a review question number",
    ("17_emerging", "TracIn"): "the name of an influence estimator (Pruthi and colleagues), not an acronym",
    ("17_emerging", "Q437"): "a review question number",
    ("17_emerging", "Q438"): "a review question number",
    ("17_emerging", "Q439"): "a review question number",
    ("17_emerging", "Q440"): "a review question number",
    ("17_emerging", "ARTEX"): "the name of an agentic offensive framework (FBI, Microsoft), not an expansion",
    ("17_emerging", "VAPOR"): "part of the CrowdStrike adversary name VAPOR PANDA",
    ("17_emerging", "PANDA"): "part of the CrowdStrike adversary name VAPOR PANDA",
    ("17_emerging", "NemesIIS"): "the name of an IIS vulnerability, covered in Chapter 10",
    ("17_emerging", "CORVID"): "the name of a renamed ARTEX copy (Trellix)",
    ("17_emerging", "GLM"): "the name of a language model family from Zhipu AI, as listed by the FBI",
    ("17_emerging", "PentAGI"): "the name of an open-source agentic testing tool",
    ("17_emerging", "WSJ"): "part of an article title in a reference",
    ("17_emerging", "Q441"): "a review question number",
    ("17_emerging", "Q442"): "a review question number",
    ("17_emerging", "Q443"): "a review question number",
    ("17_emerging", "Q444"): "a review question number",
    ("17_emerging", "Q445"): "a review question number",
    ("05_risk", "C20B"): "a document number of The Open Group, in a reference",
    ("17_emerging", "Q446"): "a review question number",
    ("17_emerging", "Q447"): "a review question number",
    ("17_emerging", "Q448"): "a review question number",
    ("17_emerging", "Q449"): "a review question number",
    ("17_emerging", "Q450"): "a review question number",
    ("17_emerging", "Q451"): "a review question number",
    ("17_emerging", "Q452"): "a review question number",
    ("17_emerging", "Q453"): "a review question number",
    ("17_emerging", "Q454"): "a review question number",
    ("17_emerging", "Q455"): "a review question number",
    ("17_emerging", "Q456"): "a review question number",
    ("17_emerging", "Q457"): "a review question number",
    ("17_emerging", "Q458"): "a review question number",
    ("17_emerging", "Q459"): "a review question number",
    ("17_emerging", "Q460"): "a review question number",
    ("17_emerging", "Q461"): "a review question number",
    ("17_emerging", "Q462"): "a review question number",
    ("17_emerging", "Q463"): "a review question number",
    ("17_emerging", "Q464"): "a review question number",
    ("17_emerging", "Q465"): "a review question number",
    ("17_emerging", "Q466"): "a review question number",
    ("17_emerging", "Q467"): "a review question number",
    ("17_emerging", "Q468"): "a review question number",
    ("17_emerging", "Q469"): "a review question number",
    ("17_emerging", "Q470"): "a review question number",
    ("17_emerging", "Q471"): "a review question number",
    ("17_emerging", "Q472"): "a review question number",
    ("17_emerging", "Q473"): "a review question number",
    ("17_emerging", "Q474"): "a review question number",
    ("17_emerging", "Q475"): "a review question number",
    ("17_emerging", "Q476"): "a review question number",
    ("17_emerging", "Q477"): "a review question number",
    ("17_emerging", "Q478"): "a review question number",
    ("17_emerging", "Q479"): "a review question number",
    ("17_emerging", "Q480"): "a review question number",
    ("17_emerging", "Q481"): "a review question number",
    ("17_emerging", "Q482"): "a review question number",
    ("17_emerging", "Q483"): "a review question number",
    ("17_emerging", "Q484"): "a review question number",
    ("17_emerging", "Q485"): "a review question number",
    ("17_emerging", "Q486"): "a review question number",
    ("17_emerging", "Q487"): "a review question number",
    ("17_emerging", "Q488"): "a review question number",
    ("17_emerging", "Q489"): "a review question number",
    ("17_emerging", "Q490"): "a review question number",
    ("17_emerging", "Q491"): "a review question number",
    ("17_emerging", "Q492"): "a review question number",
    ("17_emerging", "Q493"): "a review question number",
    ("17_emerging", "BSI"): "organization name in a reference (hosts the copy of the Gartner report)",
    ("17_emerging", "TSA"): "agency name inside a GAO report title in a reference (Transportation Security Administration)",
    ("17_emerging", "WIT"): "publisher name in a reference (WIT Transactions on the Built Environment)",
    ("17_emerging", "CoSAI"): "expanded at first use as Coalition for Secure AI (CoSAI); the Co comes from Coalition, so the letter match fails",
    ("17_emerging", "SPSS"): "company name in a reference (publisher of CRISP-DM 1.0)",
    ("17_emerging", "WP"): "the Article 29 Working Party document label, as in WP 136, in a reference",
    ("17_emerging", "ASI"): "an entry code of the OWASP Top 10 for Agentic Applications",
    ("17_emerging", "ASI02"): "an entry code of the OWASP Top 10 for Agentic Applications",
    ("17_emerging", "ASI05"): "an entry code of the OWASP Top 10 for Agentic Applications",
    ("17_emerging", "ASI06"): "an entry code of the OWASP Top 10 for Agentic Applications",
    ("17_emerging", "ASI09"): "an entry code of the OWASP Top 10 for Agentic Applications",
    ("17_emerging", "ASI10"): "an entry code of the OWASP Top 10 for Agentic Applications",
    ("17_emerging", "AutoGPT"): "the name of an open-source agent project",
    ("10_web_security", "Q42"): "a review question number",
    ("10_web_security", "Q43"): "a review question number",
    ("10_web_security", "Q44"): "a review question number",
    ("10_web_security", "Q45"): "a review question number",
    ("17_emerging", "LAION"): "the name of a dataset publisher (LAION e.V.) and its datasets",
    ("17_emerging", "JSONL"): "expanded in the text as JSON Lines; the initials do not match the letters",
    ("17_emerging", "CC3M"): "the name of a dataset (Conceptual Captions 3M)",
    ("17_emerging", "CC12M"): "the name of a dataset (Conceptual Captions 12M)",
    ("17_emerging", "WARC"): "expanded in the text as Web ARChive; the initials do not match the letters",
    ("15_malware", "TDS"): "part of an article title in a reference (traffic distribution system)",
    ("18_privacy_law", "ASML"): "the name of a Dutch chipmaking-equipment company",
    ("18_privacy_law", "CGTN"): "the name of a publisher, in a reference",
    ("18_privacy_law", "CNBC"): "the name of a publisher, in a reference",
    ("18_privacy_law", "GSM"): "part of a publisher name (GSM Global News), in a reference",
    ("18_privacy_law", "NDAA"): "part of a document title in a reference",
    ("18_privacy_law", "OVERWATCH"): "part of the bill name AI OVERWATCH Act, expanded in Table 18.1",
    ("18_privacy_law", "FY2027"): "part of a document title in a reference",
    ("18_privacy_law", "BLADE"): "expanded in the text as Blocking Large-scale Adversarial Distillation Efforts; the hyphenated word defeats the initials match",
    ("17_emerging", "NBER"): "the name of a publisher, in a reference",
    ("17_emerging", "LeNet"): "the name of a neural network architecture, in a citation",
    ("09_exploitation", "Q19"): "a review question number",
    ("09_exploitation", "Q20"): "a review question number",
    ("09_exploitation", "Q21"): "a review question number",
    ("09_exploitation", "UTCTime"): "an ASN.1 type name in RFC 5280, not an acronym",
    ("09_exploitation", "MacOS"): "part of a cited patch title",
    ("09_exploitation", "CNN"): "a name in a cited title or publisher",
    ("09_exploitation", "NBC"): "a name in a cited title or publisher",
    ("09_exploitation", "NTPsec"): "a name in a cited title or publisher",
    ("09_exploitation", "NYC"): "a name in a cited title or publisher",
    ("09_exploitation", "TN1150"): "a name in a cited title or publisher",
    ("09_exploitation", "VBA"): "a name in a cited title or publisher",
    ("09_exploitation", "WiFi"): "a name in a cited title or publisher",
    ("09_exploitation", "XFS"): "the name of a Linux file system",
    ("09_exploitation", "Y2K22"): "the name of the 2022 Exchange bug",
    ("17_emerging", "Q47"): "a review question number",
    ("17_emerging", "AICM"): "expanded as AI Controls Matrix; the acronym keeps AI as one unit",
    ("17_emerging", "Q48"): "a review question number",
    ("17_emerging", "Q49"): "a review question number",
    ("17_emerging", "Q50"): "a review question number",
    ("17_emerging", "Q51"): "a review question number",
    ("17_emerging", "Q52"): "a review question number",
    ("17_emerging", "Q53"): "a review question number",
    ("17_emerging", "Q54"): "a review question number",
    ("17_emerging", "Q55"): "a review question number",
    ("17_emerging", "Q56"): "a review question number",
    ("17_emerging", "Q57"): "a review question number",
    ("17_emerging", "Q58"): "a review question number",
    ("17_emerging", "Q59"): "a review question number",
    ("17_emerging", "Q60"): "a review question number",
    ("17_emerging", "Q61"): "a review question number",
    ("17_emerging", "Q62"): "a review question number",
    ("17_emerging", "Q63"): "a review question number",
    ("17_emerging", "Q64"): "a review question number",
    ("17_emerging", "Q65"): "a review question number",
    ("17_emerging", "Q66"): "a review question number",
    ("17_emerging", "Q67"): "a review question number",
    ("17_emerging", "Q68"): "a review question number",
    ("17_emerging", "Q69"): "a review question number",
    ("17_emerging", "Q70"): "a review question number",
    ("17_emerging", "Q71"): "a review question number",
    ("17_emerging", "Q72"): "a review question number",
    ("17_emerging", "Q73"): "a review question number",
    ("17_emerging", "Q74"): "a review question number",
    ("17_emerging", "Q75"): "a review question number",
    ("17_emerging", "Q76"): "a review question number",
    ("17_emerging", "Q77"): "a review question number",
    ("17_emerging", "Q78"): "a review question number",
    ("17_emerging", "Q79"): "a review question number",
    ("17_emerging", "Q80"): "a review question number",
    ("17_emerging", "Q81"): "a review question number",
    ("17_emerging", "Q82"): "a review question number",
    ("17_emerging", "MosaicML"): "a company name, not an acronym",
    ("17_emerging", "Q83"): "a review question number",
    ("17_emerging", "Q84"): "a review question number",
    ("17_emerging", "Q85"): "a review question number",
    ("17_emerging", "COLM"): "the Conference on Language Modeling, a venue name in a citation",
    ("17_emerging", "TikTok"): "a company name, not an acronym",
    ("17_emerging", "Q86"): "a review question number",
    ("17_emerging", "Q87"): "a review question number",
    ("17_emerging", "Q88"): "a review question number",
    ("17_emerging", "Q89"): "a review question number",
    ("17_emerging", "Q90"): "a review question number",
    ("17_emerging", "Q91"): "a review question number",
    ("17_emerging", "Q92"): "a review question number",
    ("17_emerging", "Q93"): "a review question number",
    ("17_emerging", "Q94"): "a review question number",
    ("17_emerging", "Q95"): "a review question number",
    ("17_emerging", "Q96"): "a review question number",
    ("17_emerging", "Q97"): "a review question number",
    ("17_emerging", "Q98"): "a review question number",
    ("17_emerging", "Q99"): "a review question number",
    ("17_emerging", "Q100"): "a review question number",
    ("17_emerging", "Q101"): "a review question number",
    ("17_emerging", "Q102"): "a review question number",
    ("17_emerging", "Q103"): "a review question number",
    ("17_emerging", "Q104"): "a review question number",
    ("17_emerging", "Q105"): "a review question number",
    ("17_emerging", "Q106"): "a review question number",
    ("17_emerging", "Q107"): "a review question number",
    ("17_emerging", "Q108"): "a review question number",
    ("17_emerging", "Q109"): "a review question number",
    ("17_emerging", "Q110"): "a review question number",
    ("17_emerging", "Q111"): "a review question number",
    ("17_emerging", "Q112"): "a review question number",
    ("17_emerging", "Q113"): "a review question number",
    ("17_emerging", "Q114"): "question label", ("17_emerging", "Q117"): "question label", ("17_emerging", "Q118"): "question label", ("17_emerging", "Q119"): "question label", ("17_emerging", "Q120"): "question label", ("17_emerging", "Q121"): "question label", ("17_emerging", "Q122"): "question label",
    ("17_emerging", "Q123"): "question label",
    ("17_emerging", "Q124"): "question label",
    ("17_emerging", "Q125"): "question label",
    ("17_emerging", "Q126"): "question label",
    ("14_incident_response", "BMJ"): "journal name",
    ("14_incident_response", "SAGE"): "publisher name",
    ("17_emerging", "VU"): "CERT vulnerability note prefix",
    ("17_emerging", "Q127"): "question label",
    ("17_emerging", "Q128"): "question label",
    ("17_emerging", "Q129"): "question label",
    ("17_emerging", "Q130"): "question label",
    ("17_emerging", "MDN"): "the name MDN Web Docs in a citation",
    ("17_emerging", "ADAS"): "word in a cited article title",
    ("17_emerging", "EyeQ3"): "camera chip product name",
    ("17_emerging", "VMX"): "name of the VMware per-VM process",
    ("17_emerging", "ESX"): "VMware product name", ("17_emerging", "PromQL"): "query language name", ("01_intro", "LogoFAIL"): "vulnerability name", ("01_intro", "PKfail"): "vulnerability name", ("01_intro", "VU"): "CERT vulnerability note prefix", ("17_emerging", "Q115"): "question label", ("17_emerging", "Q116"): "question label",
    ("17_emerging", "VII"): "Roman numeral in Title VII of the Civil Rights Act",
    ("17_emerging", "OFCCP"): "Office of Federal Contract Compliance Programs, named only in a reference title",
    ("17_emerging", "OIRA"): "Office of Information and Regulatory Affairs, named only in a reference title",
    ("17_emerging", "UGESP"): "Uniform Guidelines on Employee Selection Procedures, named only in a reference title",
    ("18_privacy_law", "NJ"): "New Jersey, in the title of a cited state agency page",
    ("18_privacy_law", "SDK"): "software development kit, only in a reference title",
    ("17_emerging", "OX"): "a company name, OX Security",
    ("17_emerging", "CIO"): "part of the publication name CIO Influence (chief information officer)",
    ("17_emerging", "IDaaS"): "identity as a service, in a cited article title",
    ("17_emerging", "CRI"): "part of the product name CRI-O, a Kubernetes container runtime",
    ("17_emerging", "ASI03"): "an OWASP Top 10 for Agentic Applications risk identifier",
    ("17_emerging", "ASI01"): "an OWASP Top 10 for Agentic Applications risk identifier",
    ("17_emerging", "ASI04"): "an OWASP Top 10 for Agentic Applications risk identifier",
    ("17_emerging", "ASI07"): "an OWASP Top 10 for Agentic Applications risk identifier",
    ("17_emerging", "ASI08"): "an OWASP Top 10 for Agentic Applications risk identifier",
    ("17_emerging", "LLMSEC"): "workshop name (First Workshop on LLM Security) in a reference, not an acronym used in prose",
    ("17_emerging", "CxO"): "a cited article title; chief executive roles in general (CEO, CIO, CISO)",
    ("17_emerging", "NL"): "the country code inside a European Case Law Identifier",
    ("17_emerging", "RBDHA"): "the court code (District Court of The Hague) inside a European Case Law Identifier",
    ("17_emerging", "SCHUFA"): "a company name, the German credit agency SCHUFA Holding AG",
    ("17_emerging", "FICO"): "a company and score name, from Fair, Isaac and Company",
    ("17_emerging", "NVM"): "part of the NVMe command name Format NVM, explained in the text",
    ("17_emerging", "UiPath"): "a company name (UiPath, an npm package namespace in the Mini Shai-Hulud case), not an acronym",
    ("17_emerging", "GGUF"): "the name of the llama.cpp model file format, whose expansion its sources give inconsistently",
    ("17_emerging", "GPTQ"): "the name of a quantization method (Frantar and colleagues, 2023)",
    ("17_emerging", "G7"): "the Group of Seven countries, a proper name",
    ("17_emerging", "A6000"): "an NVIDIA GPU model name",
    ("17_emerging", "GDDR6"): "a memory standard name",
    ("17_emerging", "NeMo"): "an NVIDIA product name",
    ("17_emerging", "AMBER"): "a Traffic Light Protocol label, not an acronym",
    ("17_emerging", "GitOps"): "a practice name, not an acronym",
    ("17_emerging", "SR"): "a Federal Reserve supervision letter number, as in SR 26-2",
    ("17_emerging", "AAAI"): "a venue abbreviation in a citation",
    ("17_emerging", "SafeAI"): "a workshop name in a citation",
    ("17_emerging", "PRADA"): "the name of a published detection method",
    ("17_emerging", "DNN"): "part of a cited paper title",
    ("17_emerging", "COSAiS"): "a former project name in a citation",
    # Added after a full audit, November 2026; each read in context.
    ("01_intro", "PCA"): "part of the certificate name Microsoft Windows Production PCA 2011",
    ("01_intro", "PCR7"): "part of the msinfo32 field label PCR7 Configuration; PCR is expanded",
    ("02_cryptography", "GCMP"): "the cipher suite name GCMP-256 in a table cell",
    ("02_cryptography", "KEA"): "inside the title of a cited NIST specification",
    ("02_cryptography", "MIME"): "part of the standard name S/MIME",
    ("02_cryptography", "PRF"): "inside the title of a cited paper",
    ("02_cryptography", "BLAKE2s"): "the name of a hash function, not an acronym",
    ("02_cryptography", "Q106"): "a review question number",
    ("02_cryptography", "Q107"): "a review question number",
    ("02_cryptography", "Q108"): "a review question number",
    ("02_cryptography", "Q109"): "a review question number",
    ("02_cryptography", "FrodoKEM"): "the name of a key encapsulation scheme, not an acronym",
    ("02_cryptography", "Q110"): "a review question number",
    ("02_cryptography", "Q111"): "a review question number",
    ("02_cryptography", "Q112"): "a review question number",
    ("02_cryptography", "Q113"): "a review question number",
    ("18_privacy_law", "VU"): "part of a CERT vulnerability note identifier, VU#243585",
    ("15_malware", "PTR"): "an x86 assembly operand size keyword in disassembly output",
    ("15_malware", "DWORD"): "an x86 assembly operand size keyword in disassembly output",
    ("18_privacy_law", "FREAK"): "the name of a 2015 attack, Factoring RSA Export Keys, spelled out at first use",
    ("10_web_security", "ESLint"): "a product name (a JavaScript linter), not an acronym",
    ("10_web_security", "B105"): "a Bandit rule ID",
    ("10_web_security", "B307"): "a Bandit rule ID",
    ("10_web_security", "B311"): "a Bandit rule ID",
    ("10_web_security", "B404"): "a Bandit rule ID",
    ("10_web_security", "B506"): "a Bandit rule ID",
    ("10_web_security", "B602"): "a Bandit rule ID",
    ("10_web_security", "S311"): "a Ruff rule ID",
    ("10_web_security", "CodeQL"): "a product name (GitHub's code analysis engine)",
    ("10_web_security", "LLVM"): "the compiler project's name, which it no longer treats as an acronym",
    ("10_web_security", "PyCQA"): "the Python Code Quality Authority's organization name in a citation",
    ("10_web_security", "TFLint"): "a product name (a Terraform linter)",
    ("02_cryptography", "SHACAL"): "the name of a block cipher (SHACAL-2), not an acronym",
    ("02_cryptography", "NMAC"): "inside the title of a cited paper",
    ("02_cryptography", "PGV"): "inside the title of a cited paper",
    ("02_cryptography", "XOF"): "extendable-output function; the X abbreviates extendable, so initials cannot match",
    ("02_cryptography", "RBG1"): "SP 800-90C construction class name",
    ("02_cryptography", "RBG2"): "SP 800-90C construction class name",
    ("02_cryptography", "RBG3"): "SP 800-90C construction class name",
    ("02_cryptography", "RBGC"): "SP 800-90C construction class name",
    ("02_cryptography", "RDSEED"): "Intel x86 instruction mnemonic",
    ("02_cryptography", "E162"): "NIST entropy source validation number",
    ("02_cryptography", "E232"): "NIST entropy source validation number",
    ("02_cryptography", "Q41"): "review question number",
    ("02_cryptography", "Q42"): "review question number",
    ("02_cryptography", "DupLESS"): "system name (Duplicateless Encryption for Simple Storage), cited by name",
    ("02_cryptography", "PMLR"): "Proceedings of Machine Learning Research, a publisher name in a reference",
    ("02_cryptography", "SIGACT"): "ACM Special Interest Group on Algorithms and Computation Theory, a newsletter name in a reference",
    ("02_cryptography", "Q43"): "review question number",
    ("02_cryptography", "Q44"): "review question number",
    ("02_cryptography", "Q45"): "review question number",
    ("02_cryptography", "Q46"): "review question number",
    ("02_cryptography", "Q47"): "review question number",
    ("02_cryptography", "Q48"): "review question number",
    ("02_cryptography", "Q49"): "review question number",
    ("02_cryptography", "Q50"): "review question number",
    ("02_cryptography", "Q51"): "review question number",
    ("02_cryptography", "Q52"): "review question number",
    ("02_cryptography", "Q53"): "review question number",
    ("02_cryptography", "Q54"): "review question number",
    ("02_cryptography", "Q55"): "review question number",
    ("02_cryptography", "Q56"): "review question number",
    ("02_cryptography", "Q57"): "review question number",
    ("02_cryptography", "Q58"): "review question number",
    ("02_cryptography", "Q59"): "review question number",
    ("02_cryptography", "Q60"): "review question number",
    ("02_cryptography", "MGF1"): "name of the PKCS #1 mask generation function",
    ("02_cryptography", "Q61"): "review question number",
    ("02_cryptography", "Q62"): "review question number",
    ("02_cryptography", "Q63"): "review question number",
    ("02_cryptography", "Q64"): "review question number",
    ("02_cryptography", "Q65"): "review question number",
    ("02_cryptography", "K1"): "name of the first DES key in a Triple DES bundle",
    ("02_cryptography", "K2"): "name of the second DES key in a Triple DES bundle",
    ("02_cryptography", "K3"): "name of the third DES key in a Triple DES bundle",
    ("02_cryptography", "NBS"): "National Bureau of Standards, in a cited 1977 paper title",
    ("02_cryptography", "Q66"): "review question number",
    ("02_cryptography", "Q67"): "review question number",
    ("02_cryptography", "Q68"): "review question number",
    ("02_cryptography", "Q69"): "review question number",
    ("02_cryptography", "Q70"): "review question number",
    ("02_cryptography", "Q71"): "review question number",
    ("02_cryptography", "Q72"): "review question number",
    ("02_cryptography", "Q73"): "review question number",
    ("02_cryptography", "Q74"): "review question number",
    ("02_cryptography", "Q75"): "review question number",
    ("02_cryptography", "Q76"): "review question number",
    ("02_cryptography", "Q77"): "review question number",
    ("02_cryptography", "Q78"): "review question number",
    ("02_cryptography", "Q79"): "review question number",
    ("02_cryptography", "Q80"): "review question number",
    ("02_cryptography", "Q81"): "review question number",
    ("02_cryptography", "Q82"): "review question number",
    ("02_cryptography", "Q83"): "review question number",
    ("02_cryptography", "Q84"): "review question number",
    ("02_cryptography", "Q85"): "review question number",
    ("02_cryptography", "TenSEAL"): "name of a homomorphic encryption library",
    ("02_cryptography", "HEaaN"): "name of a homomorphic encryption library",
    ("02_cryptography", "ICLR"): "International Conference on Learning Representations, in a citation",
    ("02_cryptography", "DELTA"): "name of the CKKS scale parameter",
    ("02_cryptography", "Q86"): "review question number",
    ("02_cryptography", "Q87"): "review question number",
    ("02_cryptography", "Q88"): "review question number",
    ("02_cryptography", "Q89"): "review question number",
    ("02_cryptography", "Q90"): "review question number",
    ("02_cryptography", "SHAKE"): "name of the SHA-3 extendable-output functions in FIPS 202",
    ("02_cryptography", "PQAI"): "series name in a cited Ethereum Foundation blog title",
    ("02_cryptography", "Q91"): "review question number",
    ("02_cryptography", "Q92"): "review question number",
    ("02_cryptography", "Q93"): "review question number",
    ("02_cryptography", "Q94"): "review question number",
    ("02_cryptography", "Q95"): "review question number",
    ("02_cryptography", "QB"): "name of Bob's public point in the ECDH example, defined in the text",
    ("02_cryptography", "PS3"): "part of the title of a cited 27C3 talk",
    ("02_cryptography", "Q96"): "review question number",
    ("02_cryptography", "Q97"): "review question number",
    ("02_cryptography", "Q98"): "review question number",
    ("02_cryptography", "Q99"): "review question number",
    ("02_cryptography", "Q100"): "review question number",
    ("02_cryptography", "DHKEM"): "RFC 9180 name for its Diffie-Hellman-based KEM, defined in the text",
    ("17_emerging", "Q131"): "question label",
    ("17_emerging", "Q132"): "question label",
    ("17_emerging", "Q133"): "question label",
    ("17_emerging", "Q134"): "question label",
    ("17_emerging", "Q135"): "question label",
    ("18_privacy_law", "OCLC"): "an organization's legal name (OCLC, Inc.), described in the text",
    ("18_privacy_law", "MUSO"): "a company name (piracy measurement)",
    ("18_privacy_law", "LibGen"): "the short name of Library Genesis, given with the full name in the comparison table",
    ("18_privacy_law", "ROSS"): "a company name (ROSS Intelligence)",
    ("18_privacy_law", "CASRAI"): "an organization's name in a citation",
    ("18_privacy_law", "EBSCO"): "a company name in a citation",
    ("18_privacy_law", "MGM"): "a party name in a case citation",
    ("18_privacy_law", "PubMed"): "a product name (the National Library of Medicine's PubMed Central)",
    ("17_emerging", "GHSA"): "the prefix of a GitHub Security Advisory identifier in a citation",
    ("17_emerging", "OpenVEX"): "the name of a VEX document format",
    ("11_network_defense", "Q23"): "question label",
    ("11_network_defense", "Q24"): "question label",
    ("11_network_defense", "Q25"): "question label",
    ("11_network_defense", "Q26"): "question label",
    ("11_network_defense", "Q27"): "question label",
    ("11_network_defense", "RS256"): "the JOSE name for RSASSA-PKCS1-v1_5 signatures with SHA-256, explained in the text",
    ("11_network_defense", "S256"): "the PKCE code challenge method name, defined in the text as SHA-256 then base64url",
    ("14_incident_response", "Q13"): "question label",
    ("14_incident_response", "Q14"): "question label",
    ("14_incident_response", "Q15"): "question label",
    ("14_incident_response", "Q16"): "question label",
    ("14_incident_response", "Q17"): "question label",
    ("14_incident_response", "AMBER"): "part of the TLP label names AMBER and AMBER+STRICT",
    ("02_cryptography", "Q101"): "question label",
    ("02_cryptography", "Q102"): "question label",
    ("02_cryptography", "Q103"): "question label",
    ("02_cryptography", "Q104"): "question label",
    ("02_cryptography", "Q105"): "question label",
    ("02_cryptography", "Q114"): "question label",
    ("02_cryptography", "CloudHSM"): "AWS product name",
    ("10_web_security", "WWW"): "part of the WWW-Authenticate header name",
    ("17_emerging", "Q136"): "question label",
    ("17_emerging", "Q137"): "question label",
    ("17_emerging", "Q138"): "question label",
    ("17_emerging", "Q139"): "question label",
    ("17_emerging", "Q140"): "question label",
    ("17_emerging", "TreeSHAP"): "algorithm name",
    ("11_network_defense", "SIG"): "part of the SIGv4 name in an AWS page title",
    ("17_emerging", "Q141"): "question label",
    ("17_emerging", "Q142"): "question label",
    ("17_emerging", "Q143"): "question label",
    ("17_emerging", "Q144"): "question label",
    ("17_emerging", "Q145"): "question label",
    ("17_emerging", "SIGKDD"): "conference name in a reference",
    ("17_emerging", "WP216"): "document number in a reference",
    ("17_emerging", "Q146"): "question label",
    ("17_emerging", "Q147"): "question label",
    ("17_emerging", "Q148"): "question label",
    ("17_emerging", "Q149"): "question label",
    ("17_emerging", "Q150"): "question label",
    ("17_emerging", "BM25"): "name of a ranking function",
    ("17_emerging", "SIGIR"): "conference name in a reference",
    ("09_exploitation", "OSS"): "part of the project name OSS-Fuzz",
    ("09_exploitation", "OOB"): "word in an advisory title in a reference",
    ("17_emerging", "Q151"): "question number",
    ("17_emerging", "Q152"): "question number",
    ("17_emerging", "Q153"): "question number",
    ("17_emerging", "Q154"): "question number",
    ("17_emerging", "Q155"): "question number",
    ("17_emerging", "FMR"): "part of the Hugging Face organization name Amazon-FMR",
    ("17_emerging", "Q156"): "question number",
    ("17_emerging", "Q157"): "question number",
    ("17_emerging", "Q158"): "question number",
    ("17_emerging", "Q159"): "question number",
    ("17_emerging", "Q160"): "question number",
    ("05_risk", "BBC"): "name of the British broadcaster in a case study",
    ("05_risk", "CL0P"): "ransomware group name in an advisory title in a reference",
    ("05_risk", "Y5381"): "Lloyd's market bulletin number",
    ("05_risk", "HM"): "His Majesty's, in the name HM Treasury in a reference",
    ("05_risk", "MSS"): "management system standards, in the title of an ISO page in a reference",
    ("05_risk", "SL"): "part of the name Annex SL in a reference title",
    ("05_risk", "STAR"): "part of the program name CSA STAR in a reference title",
    ("17_emerging", "NF4"): "data type name; the chapter expands it as 4-bit NormalFloat at first use",
    ("17_emerging", "IA3"): "method name; the chapter gives its expansion, Infused Adapter by Inhibiting and Amplifying Inner Activations",
    ("17_emerging", "Q161"): "question number",
    ("17_emerging", "Q162"): "question number",
    ("17_emerging", "Q163"): "question number",
    ("17_emerging", "Q164"): "question number",
    ("17_emerging", "Q165"): "question number",
    ("17_emerging", "ICCV"): "conference name in a reference, the International Conference on Computer Vision",
    ("17_emerging", "BERT"): "model name; the chapter expands it at first use as Bidirectional Encoder Representations from Transformers",
    ("17_emerging", "Q166"): "question number",
    ("17_emerging", "Q167"): "question number",
    ("17_emerging", "MXFP4"): "number format name; the key terms expand it as the Open Compute Project's microscaling 4-bit floating-point format",
    ("17_emerging", "MXFP8"): "number format name, the 8-bit member of the microscaling family named beside MXFP4",
    ("17_emerging", "BF16"): "number format name; the chapter expands it as 16-bit brain floating point",
    ("17_emerging", "MX"): "part of the Open Compute Project specification title, Microscaling Formats (MX)",
    ("17_emerging", "BART"): "model name from its paper's title",
    ("17_emerging", "RoBERTa"): "model name from its paper's title",
    ("17_emerging", "ConvNeXt"): "model name from its paper",
    ("17_emerging", "GAT"): "defined in the plural at first use, graph attention networks (GATs)",
    ("17_emerging", "Q168"): "question number",
    ("17_emerging", "Q169"): "question number",
    ("17_emerging", "Q170"): "question number",
    ("17_emerging", "Q171"): "question number",
    ("17_emerging", "Q172"): "question number",
    ("17_emerging", "MergeML"): "system name of the author's CSCML 2026 paper, like SplitML",
    ("17_emerging", "Q173"): "question number",
    ("17_emerging", "Q174"): "question number",
    ("17_emerging", "Q175"): "question number",
    ("17_emerging", "Q176"): "question number",
    ("17_emerging", "Q177"): "question number",
    ("17_emerging", "NumPy"): "library name, Numerical Python",
    ("17_emerging", "Q178"): "question number",
    ("17_emerging", "Q179"): "question number",
    ("17_emerging", "Q180"): "question number",
    ("17_emerging", "Q181"): "question number",
    ("17_emerging", "Q182"): "question number",
    ("17_emerging", "Q183"): "question number",
    ("17_emerging", "Q184"): "question number",
    ("17_emerging", "Q185"): "question number",
    ("17_emerging", "Q186"): "question number",
    ("17_emerging", "JAMA"): "journal name, Journal of the American Medical Association",
    ("17_emerging", "Q187"): "question number",
    ("17_emerging", "Q188"): "question number",
    ("17_emerging", "Q189"): "question number",
    ("17_emerging", "Q190"): "question number",
    ("17_emerging", "Q191"): "question number",
    ("17_emerging", "Q192"): "question number",
    ("17_emerging", "Q193"): "question number",
    ("17_emerging", "Q194"): "question number",
    ("17_emerging", "Q195"): "question number",
    ("17_emerging", "Q196"): "question number",
    ("17_emerging", "Q197"): "question number",
    ("17_emerging", "Q198"): "question number",
    ("17_emerging", "Q199"): "question number",
    ("17_emerging", "Q200"): "question number",
    ("17_emerging", "Q201"): "question number",
    ("17_emerging", "Q202"): "question number",
    ("17_emerging", "Q203"): "question number",
    ("17_emerging", "Q204"): "question number",
    ("17_emerging", "Q205"): "question number",
    ("17_emerging", "Q206"): "question number",
    ("17_emerging", "ELMo"): "model name, Embeddings from Language Models (Peters and colleagues, 2018)",
    ("17_emerging", "Q207"): "question number",
    ("17_emerging", "Q208"): "question number",
    ("17_emerging", "Q209"): "question number",
    ("17_emerging", "Q210"): "question number",
    ("17_emerging", "Q211"): "question number",
    ("17_emerging", "Q212"): "question number",
    ("17_emerging", "Q213"): "question number",
    ("17_emerging", "Q214"): "question number",
    ("17_emerging", "Q215"): "question number",
    ("17_emerging", "Q216"): "question number",
    ("17_emerging", "Q217"): "question number",
    ("17_emerging", "Q218"): "question number",
    ("17_emerging", "Q219"): "question number",
    ("17_emerging", "Q220"): "question number",
    ("17_emerging", "Q221"): "question number",
    ("17_emerging", "Q222"): "question number",
    ("17_emerging", "Q223"): "question number",
    ("17_emerging", "Q224"): "question number",
    ("17_emerging", "Q225"): "question number",
    ("17_emerging", "Q226"): "question number",
    ("17_emerging", "Q227"): "question number",
    ("17_emerging", "Q228"): "question number",
    ("17_emerging", "Q229"): "question number",
    ("01_intro", "DDR5"): "memory standard name, fifth-generation double data rate, spelled out at first use",
    ("01_intro", "TRESOR"): "name of a Linux kernel patch, a recursive acronym (TRESOR Runs Encryption Securely Outside RAM), used as a proper name",
    ("17_emerging", "Q230"): "question number",
    ("17_emerging", "Q231"): "question number",
    ("17_emerging", "Q232"): "question number",
    ("17_emerging", "Q233"): "question number",
    ("17_emerging", "Q234"): "question number",
    ("17_emerging", "Q235"): "question number",
    ("17_emerging", "Q236"): "question number",
    ("17_emerging", "Q237"): "question number",
    ("17_emerging", "Q238"): "question number",
    ("17_emerging", "Q239"): "question number",
    ("17_emerging", "Q240"): "question number",
    ("17_emerging", "Q241"): "question number",
    ("17_emerging", "Q242"): "question number",
    ("17_emerging", "Q243"): "question number",
    ("17_emerging", "Q244"): "question number",
    ("17_emerging", "Q245"): "question number",
    ("17_emerging", "Q246"): "question number",
    ("17_emerging", "Q247"): "question number",
    ("17_emerging", "Q248"): "question number",
    ("17_emerging", "Q249"): "question number",
    ("17_emerging", "Q250"): "question number",
    ("17_emerging", "Q251"): "question number",
    ("17_emerging", "Q252"): "question number",
    ("17_emerging", "Q253"): "question number",
    ("17_emerging", "Q254"): "question number",
    ("17_emerging", "Q255"): "question number",
    ("17_emerging", "Q256"): "question number",
    ("17_emerging", "Q257"): "question number",
    ("17_emerging", "Q258"): "question number",
    ("17_emerging", "Q259"): "question number",
    ("17_emerging", "Q260"): "question number",
    ("17_emerging", "Q261"): "question number",
    ("17_emerging", "Q262"): "question number",
    ("17_emerging", "Q263"): "question number",
    ("17_emerging", "Q264"): "question number",
    ("17_emerging", "Q265"): "question number",
    ("17_emerging", "Q266"): "question number",
    ("17_emerging", "Q267"): "question number",
    ("17_emerging", "Q268"): "question number",
    ("17_emerging", "Q269"): "question number",
    ("17_emerging", "Q270"): "question number",
    ("17_emerging", "Q271"): "question number",
    ("17_emerging", "Q272"): "question number",
    ("17_emerging", "Q273"): "question number",
    ("17_emerging", "Q274"): "question number",
    ("17_emerging", "Q275"): "question number",
    ("17_emerging", "Q276"): "question number",
    ("17_emerging", "Q277"): "question number",
    ("17_emerging", "Q278"): "question number",
    ("17_emerging", "Q279"): "question number",
    ("17_emerging", "Q280"): "question number",
    ("17_emerging", "Q281"): "question number",
    ("17_emerging", "Q282"): "question number",
    ("17_emerging", "Q283"): "question number",
    ("17_emerging", "Q284"): "question number",
    ("17_emerging", "Q285"): "question number",
    ("17_emerging", "Q286"): "question number",
    ("17_emerging", "Q287"): "question number",
    ("17_emerging", "Q288"): "question number",
    ("17_emerging", "Q289"): "question number",
    ("17_emerging", "Q290"): "question number",
    ("17_emerging", "Q291"): "question number",
    ("17_emerging", "Q292"): "question number",
    ("17_emerging", "Q293"): "question number",
    ("17_emerging", "Q294"): "question number",
    ("17_emerging", "Q295"): "question number",
    ("17_emerging", "Q296"): "question number",
    ("17_emerging", "Q297"): "question number",
    ("17_emerging", "Q298"): "question number",
    ("17_emerging", "Q299"): "question number",
    ("17_emerging", "Q300"): "question number",
    ("17_emerging", "Q301"): "question number",
    ("17_emerging", "Q302"): "question number",
    ("17_emerging", "Q303"): "question number",
    ("17_emerging", "Q304"): "question number",
    ("17_emerging", "Q305"): "question number",
    ("17_emerging", "Q306"): "question number",
    ("17_emerging", "Q307"): "question number",
    ("15_malware", "OpenRCE"): "name of a reverse engineering community site (reference source)",
    ("10_web_security", "WebKit"): "name of Apple's browser engine",
    ("10_web_security", "V8"): "name of Google's JavaScript engine",
    ("10_web_security", "MDN"): "MDN Web Docs, a documentation site name",
    ("10_web_security", "WebAIM"): "name of a web accessibility organization (blog source)",
    ("17_emerging", "Q308"): "question number",
    ("17_emerging", "Q309"): "question number",
    ("17_emerging", "Q310"): "question number",
    ("17_emerging", "Q311"): "question number",
    ("17_emerging", "Q312"): "question number",
    ("17_emerging", "Q313"): "question number",
    ("17_emerging", "Q314"): "question number",
    ("17_emerging", "Q315"): "question number",
    ("17_emerging", "Q316"): "question number",
    ("17_emerging", "Q317"): "question number",
    ("17_emerging", "Q318"): "question number",
    ("17_emerging", "Q319"): "question number",
    ("17_emerging", "Q320"): "question number",
    ("17_emerging", "Q321"): "question number",
    ("17_emerging", "Q322"): "question number",
    ("17_emerging", "Q323"): "question number",
    ("17_emerging", "Q324"): "question number",
    ("17_emerging", "Q325"): "question number",
    ("17_emerging", "Q326"): "question number",
    ("17_emerging", "Q327"): "question number",
    ("17_emerging", "Q328"): "question number",
    ("17_emerging", "Q329"): "question number",
    ("17_emerging", "Q330"): "question number",
    ("17_emerging", "Q331"): "question number",
    ("17_emerging", "Q332"): "question number",
    ("17_emerging", "Q333"): "question number",
    ("17_emerging", "Q334"): "question number",
    ("17_emerging", "Q335"): "question number",
    ("17_emerging", "Q336"): "question number",
    ("17_emerging", "Q337"): "question number",
    ("17_emerging", "Q338"): "question number",
    ("17_emerging", "Q339"): "question number",
    ("17_emerging", "Q340"): "question number",
    ("17_emerging", "Q341"): "question number",
    ("17_emerging", "Q342"): "question number",
    ("17_emerging", "Q343"): "question number",
    ("17_emerging", "Q344"): "question number",
    ("17_emerging", "Q345"): "question number",
    ("17_emerging", "Q346"): "question number",
    ("17_emerging", "Q347"): "question number",
    ("17_emerging", "Q348"): "question number",
    ("17_emerging", "Q349"): "question number",
    ("17_emerging", "Q350"): "question number",
    ("17_emerging", "Q351"): "question number",
    ("17_emerging", "Q352"): "question number",
    ("17_emerging", "Q353"): "question number",
    ("17_emerging", "Q354"): "question number",
    ("17_emerging", "Q355"): "question number",
    ("17_emerging", "Q356"): "question number",
    ("17_emerging", "Q357"): "question number",
    ("17_emerging", "Q358"): "question number",
    ("17_emerging", "Q359"): "question number",
    ("17_emerging", "Q360"): "question number",
    ("17_emerging", "Q361"): "question number",
    ("17_emerging", "Q362"): "question number",
    ("17_emerging", "Q363"): "question number",
    ("17_emerging", "Q364"): "question number",
    ("17_emerging", "Q365"): "question number",
    ("17_emerging", "Q366"): "question number",
    ("17_emerging", "Q367"): "question number",
    ("17_emerging", "Q368"): "question number",
    ("17_emerging", "Q369"): "question number",
    ("17_emerging", "Q370"): "question number",
    ("17_emerging", "Q371"): "question number",
    ("17_emerging", "Q372"): "question number",
    ("17_emerging", "Q373"): "question number",
    ("17_emerging", "GPUThor"): "name of a 2026 Rowhammer attack on GPUs, not an acronym",
    ("17_emerging", "RTX"): "NVIDIA product line name",
    ("17_emerging", "A4000"): "NVIDIA GPU model number",
    ("17_emerging", "A4500"): "NVIDIA GPU model number",
    ("17_emerging", "A5000"): "NVIDIA GPU model number",
    ("17_emerging", "L40S"): "NVIDIA GPU model number",
    ("17_emerging", "FOSDEM"): "conference name",
    ("17_emerging", "NetBSD"): "operating system name",
    ("17_emerging", "NTT"): "company name",
    ("17_emerging", "MSHV"): "QEMU accelerator name for the Microsoft Hypervisor, expanded in the same sentence",
    ("17_emerging", "VirtIO"): "virtual device standard name",
    ("17_emerging", "WHPX"): "Windows Hypervisor Platform, expanded in the same sentence",
    ("17_emerging", "MI355X"): "AMD Instinct accelerator model name",
    ("17_emerging", "TPU7x"): "Google TPU generation name (Ironwood)",
    ("17_emerging", "AI200"): "Qualcomm Dragonfly accelerator model name",
    ("17_emerging", "GB300"): "NVIDIA Grace Blackwell Ultra superchip model name",
    ("17_emerging", "NVL72"): "NVIDIA rack configuration name with 72 GPUs",
    ("17_emerging", "SXM"): "NVIDIA GPU module form factor name",
    ("17_emerging", "HBM3E"): "high-bandwidth memory generation name",
    ("17_emerging", "HBM3e"): "high-bandwidth memory generation name",
    ("17_emerging", "LPDDR"): "low-power DDR memory type name",
    ("17_emerging", "SGLang"): "serving engine product name",
    ("17_emerging", "Q380"): "question number",
    ("17_emerging", "Q381"): "question number",
    ("17_emerging", "Q382"): "question number",
    ("17_emerging", "Q383"): "question number",
    ("17_emerging", "Q384"): "question number",
    ("17_emerging", "Q385"): "question number",
    ("17_emerging", "Q386"): "question number",
    ("17_emerging", "Q387"): "question number",
    ("17_emerging", "Q388"): "question number",
    ("17_emerging", "Q389"): "question number",
    ("17_emerging", "Q390"): "question number",
    ("17_emerging", "Q391"): "question number",
    ("17_emerging", "Q392"): "question number",
    ("17_emerging", "Q393"): "question number",
    ("17_emerging", "Q394"): "question number",
    ("17_emerging", "Q395"): "question number",
    ("17_emerging", "Q396"): "question number",
    ("17_emerging", "Q397"): "question number",
    ("17_emerging", "Q398"): "question number",
    ("17_emerging", "Q399"): "question number",
    ("17_emerging", "Q374"): "question number",
    ("17_emerging", "Q375"): "question number",
    ("17_emerging", "Q376"): "question number",
    ("17_emerging", "Q377"): "question number",
    ("17_emerging", "Q378"): "question number",
    ("17_emerging", "Q379"): "question number",
    ("17_emerging", "CIMA"): "organization name in reference 749, the Chartered Institute of Management Accountants, AICPA's partner in AICPA and CIMA",
    ("17_emerging", "DeKock"): "author surname in reference 750, not an acronym",
    ("17_emerging", "MJD"): "name of the audit firm that first published reference 750, not an acronym",
    ("17_emerging", "H017"): "a new-hire identifier in the assurance-year demo",
    ("17_emerging", "CoPyRIT"): "product name of the PyRIT graphical interface, introduced as such in the PyRIT subsection; PyRIT is expanded at first use",
    ("17_emerging", "INV"): "CheckList's label for an invariance test, written Invariance test (INV) at first use; a clipped word, not initials",
    ("17_emerging", "DIR"): "CheckList's label for a directional expectation test, written Directional expectation test (DIR) at first use; a clipped word, not initials",
    ("17_emerging", "SMOTE"): "expanded at first use as Synthetic Minority Oversampling Technique; the E comes from Technique",
    ("17_emerging", "M12"): "merchant identifier in a toy fraud demo",
    ("17_emerging", "TOPLOC"): "name of a verifiable-inference scheme (Ong et al., ICML 2025); the paper gives no expansion",
    ("17_emerging", "vLLM"): "name of an open-source inference server",
    ("17_emerging", "FP32"): "32-bit floating point, expanded at first use in the nondeterminism subsection",
    ("11_network_defense", "Q41"): "question number",
    ("11_network_defense", "Q42"): "question number",
    ("11_network_defense", "Q43"): "question number",
    ("11_network_defense", "Q44"): "question number",
    ("11_network_defense", "Q45"): "question number",
    ("11_network_defense", "REXML"): "a Ruby XML parser library name",
    ("11_network_defense", "ARTEX"): "a tool name, not an acronym; Chapter 17 describes it",
    ("11_network_defense", "SWIFT"): "the name of the interbank messaging system, explained in the text",
    ("11_network_defense", "CIAD"): "the prefix of CERT-In advisory numbers",
    ("11_network_defense", "BFSI"): "part of a CERT-In advisory title in a reference",
    ("17_emerging", "Q494"): "question number",
    ("17_emerging", "Q495"): "question number",
    ("17_emerging", "Q496"): "question number",
    ("17_emerging", "Q497"): "question number",
    ("17_emerging", "FY26"): "fiscal year label in an article title",
    ("17_emerging", "RSE"): "part of a magazine name, RSE Magazine",
    ("17_emerging", "RTGS"): "part of an article title about the Central Bank of India",
    ("17_emerging", "IB"): "part of the company name Group-IB",
    ("18_privacy_law", "NBC"): "name of a news organization in a reference",
    ("05_risk", "BBK"): "German agency name, expanded beside it in a reference",
    ("05_risk", "CTV"): "a Canadian broadcaster's name in a reference",
    ("05_risk", "MCF"): "Swedish agency name, expanded beside it in a reference",
    ("17_emerging", "CIAD"): "the prefix of CERT-In advisory numbers",
    ("17_emerging", "BFSI"): "part of a CERT-In advisory title in a reference",
    ("11_network_defense", "XS40"): "a product name, IBM WebSphere DataPower XS40, cited from the 2012 SAML study",
    ("17_emerging", "P100"): "NVIDIA GPU model name (Tesla P100), used as a product name",
    ("17_emerging", "ROSS"): "company name (ROSS Intelligence), a party in a court case, not an acronym",
    ("17_emerging", "BRAVO"): "name of a ballot-polling audit method (Lindeman, Stark, and Yates, 2012), used as a proper name like a tool name",
    ("17_emerging", "EVT"): "part of the workshop name EVT/WOTE in a reference entry",
    ("17_emerging", "USEC"): "name of the Symposium on Usable Security and Privacy in a reference entry",
    ("17_emerging", "CSAM"): "part of a cited article title (child sexual abuse material)",
    ("17_emerging", "M7"): "OWASP Mobile Top 10 item number in a cited title",
    ("17_emerging", "ASQC"): "publisher name in a citation (American Society for Quality Control)",
    ("17_emerging", "DNV"): "company name in a reference (DNV, the certification body)",
    ("17_emerging", "LRQA"): "company name in a reference (LRQA, the certification body)",
    ("17_emerging", "TS"): "part of a standard's designation, ISO/IEC TS 27006-2 (Technical Specification)",
    ("17_emerging", "XI"): "Roman numeral, Annex XI of the EU AI Act",
    ("17_emerging", "XII"): "Roman numeral, Annex XII of the EU AI Act",
    ("17_emerging", "GPAI"): "words of a cited paper's title (reference 614)",
    ("17_emerging", "FAccT"): "conference name in a reference, ACM Conference on Fairness, Accountability, and Transparency",
    ("17_emerging", "GSM8k"): "benchmark name, Grade School Math 8K",
    ("17_emerging", "GSM1k"): "benchmark name, Grade School Math 1000",
    ("17_emerging", "C0045"): "MITRE campaign identifier for ShadowRay",
    ("17_emerging", "H100"): "NVIDIA GPU model name, Hopper generation",
    ("17_emerging", "H200"): "NVIDIA GPU model name, Hopper generation",
    ("17_emerging", "B200"): "NVIDIA GPU model name, Blackwell generation",
    ("17_emerging", "B300"): "NVIDIA GPU model name, Blackwell generation",
    ("17_emerging", "HGX"): "NVIDIA server platform name",
    ("17_emerging", "NCCads"): "Azure virtual machine series name",
    ("17_emerging", "NVLink"): "NVIDIA GPU interconnect product name",
    ("17_emerging", "CUDA"): "NVIDIA computing platform name",
    ("17_emerging", "DDR4"): "memory standard name, fourth-generation double data rate",
    ("17_emerging", "DDR5"): "memory standard name, fifth-generation double data rate, spelled out at first use",
    ("08_scanning", "HPE"): "company name, Hewlett Packard Enterprise",
    ("08_scanning", "TYPO3"): "product name, an open-source content management system",
    ("17_emerging", "FedPer"): "method name of Arivazhagan and colleagues, federated personalization layers",
    ("17_emerging", "FedRep"): "method name of Collins and colleagues, federated representation learning",
    ("11_network_defense", "SAD"): "attack name SAD DNS (Side-channel AttackeD DNS), used as a proper name",
    ("11_network_defense", "DNSKEY"): "DNSSEC record type mnemonic",
    ("11_network_defense", "RRset"): "DNS term for a resource record set, defined in the text",
    ("11_network_defense", "LeET"): "part of a paper title written in mixed case",
    ("03_networking", "CISPA"): "institution name, the CISPA Helmholtz Center for Information Security",
    ("03_networking", "CNN"): "the news network, named as a site that Dyn's outage disrupted",
    ("11_network_defense", "SecurID"): "product name, RSA SecurID hardware tokens",
    ("02_cryptography", "EAV"): "the security notion EAV-secure, defined in place as security against an eavesdropper",
    ("02_cryptography", "CESG"): "the UK agency name in a 1973 report citation",
    ("appendix_i", "WEP"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "DNP3"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "IGMP"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "LLMNR"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "OSPF"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "PPTP"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "AMQP"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "IRC"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "L2TP"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "PPP"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "RTSP"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "SCTP"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "SIP"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "TACACS"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "TFTP"): "a protocol reference; the table row below each section intro gives the full name",
    ("appendix_i", "VRRP"): "a protocol reference; the table row below each section intro gives the full name",
}

# Appendix G is generated by scripts/gen_wordcounts.py from the other chapters' section titles.
# Editing it would be undone by the next build, and the acronyms in it are reflections of headings
# that are fixed at their source.
GENERATED = {"appendix_g"}

# Terms the book uses that the deck corpus never had, so the reviewed table never classified them.
# Each is the expansion the book itself now gives, in Appendix B or at first use, which is what makes
# the matcher able to see it: several of these are not derivable from their letters by any rule
# (V2X, CCA1, RIPE NCC), and the rest are here so that one file states what the book means by them.
BOOK_EXPANSIONS = {
    "SME": "small or medium-sized enterprise",
    "UC": "universal composability",
    "CTF": "capture the flag",
    "GDB": "GNU debugger",
    "PCAP": "packet capture",
    "MPC": "multi-party computation",
    "SGX": "software guard extensions",
    "V2X": "vehicle-to-everything",
    "HVAC": "heating, ventilation, and air conditioning",
    "RAG": "retrieval-augmented generation",
    "DARPA": "defense advanced research projects agency",
    "DTLS": "datagram transport layer security",
    "LWE": "learning with errors",
    "SLSA": "supply-chain levels for software artifacts",
    "CaMeL": "capabilities for machine learning",
    "AIVSS": "ai vulnerability scoring system",
    "TAXII": "trusted automated exchange of intelligence information",
    "VEX": "vulnerability exploitability exchange",
    "LiRA": "likelihood ratio attack",
    "UAC": "user account control",
    "GF": "galois field",
    "DIE": "distributed, immutable, ephemeral",
    "CCA1": "non-adaptive chosen-ciphertext attack",
    "CCA2": "adaptive chosen-ciphertext attack",
    "RIPE": "reseaux ip europeens",
    "NCC": "network coordination centre",
    "APNIC": "asia-pacific network information centre",
    "LACNIC": "latin american and caribbean network information centre",
    "AFRINIC": "african network information centre",
    "ARIN": "american registry for internet numbers",
    "RIR": "regional internet registry",
    "OPC": "open platform communications",
    "DNP3": "distributed network protocol 3",
    "PFDavg": "average probability of failure on demand",
    "HDD": "hard disk drive",
    "SSD": "solid-state drive",
    "AXFR": "authoritative full zone transfer",
    "COPPA": "children's online privacy protection act",
    "OECD": "organisation for economic co-operation and development",
    "FERPA": "family educational rights and privacy act",
    "HEW": "health, education, and welfare",
    "NYCRR": "new york codes, rules and regulations",
    "CCDC": "collegiate cyber defense competition",
    "NCL": "national cyber league",
    "SEHOP": "structured exception handler overwrite protection",
    "PKCS": "public-key cryptography standards",
    "CFRG": "crypto forum research group",
    "SEV": "secure encrypted virtualization",
    "DOCSIS": "data over cable service interface specification",
    "QAM": "quadrature amplitude modulation",
    "PID": "process identifier",
    "SPN": "service principal name",
    "MSA": "mandatory security assessment",
    "CPS": "cyber-physical system",
    "SBOM": "software bill of materials",
    "FIM": "file integrity monitoring",
    "UEBA": "user and entity behavior analytics",
    "AIBOM": "ai bill of materials",
    "LoRA": "low-rank adaptation",
    "QLoRA": "quantized low-rank adaptation",
    "NFKC": "normalization form kc",
    "NFKD": "normalization form kd",
    "AVID": "ai vulnerability database",
    "MLOps": "machine learning operations",
    "OpenSSF": "open source security foundation",
    "PyRIT": "python risk identification tool",
    "SPIFFE": "secure production identity framework for everyone",
    "SPIRE": "spiffe runtime environment",
    "LIME": "local interpretable model-agnostic explanations",
    "SHAP": "shapley additive explanations",
    "SISA": "sharded, isolated, sliced, and aggregated",
    "PASTA": "process for attack simulation and threat analysis",
    # Letter-substitution acronyms, which no initials rule reaches: the X in XMPP is "extensible",
    # the X in XSS is "cross", the 2 in C2 is "to".
    "XMPP": "extensible messaging and presence protocol",
    "PKCE": "proof key for code exchange",
    "SASL": "simple authentication and security layer",
    "AH": "authentication header",
    "ESP": "encapsulating security payload",
    "IKE": "internet key exchange",
    "KRACK": "key reinstallation attack",
    "PMKID": "pairwise master key identifier",
    "SAE": "simultaneous authentication of equals",
    "RADSEC": "radius over tls",
    "NSEC": "next secure record",
    "NTS": "network time security",
    "MTA": "mail transfer agent",
    "MACsec": "media access control security",
    "PKINIT": "public key cryptography for initial authentication in kerberos",
    "PXE": "preboot execution environment",
    "PAP": "password authentication protocol",
    "CHAP": "challenge-handshake authentication protocol",
    "BGPsec": "border gateway protocol security",
    "HPACK": "header compression for http/2",
    "PSK": "pre-shared key",
    "VoIP": "voice over ip",
    "WebRTC": "web real-time communication",
    "VNC": "virtual network computing",
    "CIFS": "common internet file system",
    "BEP": "bittorrent enhancement proposal",
    "CoAP": "constrained application protocol",
    "SMTPS": "smtp over tls",
    "LDAPS": "ldap over tls",
    "POP3S": "pop3 over tls",
    "RFB": "remote framebuffer",
    "STP": "spanning tree protocol",
    "ROA": "route origin authorization",
    "RPKI": "resource public key infrastructure",
    "UPnP": "universal plug and play",
    "mDNS": "multicast dns",
    "NBT": "netbios over tcp/ip",
    "CSWSH": "cross-site websocket hijacking",
    "EAPOL": "eap over lan",
    "IMAPS": "imap over tls",
    "ATA": "at attachment",
    "RST": "reset",
    "WPS": "wi-fi protected setup",
    "SRTP": "secure real-time transport protocol",
    "RTP": "real-time transport protocol",
    "BPDU": "bridge protocol data unit",
    "DTP": "dynamic trunking protocol",
    "SCSI": "small computer system interface",
    "SSDP": "simple service discovery protocol",
    "HSTS": "http strict transport security",
    "POP3": "post office protocol version 3",
    "EUF": "existential unforgeability",
    "SUF": "strong unforgeability",
    "CMA": "chosen-message attack",
    "CCM": "counter with cbc-mac",
    "ORAM": "oblivious ram",
    "XTS": "tweaked codebook mode with ciphertext stealing",
    "E2EE": "end-to-end encryption",
    "EMV": "europay mastercard and visa",
    "CPIR": "computational pir",
    "IMDS": "instance metadata service",
    "iSCSI": "internet small computer systems interface",
    "RTOS": "real-time operating system",
    "OEM": "original equipment manufacturer",
    "SVM": "support vector machine",
    "LSTM": "long short-term memory",
    "BSM": "basic safety message",
    "SQS": "simple queue service",
    "SNS": "simple notification service",
    "ReLU": "rectified linear unit",
    "ATLAS": "adversarial threat landscape for artificial-intelligence systems",
    "RPM": "revolutions per minute",
    "SNI": "server name indication",
    "SWD": "serial wire debug",
    "eMMC": "embedded multimediacard",
    "CMM": "coordinate measuring machine",
    "LGPL": "lesser general public license",
    "SDK": "software development kit",
    "LVM": "logical volume manager",
    "SSID": "service set identifier",
    "IPAM": "ip address management",
    "OFDMA": "orthogonal frequency-division multiple access",
    "MIMO": "multiple input multiple output",
    "MU": "multi-user",
    "MX": "mail exchange",
    "GPON": "gigabit passive optical network",
    "NOP": "no-operation",
    "SMT": "satisfiability modulo theories",
    "BSS": "block started by symbol",
    "UAF": "use-after-free",
    "WinRM": "windows remote management",
    "AST": "abstract syntax tree",
    "PAC": "pointer authentication codes",
    "BSD": "berkeley software distribution",
    "SR": "supply chain risk management",
    "SeBIS": "security behavior intentions scale",
    "NIS2": "network and information security",
    "DORA": "digital operational resilience act",
    "BaFin": "federal financial supervisory authority",
    "PW": "produce well-secured software",
    "MVCC": "multiversion concurrency control",
    "XXE": "xml external entity",
    "IAST": "interactive application security testing",
    "RASP": "runtime application self-protection",
    "CDO": "chief data officer",
    "COO": "chief operating officer",
    "ACK": "acknowledgment",
    "RCODE": "response code",
    "STUN": "session traversal utilities for nat",
    "VRF": "virtual routing and forwarding",
    "WDAC": "windows defender application control",
    "ZTA": "zero trust architecture",
    "MBAP": "modbus application protocol",
    "NCCIC": "national cybersecurity and communications integration center",
    "MES": "manufacturing execution system",
    "MMS": "manufacturing message specification",
    "ERP": "enterprise resource planning",
    "BES": "bulk electric system",
    "NRC": "nuclear regulatory commission",
    "FERC": "federal energy regulatory commission",
    "SL": "security level",
    "XAI": "explainable ai",
    "CNN": "convolutional neural network",
    "DRAM": "dynamic random-access memory",
    "APFS": "apple file system",
    "ACPO": "association of chief police officers",
    "EXIF": "exchangeable image file format",
    "LSB": "least-significant-bit",
    "ROP": "return-oriented programming",
    "PIE": "position independent executable",
    "CPRA": "california privacy rights act",
    "DSAR": "data subject access request",
    "LGPD": "lei geral de protecao de dados",
    "PIPEDA": "personal information protection and electronic documents act",
    "PIPL": "personal information protection law",
    "POPIA": "protection of personal information act",
    "EEA": "european economic area",
    "GLBA": "gramm-leach-bliley act",
    "QSA": "qualified security assessor",
    "C2PA": "coalition for content provenance and authenticity",
    "FALCPA": "food allergen labeling and consumer protection act",
    "COSE": "cbor object signing and encryption",
    "CBOR": "concise binary object representation",
    "GRC": "governance, risk and compliance",
    "BSIMM": "building security in maturity model",
    "CLASP": "comprehensive, lightweight application security process",
    "SAMM": "software assurance maturity model",
    "SDL": "security development lifecycle",
    "NIDPS": "network-based intrusion detection and prevention system",
    "HIDPS": "host-based intrusion detection and prevention system",
    "RID": "relative identifier",
    "SID": "security identifier",
    "DDP": "distributed data parallel",
    "SEO": "search engine optimization",
    "SNARK": "succinct non-interactive argument of knowledge",
    "STARK": "scalable transparent argument of knowledge",
    "ASIC": "application-specific integrated circuit",
    "RNG": "random number generator",
    "KPI": "key performance indicator",
    "TTP": "tactics, techniques, and procedures",
    "IL": "intermediate language",
    "ISN": "initial sequence number",
    "RAT": "remote access trojan",
    "SCTP": "stream control transmission protocol",
    "UID": "user identifier",
    "LFT": "layer four traceroute",
    "NIDS": "network-based intrusion detection system",
    "HIDS": "host-based intrusion detection system",
    "NIPS": "network-based intrusion prevention system",
    "HIPS": "host-based intrusion prevention system",
    "NGFW": "next-generation firewall",
    "DREAD": "damage, reproducibility, exploitability, affected users, discoverability",
    "COSO": "committee of sponsoring organizations of the treadway commission",
    "EOL": "end of life",
    "IC3": "internet crime complaint center",
    "AP2": "agent payments protocol",
    "EDGAR": "electronic data gathering, analysis, and retrieval",
    "ISECOM": "institute for security and open methodologies",
    "GPEN": "giac penetration tester",
    "SOA": "selective-opening security",
    "CySA": "cybersecurity analyst",
    "AFRINIC": "african network information centre",
    # Added after a full audit, November 2026; each read in context.
    "OMAC": "One-Key CBC-MAC",
    "UAPI": "Userspace API",
    "ARX": "add-rotate-XOR",
    "FP16": "16-bit floating point",
    "FP8": "8-bit floating point",
    "FP4": "4-bit floating point",
    "INT4": "4-bit integer",
    "GSAR": "General Services Administration Acquisition Regulation",
}

EXPANSIONS = {}
LITERAL = set()
for _p in TABLE_PATHS:
    if os.path.exists(_p):
        _t = json.load(open(_p))
        LITERAL = set(_t.get("literal", []))
        ALLOW |= LITERAL
        # Some acronyms are not derivable from their letters at all: C2 is a numeronym for command
        # and control, and the X in XSS stands in for "cross". Comparing against the expansion the
        # table already states is simpler and more honest than inventing a rule for each pattern.
        EXPANSIONS = {k: v.lower() for k, v in _t.get("expand", {}).items()}
        TABLE_USED = _p
        break
else:
    TABLE_USED = None
EXPANSIONS.update({k: v.lower() for k, v in BOOK_EXPANSIONS.items() if k not in LITERAL})


# ---------------------------------------------------------------------------------- text handling

FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
TABLE_FENCE = re.compile(r"^\s{0,3}`{3,}\{(?:table|list-table)\}\s*(.*)$")
INLINE_CODE = re.compile(r"(`+)(?:(?!\1).)*?\1", re.S)
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
HTML_TAG = re.compile(r"</?[A-Za-z][^>]*>")
URL = re.compile(r"(?:https?|ftp)://\S+")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
MATH_BLOCK = re.compile(r"\$\$.*?\$\$", re.S)
MATH_INLINE = re.compile(r"\$[^$\n]{1,200}\$")
MYST_ROLE = re.compile(r"\{[a-z-]+\}`[^`]*`")
# Identifiers that are names, not acronyms. Removing them is cheaper and safer than teaching the
# matcher about every numbering scheme in the corpus.
IDENTIFIER = re.compile(
    r"\b(?:CVE-\d{4}-\d+"
    r"|CWE-\d+"
    r"|T\d{4}(?:\.\d{3})?"          # MITRE ATT&CK technique
    r"|TA\d{4}"                     # MITRE tactic
    r"|M\d{4}"                      # MITRE mitigation
    r"|S\d{4}"                      # MITRE software
    r"|G\d{4}"                      # MITRE group
    r"|A\d{2}:\d{4}"                # OWASP category with year
    r"|API\d{1,2}:\d{4}"
    r"|MS\d{2}-\d{3}"               # Microsoft bulletin
    r"|RFC\s?\d+"
    r"|ISO/?IEC\s?\d+"
    r"|SP\s?800-\d+[A-Za-z0-9-]*"
    r")\b")
# A CVSS vector is one indivisible string. `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` reads as eight
# unexpanded acronyms and is in fact the exact text an exercise asks students to interpret.
CVSS_VECTOR = re.compile(r"(?:CVSS:[0-9.]+/)?(?:[A-Z]{1,2}:[A-Z]/){2,}[A-Z]{1,2}:[A-Z]")
# Windows registry paths, environment variables, and Windows API names in prose.
REGISTRY = re.compile(r"\bHKEY_[A-Z_]+(?:\\[^\s]*)?")
WINPATH = re.compile(r"\b[A-Za-z]:\\[^\s]*")
POSIXPATH = re.compile(r"(?<![\w.])/(?:etc|usr|var|proc|sys|opt|bin|sbin|dev|tmp|home)/[^\s,;)]*")


def strip_fences(text):
    """Drop fenced code blocks, keeping line structure so nothing else shifts.

    MyST `:::` directives are prose containers (note, warning, admonition) and are kept; only
    backtick and tilde fences are code. The one exception is a {table} or {list-table} directive,
    which wraps a captioned table: its caption and cells are prose, and only its option lines
    (:name: and the like) are dropped.
    """
    out, fence, table = [], None, False
    for line in text.split("\n"):
        m = FENCE.match(line)
        if fence is None:
            if m:
                fence = m.group(1)[0] * 3
                t = TABLE_FENCE.match(line)
                table = bool(t)
                out.append(" " * t.start(1) + t.group(1) if t else " " * len(line))
                continue
            out.append(line)
        else:
            if m and m.group(1)[0] * 3 == fence:
                fence, table = None, False
                out.append(" " * len(line))
            elif table and not line.startswith(":"):
                out.append(line)
            else:
                out.append(" " * len(line))
    return "\n".join(out)


def blank(m):
    return " " * (m.end() - m.start())


def prose(text):
    """The text with every non-prose region blanked out, character offsets preserved."""
    text = strip_fences(text)
    for pat in (HTML_COMMENT, MATH_BLOCK, MATH_INLINE, MYST_ROLE, INLINE_CODE, URL, LINK_TARGET,
                CVSS_VECTOR, IDENTIFIER, REGISTRY, WINPATH, POSIXPATH, HTML_TAG):
        text = pat.sub(blank, text)
    return text


def cell_texts(path):
    """(cell index, prose text) for every markdown cell of a notebook, or one entry for a .md."""
    if path.endswith(".ipynb"):
        nb = json.load(open(path))
        return [(i, prose("".join(c["source"])))
                for i, c in enumerate(nb["cells"]) if c["cell_type"] == "markdown"]
    return [(0, prose(open(path, encoding="utf-8").read()))]


# ------------------------------------------------------------------------------------- expansion

# Accented letters are part of a word: without them "Reseaux IP Europeens" tokenizes as R, seaux,
# IP, Europ, ens and RIPE never matches its own expansion.
TOKEN = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9'/-]+")


def tokenize(text):
    return TOKEN.findall(text)


def initials(tokens, skip=True):
    """Initial letters of a run of words, splitting on hyphen and slash.

    `skip` drops joining words, which is what makes "Authenticated Encryption with Associated Data"
    give AEAD. But a whole family of acronyms takes its letters FROM those words: separation of
    duties is SoD, software as a service is SaaS. So callers try it both ways.
    """
    out = []
    for w in tokens:
        if skip and w.lower() in SKIP_WORDS:
            continue
        for part in re.split(r"[-/]", w):
            if part:
                out.append(part[0].upper())
    return "".join(out)


def loose_match(words, acr):
    """True if `words` reads as an expansion of `acr` that is not a strict initialism.

    ECB is electronic codebook, where the C and the B are both inside the second word, and CTR is
    simply counter. So a weaker test: the acronym's letters appear in order across the phrase,
    anchored at both ends. Both anchors matter; without them almost any short phrase beginning with
    the right letter matches something.
    """
    if not words or not acr:
        return False
    acr = acr.upper()
    if words[0][0].upper() != acr[0]:
        return False
    letters = "".join(words).upper()
    tail_start = len(letters) - len(words[-1])
    pos = -1
    for k, ch in enumerate(acr):
        pos = letters.find(ch, pos + 1)
        if pos < 0:
            return False
        if k == len(acr) - 1 and pos < tail_start:
            return False
    return True


def norm(s):
    """Lower case, accents dropped, hyphens and slashes to spaces, whitespace collapsed.

    So that "cross site scripting", "cross-site scripting" and "Cross-Site Scripting" are one
    phrase. The table stores one spelling; the book uses several. Accents are dropped because RIPE
    stands for Reseaux IP Europeens, which the book spells properly and a plain-ASCII table does not.
    """
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[-/,]", " ", s)).strip()


def matches(run, acr, loose=True):
    up = acr.upper()
    # An acronym is not its own expansion. Without this, the loose rule reported the learning
    # objective "(ECB, CBC, CFB, OFB, CTR, GCM) ... why ECB is insecure" as expanding ECB, because
    # the letters of ECB do appear in order inside the token ECB. Four of the six modes on that line
    # passed the check for that reason alone, and the line expands none of them.
    for w in run:
        for part in re.split(r"[-/]", w):
            if part.upper() == up:
                return False
    if initials(run) == up or initials(run, skip=False) == up:
        return True
    # The loose rule (letters in order, anchored at both ends) is the weakest of the three, so it is
    # only allowed on a run of ordinary words sitting right against the acronym. Unanchored, it read
    # "of operation ECB" as an expansion of OFB.
    if loose and not any(w.isupper() or is_mixed_acronym(w) for w in run) and loose_match(run, acr):
        return True
    known = EXPANSIONS.get(acr) or EXPANSIONS.get(singular(acr))
    if known:
        return norm(" ".join(run)) == norm(known)
    return False


def expanded_at(tokens, i, acr):
    """True if the occurrence at token index `i` carries its expansion on either side.

    The deck version only considered runs touching the acronym, because a slide bullet puts the two
    next to each other. Book prose does not: it writes "the DIE triad, Distributed, Immutable,
    Ephemeral" and "the NICE Framework (the NIST National Initiative for Cybersecurity Education
    Workforce Framework)", where an apposition sits between the letters and the words. So every
    contiguous run inside the window is tried, on both sides.

    A run that matches by chance costs nothing: it means the acronym is treated as already expanded
    and left alone. The expensive error is the opposite one, editing text that did not need it, and
    a looser matcher cannot cause that.
    """
    span = len(acr) + 6
    before, after = tokens[max(0, i - span):i], tokens[i + 1:i + 1 + span]
    for start in range(len(before)):
        for end in range(start + 1, len(before) + 1):
            gap = len(before) - end          # words between the run and the acronym
            if gap <= 3 and matches(before[start:end], acr, loose=(gap == 0)):
                return True
    for start in range(len(after)):
        for end in range(start + 1, len(after) + 1):
            if start <= 3 and matches(after[start:end], acr, loose=(start == 0)):
                return True
    return False


def occurrences(tokens, acr):
    """Indices where the acronym appears, plural or singular, alone or inside a compound.

    A plural has to count, or the first use is missed: chapter 1 writes "Constrained Data Items
    (CDIs)" and then uses CDI on its own later, and a scan that only looked for CDI reported the
    later, unexpanded use as the first one and asked for an expansion the chapter already gives.

    But a fragment of a hyphenated proper name is not a use of that acronym. Chapter 17 names the
    NIST signature standard FN-DSA, and FN is in the table as "false negative", so the scan asked
    the chapter to expand an acronym it never uses. The rule below: if EVERY appearance is as a
    hyphen-joined part of a compound whose neighbor is itself acronym-shaped, the compound is the
    term and the fragment is not. One standalone appearance anywhere puts every occurrence back in
    scope, so this cannot hide a real first use.

    Hyphens only, never slashes. A slash pairs two terms that each stand alone: IDS/IPS is a use of
    both IDS and IPS, and treating it as one name dropped IDS out of the glossary's defined set and
    broke two appendices. A hyphen inside an all-caps compound builds a single name instead.
    """
    found, standalone = [], False
    for i, t in enumerate(tokens):
        pieces = re.split(r"[-/]", t)
        parts = [singular(debase(p)) for p in pieces]
        if singular(debase(t)) == acr:
            found.append(i)
            standalone = True
        elif acr in parts:
            found.append(i)
            hyphen_only = "/" not in t
            neighbors = [p for p, whole in zip(pieces, parts) if whole != acr]
            if not (hyphen_only and any(is_acronym_shaped(p) for p in neighbors)):
                standalone = True
    if found and not standalone:
        return
    for i in found:
        yield i


def expanded_anywhere(tokens, acr):
    return any(expanded_at(tokens, i, acr) for i in occurrences(tokens, acr))


# ------------------------------------------------------------------------------------------ scan

def chapter_files():
    out = []
    for d in sorted(os.listdir(CHAPTERS)):
        full = os.path.join(CHAPTERS, d)
        if not os.path.isdir(full):
            continue
        for f in sorted(os.listdir(full)):
            if f.endswith((".ipynb", ".md")):
                out.append((d, os.path.join(full, f)))
    return out


def glossary_terms():
    """Acronyms Appendix B defines, and acronyms it merely mentions."""
    if not os.path.exists(GLOSSARY):
        return set(), set()
    text = " ".join(t for _, t in cell_texts(GLOSSARY))
    toks = tokenize(text)
    seen = {singular(a) for a in acronyms_in(text)}
    defined = {a for a in seen if expanded_anywhere(toks, a)}
    return defined, seen


def ordinary_words(files):
    """Words the book uses in lower case as ordinary English rather than as acronyms.

    CHECK, TERM, CLASS and SELECT are English; XSS and SIEM are not. Deriving the distinction from
    the book's own vocabulary beats maintaining a stoplist. An acronym-shaped token never votes
    itself into the ordinary vocabulary.

    The first version of this test was "the lower-case spelling appears at least three times", an
    absolute count over whatever set of files the run happened to see. That is not a property of the
    word, it is a property of the run, and it made the scanner's answer depend on how much prose the
    book contained. The same commit measured 0 failures on one run and 20 on another, because a
    truncated file set crossed different thresholds. The identical bug was found and fixed on the
    deck-side copy of this scanner, where scanning one course reported findings that scanning the
    whole corpus did not.

    Two changes, both of which make the answer independent of the size of the scanned set.

    A word is ordinary only if the book uses it in lower case MORE often than in acronym shape. That
    is a ratio, so it holds at nine chapters and at thirty-three: `of`, `from` and `state` outnumber
    OF, FROM and STATE by orders of magnitude, while a lower-case `ntp` inside a config example
    loses to NTP in the prose. Three occurrences are still required, so one stray spelling settles
    nothing on its own.

    And a term the table classifies is never ordinary. acronyms.json is the authoritative judgment
    and a vocabulary heuristic must not overrule it.
    """
    english, shapes = collections.Counter(), collections.Counter()
    for _, path in files:
        for _, text in cell_texts(path):
            for w in tokenize(text):
                if w.isupper() or is_mixed_acronym(w):
                    shapes[w.lower()] += 1
                else:
                    english[w.lower()] += 1
    classified = {k.lower() for k in EXPANSIONS}
    return {w for w, n in english.items()
            if n >= 3 and w not in classified and n > shapes.get(w, 0)}


def scan_chapter(path, ordinary, defined, mentioned, min_uses=1, chapter=""):
    """Findings for one file, as (acronym, uses, first cell, status)."""
    cells = cell_texts(path)
    blob = tokenize(" ".join(t for _, t in cells))
    uses, first_cell = collections.Counter(), {}
    for idx, text in cells:
        for a in acronyms_in(text):
            a = singular(a)
            if a in ALLOW or len(a) < 2 or a.lower() in ordinary:
                continue
            if (chapter, a) in CHAPTER_LITERAL:
                continue
            uses[a] += 1
            first_cell.setdefault(a, idx)
    out = []
    for a, n in uses.items():
        if n < min_uses:
            continue
        hits = list(occurrences(blob, a))
        if not hits:
            continue
        if expanded_at(blob, hits[0], a):
            continue                                    # expanded at first use: passes
        if a in defined:
            continue                                    # glossary defines it: passes
        status = ("LATE" if expanded_anywhere(blob, a) else
                  "GLOSSARY-MENTION" if a in mentioned else "MISSING")
        out.append((a, n, first_cell[a], status))
    return sorted(out, key=lambda r: (r[3] != "MISSING", -r[1], r[0]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", help="substring of the chapter directory name")
    ap.add_argument("--min", type=int, default=1, help="only report acronyms used at least N times")
    ap.add_argument("--json", help="write findings to this path")
    ap.add_argument("--unknown", action="store_true",
                    help="list reported tokens that are in neither table, for adjudication")
    a = ap.parse_args()

    files = chapter_files()
    if TABLE_USED:
        print(f"table: {TABLE_USED}  ({len(EXPANSIONS)} expandable, {len(LITERAL)} literal)")
    else:
        print("WARNING: acronyms.json not found; literal list unavailable, refusing to run")
        return 2

    ordinary = ordinary_words(files)
    defined, mentioned = glossary_terms()
    print(f"{len(files)} files, {len(ordinary)} ordinary words, "
          f"{len(defined)} acronyms defined in Appendix B\n")

    if a.chapter:
        files = [(d, p) for d, p in files if a.chapter.lower() in d.lower()]

    report, grand, unknown = {}, 0, collections.Counter()
    for d, path in files:
        if d == "appendix_b" or d in GENERATED:
            continue
        bad = scan_chapter(path, ordinary, defined, mentioned, a.min, d)
        if not bad:
            continue
        grand += len(bad)
        report[d] = [{"acronym": x[0], "uses": x[1], "first_cell": x[2], "status": x[3],
                      "expansion": EXPANSIONS.get(x[0], "")} for x in bad]
        print(f"  {d}  ({len(bad)})")
        for acr, n, cell, status in bad:
            exp = EXPANSIONS.get(acr, "")
            tag = "" if acr in EXPANSIONS else "  [unclassified]"
            if acr not in EXPANSIONS and acr not in LITERAL:
                unknown[acr] += n
            print(f"      {acr:10s} {n:3d}x  cell {cell:3d}  {status:16s} {exp}{tag}")
        print()

    print(f"{grand} acronym-and-chapter pairs fail the rule")
    if a.unknown and unknown:
        print(f"\n{len(unknown)} tokens in neither table, most used first:")
        for t, n in unknown.most_common():
            print(f"      {t:10s} {n}x")
    if a.json:
        json.dump({"total": grand, "chapters": report}, open(a.json, "w"), indent=1)
        print(f"\nwrote {a.json}")
    return 1 if grand else 0


if __name__ == "__main__":
    sys.exit(main())
