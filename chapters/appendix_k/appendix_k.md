# Appendix J: Course Materials, Coverage Map, and Sample Assignments

This appendix is a resource for instructors. It maps common lecture topics to the chapters that cover them, gives
three ready-to-adapt lecture-module outlines, and lists sample assignments and group projects. It complements
Appendix H (capstone and group-project ideas) and Appendix F (companion code); where the material overlaps, this
appendix cross-references rather than repeats. The outlines and projects are written to be institution-neutral, so
they can be dropped into a syllabus and adjusted to local constraints.

## J.1 Source-Materials Coverage Map

A typical undergraduate ethical-hacking or computer-security course is taught from a sequence of topic lectures.
{ref}`Table J.1 <tbl-appk-coverage>` maps those standard topics to the chapters of this book, so an instructor moving from an existing
slide deck can find the corresponding reading, worked examples, exercises, and labs. It doubles as a coverage
check: every topic in a conventional sequence is treated somewhere in the text.

The topic column names things the way a syllabus or a product datasheet names them, so the abbreviations it
uses are spelled out once here rather than inside the rows: bring your own device (BYOD), customer identity
and access management (CIAM), identity governance and administration (IGA), mobile application management
(MAM), mobile device management (MDM), the Windows Security Account Manager (SAM), Security Assertion Markup
Language (SAML), System for Cross-domain Identity Management (SCIM), Unified Extensible Firmware Interface
(UEFI), and voter-verified paper audit trail (VVPAT). Each is treated in the chapter its row points to.

```{table} Table J.1: Lecture topics of the source materials mapped to chapters
:name: tbl-appk-coverage

| Lecture topic | Book chapter(s) |
|---|---|
| Introduction to ethical hacking; penetration-testing methodology; rules of engagement; the Penetration Testing Execution Standard (PTES) and NIST testing | 6 |
| Professional ethics; the legal system; proper and responsible disclosure | 1, 6, 18 |
| Cryptography: classical ciphers, symmetric and public-key, hashing, signatures, HTTPS and TLS | 2 |
| The OSI model, ports, ARP, DHCP, the TCP handshake; sniffing, Wireshark, session hijacking | 3 |
| Reconnaissance and intelligence gathering; OSINT; Google dorking; log and SIEM review | 7 |
| Port scanning and network mapping; enumeration; OS fingerprinting; vulnerability scanning (Nessus, and the Nmap Scripting Engine, NSE) | 8 |
| Exploitation, Kali and Metasploit; Linux and Windows exploitation; shellcode; passive analysis and reversing | 9, 15 |
| Password cracking; Windows security (SAM, the security identifier (SID) and relative identifier (RID), LM/NTLM, Active Directory, LDAP, NetBIOS, SMB); rootkits | 9, 15 |
| Programming survival skills: C, assembly, gdb, Python for security | 9, 15 |
| Web application attacks: the OWASP Top 10, SQL injection, XSS, Nikto, session flaws | 10 |
| Mobile, wireless, and IoT attacks (wired equivalent privacy or WEP, WPA/WPA2/WPA3, evil twin, deauthentication) | 3, 17, 20 |
| Malware: viruses, worms, trojans, remote access trojans (RATs); antivirus and antimalware; detection methods | 12, 15 |
| Firewalls and their types; intrusion detection and prevention; honeypots and deception | 11, 12 |
| Identity providers versus identity management; federation (SAML, OpenID Connect); the joiner/mover/leaver lifecycle; SCIM provisioning; IGA, PAM, CIAM | 11 |
| Log management: retention tiers, log integrity and chaining, legal hold, evidentiary requirements under PCI DSS, HIPAA, SOX, GDPR | 12, 13, 19 |
| Mobile and BYOD security; MDM, MAM, and containerization; the hardware root of trust (UEFI Secure Boot, TPM, measured boot, remote attestation) | 11 |
| Redundancy engineering: RAID levels and the rebuild window; replication versus backup; the 3-2-1 rule and immutable copies | 5 |
| Hash-function construction pitfalls: Merkle-Damgard length extension and why HMAC is built as it is | 2 |
| Election security and electronic voting: the secret-ballot tension, VVPAT, risk-limiting audits, internet voting, end-to-end verifiability | 17 |
| Cyber warfare and state cyber operations: the effects-based test, the Tallinn Manual, attribution, proportionality, hybrid operations | 20 |
| Physical security and social engineering | 4, 11, 20 |
| Incident response: before, during, and after the attack; "attacks are inevitable" | 14 |
| Virtualization and its security | 17 |
| Capture-the-flag competitions: platforms and tooling | 16 |
| Formal adversary and threat models | Sections 2.25 and 17.4 |
| Companion source code (cryptography, networking, exploitation) | Appendix F, `code/` |
```

### J.1.1 Software Reverse Engineering: A Malware-Analysis Course Map

A common Software Reverse Engineering course is organized around a hands-on malware-analysis textbook and a
fifteen-week laboratory sequence. The mapping below aligns that standard progression to the chapters and sections
of this book, so an instructor using such a syllabus can assign the corresponding reading. It also serves as a
coverage check for the reverse-engineering track (Chapters 9 and 15, with networking analysis from Chapter 3).

{ref}`Table J.2 <tbl-appk-sre>` lists the weekly topics in order, each with the book sections to assign.

```{table} Table J.2: A software reverse engineering course mapped to sections
:name: tbl-appk-sre

| Weekly topic (typical SRE sequence) | Book section(s) |
|---|---|
| What reverse engineering is: discipline, domains, law, and careers | 15.6 |
| How software is built; toolchains, artifacts, and malware versus software | 15.5, 15.1 |
| Basic static techniques | 15.10, 15.11 |
| Malware analysis in virtual machines (safe lab) | 15.8, 15.7 |
| Basic dynamic analysis | 15.27, 15.11 |
| x86 assembly and IDA Pro | 9.8, 15.17, 15.21 |
| C code in assembly; malicious Windows programs | 15.17, 15.18 |
| Debugging and OllyDbg/x64dbg | 9.12, 15.27, 15.21 |
| Malware behavior | 15.31 through 15.35 |
| Covert launching and data encoding | 15.25, 15.24 |
| Network signatures and anti-disassembly | 15.44, 15.26 |
| Anti-debugging | 15.26, 15.21 |
| Anti-virtual-machine techniques | 15.26 |
| Packers and unpacking; shellcode analysis | 15.12, 15.27, 9.19 |
| C++ analysis | 15.19 |
| 64-bit malware | 15.17, 15.30 |
| Linux-only analysis workflow (pev, gdb, edb, crackmes) | 15.23, 15.30 |
| AI-assisted reverse engineering | 15.28 |
| Competitive practice: the CTF reverse engineering category | 16.5, 16.4 |
| Final project: analyze real-world malware | 15.39, 15.40, 15.37, 15.46 |
```

The standard reference for such a course is Sikorski and Honig's *Practical Malware Analysis* (No Starch Press,
2012), and a concise scholarly overview is Cipresso and Stamp's "Software Reverse Engineering" chapter in the
*Handbook of Information and Communication Security* (Springer, 2010).

### J.1.2 Three Systems- and Network-Security Course Maps

Three further course maps align this book to a twelve-week sequence for an introductory computer-security course,
a Security+ oriented advanced network-security course, and an advanced systems-security course. Each row is one
weekly lecture in the order a syllabus would teach it, so an instructor can assign the corresponding reading. The
sequences are institution-neutral and pair one graded midterm, one final, and one semester-long group research
project.

{ref}`Table J.3 <tbl-appk-intro-security>` gives the map for Introductory Computer Security.

```{table} Table J.3: Introductory Computer Security mapped to chapters
:name: tbl-appk-intro-security

| Weekly lecture | Book chapter(s) | Sections to start with |
|---|---|---|
| Security overview and cryptographic tools | 1, 2 | 1.2 through 1.4, 2.5 through 2.8, 2.10 (counting keys), 2.11, 2.14 |
| User authentication and access control | 11, 1, 2 | 11.18, 11.20 (authorization models), 1.12, 2.9 (salted password storage) |
| Denial-of-service attacks, intrusion detection, and honeypots | 3, 12 | 3.13 through 3.17, 12.1 through 12.4, 12.18 |
| Malicious software and countermeasures | 15, 4 | 15.1 through 15.4, 15.48, 4.7 (spam and malspam) |
| Software security: buffer overflows and safe coding | 9, 10 | 9.2, 9.9, 9.11, 9.15, 9.16, 10.5 (input at a trust boundary) |
| Operating-system security and human-resources security | 11, 19 | 11.24 through 11.27, 19.24, 19.25 |
| Application security: OWASP Top 10, sessions, TLS, SSH | 10, 2 | 10.4, 10.11 through 10.14, 2.15 |
| Browser attacks and web security principles | 10 | 10.1 through 10.3, 10.9, 10.10, 10.15 through 10.17 |
| Database security and SQL injection | 10, 19 | 10.7, 10.8, 10.19 through 10.23 |
| Security development methodologies: the Security Development Lifecycle (SDL), the Comprehensive, Lightweight Application Security Process (CLASP), the Software Assurance Maturity Model (SAMM), and the Building Security In Maturity Model (BSIMM) | 10, 19 | 10.29 through 10.31 |
| IT security management and risk assessment | 5, 19 | 5.3, 5.5 through 5.8, 5.11, 19.8 |
| Cloud security, IoT, electronic voting, and cyber warfare | 17, 20, 18 | 17.12, 17.14, 17.16, 20.9 |
```

{ref}`Table J.4 <tbl-appk-network-security>` gives the map for Advanced Network Security, oriented to CompTIA Security+.

```{table} Table J.4: Advanced Network Security mapped to chapters
:name: tbl-appk-network-security

| Weekly lecture | Book chapter(s) | Sections to start with |
|---|---|---|
| Introduction to security and access-control models | 1, 11 | 1.2, 1.6, 11.20 |
| Threats: malware, social engineering, and application attacks | 4, 15, 10 | 4.4, 4.6, 15.1 through 15.3, 10.6 |
| Identifying and mitigating threats | 4, 9 | 4.12, 9.2, 9.33, 8.11, 8.15 (reading a CVSS score) |
| Policies, network plans, risk management, and incident response | 5, 19, 14 | 19.6, 11.29 (the manageable network plan), 5.4 through 5.7, 5.13, 14.3, 14.26 |
| Physical security, tailgating, and breaking into a system | 4, 11 | 4.8, 11.24 |
| Cryptography | 2 | 2.5 through 2.8, 2.10, 2.11, 2.14 through 2.16 |
| Denial of service, DNS attacks, and firewalls | 3, 11 | 3.10, 3.13 through 3.17, 11.1 through 11.3, 11.6, 11.11 |
| Virtual private networks | 11, 2 | 11.12, 2.15 |
| Zero trust, network access control, and enterprise wireless | 11, 3 | 11.23, 11.17, 3.12 |
| Securing network devices and file-server security | 3, 11 | 11.8, 11.9, 11.17, 11.28 |
| Web application attacks, browsers, and wireless security | 10, 3 | 10.4, 10.7, 10.9, 10.15, 3.9, 3.12 |
| Data defenses: redundancy, backup, and file encryption | 5, 2, 11 | 5.13, 2.18, 2.19 |
| Assessment and audit techniques, penetration testing, and log management | 6, 8, 12 | 6.5, 6.7, 6.15, 8.11, 12.7, 19.13 |
```

{ref}`Table J.5 <tbl-appk-systems-security>` gives the map for Advanced Systems Security.

```{table} Table J.5: Advanced Systems Security mapped to chapters
:name: tbl-appk-systems-security

| Weekly lecture | Book chapter(s) | Sections to start with |
|---|---|---|
| Access controls and the identity-management life cycle | 11 | 11.17, 11.18, 11.20 through 11.22 (roles, trust, and an access review) |
| Security concepts and asset management | 1, 5 | 1.2, 1.6, 5.4 (data lifecycle and sanitization) |
| Documenting and operating controls; change and patch management | 19, 11 | 19.6, 19.13 (audit findings and a maturity score), 11.29 (asset life cycle, change requests, and patch delays) |
| Risk management | 5 | 5.5 through 5.7 (with the break-even point in 5.6), 5.9 (one system through the Risk Management Framework (RMF), and how an assessor checks a control), 5.11 (layers in numbers, and what each control is worth), 5.13 (recovery objectives and disk parity), 5.14 (service levels) |
| Security assessment activities | 6, 8 | 8.3, 8.10 (looked up or asked), 8.11 (credentialed scans), 8.15 (exposure in machine-days) |
| Monitoring systems and security analytics | 12 | 12.2 (thresholds), 12.6, 12.7 (a central log server and SIEM sizing), 12.10 and 12.11 (scores, rules in order, and two logs compared), 12.12 (flow records and sampling), 12.16, 12.21 (coverage) |
| Cryptography and key management | 2 | 2.9 (the cost of a password hash, and what an encrypted file stores), 2.17 (key management, the states of a key, and rotation), 2.26 (what the rules ask of cryptography) |
| Network and communications security | 3, 9, 11 | 3.5 (converged communications), 9.37 (Kerberos and the life of a ticket), 11.2, 11.6, 11.17, 11.30 (fail open and fail closed) |
| Endpoint device security: host-based intrusion detection systems (HIDS), TPM, and mobile device management | 11, 15 | 11.24, 15.31 (isolation against encryption speed) |
| Cloud security | 17, 18 | 17.12 (configuration and permissions), 18.2 (jurisdiction and contracts) |
| Data-warehouse and big-data security | 10, 17 | 10.8 (injection in SQL, LDAP, and XPath), 10.18 (authorization in an API), 10.19, 17.13 |
| Software-defined networks, clustering, and virtualization | 11, 17 | 11.10 (flow tables, rule counts, failover, and spare capacity), 17.10, 17.12 (running virtual machines) |
```

## J.2 Sample Lecture Modules

The three outlines below are complete single-topic modules distilled to their teaching structure. Each can be
delivered as one or two lectures and pairs with the chapter noted.

### J.2.1 Social Engineering and the Human Attack Surface (pairs with Chapter 4)

A module on why humans, not technology, remain the most consistently exploited attack surface.

1. The unpatchable vulnerability. Modern attackers increasingly log in with stolen credentials and manipulated
   approvals rather than breaking in; the user becomes the attack vector, and one click or approval can nullify
   expensive technical defenses.
2. The cognitive science of the attack. Humans rely on mental shortcuts (heuristics) to function; social
   engineering is engineered to exploit them. Introduce dual-process thinking (fast, automatic System 1 versus
   slow, analytical System 2) and how attackers keep victims in System 1 through urgency and emotion.
3. The levers of influence. Authority, urgency, scarcity, social proof, reciprocity, and fear, with a worked
   example of each in a phishing or pretexting lure.
4. Attack forms. Phishing and spear phishing, vishing and smishing, pretexting, baiting, and business email
   compromise (Section 4 and Section 14 for the incident-response side).
5. Building resilient systems. Because human error is inevitable, design for it: verification workflows,
   out-of-band approval for high-risk actions, least privilege, and phishing-resistant multi-factor
   authentication, plus a culture in which reporting a mistake is safe.

### J.2.2 Ethical Hacking Foundations (pairs with Chapters 1, 5, and 6)

An opening module that establishes vocabulary and mindset before any hands-on work.

1. The CIA triad. Confidentiality, integrity, and availability as the goals every control ultimately serves,
   each with a concrete breach example.
2. The DAD triad. Disclosure, alteration, and destruction as the attacker's mirror image of CIA, defining what a
   malicious actor is trying to achieve.
3. The anatomy of an attack. Vulnerability (the weakness), threat (the danger), and exploit (the mechanism), the
   vocabulary used throughout the book, tied to the risk material of Chapter 5.
4. Authorization and ethics first. Rules of engagement, scope, written authorization, and responsible
   disclosure, so that every later technique is practiced legally (Chapter 6).
5. The attacker's process. A preview of the reconnaissance, scanning, exploitation, and post-exploitation
   sequence developed in Chapters 7 through 9.

### J.2.3 Intrusion Detection and Prevention Systems (pairs with Chapters 11 and 12)

A module on the security-monitoring stack and where each component fits.

1. Why dedicated security devices exist, and how they fit a defense-in-depth strategy.
2. The monitoring stack. Distinguish SIEM, SOAR, XDR, and EDR and place each in the workflow of a security
   operations center (Section 12).
3. The kill chain. Walk the seven stages of the Lockheed Martin Cyber Kill Chain and identify a defensive
   opportunity at each, connecting to MITRE ATT&CK (Section 12).
4. IDS versus IPS. Detection versus prevention, and passive (out-of-band) versus inline deployment and its
   tradeoffs.
5. Sensor placement. Network-based (NIDPS, a network-based intrusion detection and prevention system) versus host-based intrusion detection and prevention system (HIDPS) sensors, and centralized versus distributed
   control strategies.
6. Detection methods. Signature-based, anomaly-based, stateful-protocol, and log-file analysis, with their
   respective strengths and blind spots, plus trap-and-trace and deception (honeypots).

## J.3 Sample Assignments and Group Projects

The main chapters of the introductory course end with practice material in the order of their topics: practice questions,
worked exercises, guided labs, and, in ten chapters, report assignments. These parts have answers, and an answer stays hidden
until the reader opens it. Practice questions and guided labs of the advanced network-security course follow them in Chapters 1 through 15, 18, and 19.

The projects below are build-oriented and suit teams of two to four students over several weeks. They
deliberately span offense and defense and map to specific chapters; Appendix H offers additional capstone ideas.
Each should be performed only against systems the team owns or is explicitly authorized to test, in an isolated
lab (Chapter 6).

1. Modern phishing simulation and human-risk analysis. Run a multi-stage, controlled phishing campaign against a
   consenting test population: gather OSINT to craft believable lures (Chapter 7), host email templates and a
   spoofed landing page in a contained environment, capture interactions, then compute a phish rate and correlate
   lure sophistication with susceptibility. Tools: an open-source simulation platform (for example GoPhish),
   theHarvester or Maltego. Pairs with Chapters 4 and 14.

2. Mobile or web API vulnerability scanner. Focus on broken access control, especially insecure direct object
   references: intercept client-server traffic with a proxy, then script the systematic modification of object
   identifiers (for example incrementing a user id) to test for horizontal and vertical privilege escalation.
   Deliver a Python tool that automates the parameter injection and reports findings. Pairs with Chapter 10.

3. Automated web-application fuzzer. Build a tool that sends malformed and boundary-case input to a target
   application, monitors responses for errors and crashes, and logs candidate vulnerabilities. Cover mutation
   and generation fuzzing and boundary-value analysis. Tools: Python (requests, a fuzzing library), optionally an
   intercepting proxy. Pairs with Chapters 9 and 10.

4. Network protocol analyzer and sniffer. Develop a capture-and-decode tool that reads live traffic and parses
   packet structure, then extracts security-relevant indicators (credentials in the clear, suspicious
   destinations). Tools: Python (Scapy, libpcap) or C/C++ (libpcap). Pairs with Chapters 3 and 12.

5. Host-based intrusion-detection prototype. Instrument a host to collect process, file, and registry events and
   apply simple signature and anomaly rules to flag suspicious behavior, then measure the true- and false-positive
   rates on benign and malicious activity (Section 12). Pairs with Chapters 12 and 13.

## J.4 Guided Labs by Chapter

The chapters contain 69 guided labs with complete answers, after the practice questions of each chapter. They need a Linux machine, and most of them
need no administrator rights and no network. {ref}`Table J.6 <tbl-appk-guided-labs>` lists them, so an instructor can assign one next to the reading. The organizations and
people in the labs are invented. Because the answers are printed, change the data or the numbers before you use a lab for a grade. The last part of each long lab gives a second case for that purpose.

```{table} Table J.6: Guided labs with answers, by chapter
:name: tbl-appk-guided-labs

| Chapter | Labs |
|---|---|
| 1 | 1. Proving the Security Properties on a Real Machine; 2. Threat, Vulnerability, or Risk?; 3. Placing Eight Controls; 4. Building One Control of Every Function |
| 2 | 1. Telling Encoding, Hashing, and Encryption Apart at the Keyboard; 2. Read a Stored Password Hash; 3. Building a Chain of Trust and Watching Electronic Codebook (ECB) Leak; 4. Build a Certificate Chain and Use It; 5. Encrypt a File at Rest |
| 3 | 1. Simulating State Exhaustion and Doing the DDoS Arithmetic; 2. Map an Incident Across the Layers; 3. Filling a CAM Table and Rewriting a Header; 4. Read a Wireless Capture; 5. Collapsing a Wi-Fi Protected Setup (WPS) PIN and Pricing a Passphrase; 6. Filling an Accept Queue and Sizing an Amplifier; 7. Measure a DNS Amplification Attack |
| 4 | 1. Triage a Phishing Message; 2. Reading the Evidence a Phish and a Beacon Leave Behind; 3. Find Tailgating in a Badge Log; 4. Proving That Physical Access Beats File Permissions; 5. Read a Domain's Email Policy with dig |
| 5 | 1. Scoring a Risk Matrix, Simulating the Loss Distribution, and Choosing a Treatment; 2. Build a Risk Register and Write the Briefing; 3. Costing an Outage and Choosing What to Restore First; 4. A Backup You Can Trust |
| 6 | 1. Writing the Scope Before You Touch Anything; 2. Checking a Claim Before You Repeat It |
| 8 | 1. Build a Small Port Scanner; 2. Reading a Port State and Rebuilding a Timeline; 3. Score Three Vulnerabilities by Hand; 4. Scoring a Vulnerability and Then Arguing With the Score; 5. Look Up Public Exploits Offline |
| 9 | 1. Walking an Overflow From the Buffer to the Return Address |
| 10 | 1. Injecting a Query, Encoding the Output, and Scoring the Flaw; 2. Tampering an Object Reference and Pricing a Password Crack; 3. Inspecting a Certificate, Watching a TLS Handshake, and Sizing a Token; 4. Reflecting a Payload, Forging a Request, and Pricing the Encoding Fix; 5. Serving Security Headers, Validating a CSP, and Stopping SSRF with an Allow-List; 6. Building a Least-Privilege Grant Model Over a Real Database File; 7. Turning a SQL Injection On and Off With One Line of Code; 8. Threat Modeling, a Mini SAST Scan, and the Economics of Shifting Left; 9. Scoring a Maturity Model and Building a Secure File-Upload Check; 10. Making the Injection Fire, Then Making It Impossible; 11. Response Headers and an Escaped Page |
| 11 | 1. Storing Secrets and Measuring Password Strength on Kali; 2. Reading Permission Bits and Finding the Privileged Programs; 3. Finding the Rule That Never Fires; 4. A Five-Rule Policy with a Hidden Mistake; 5. Which Packets Actually Go Through the Tunnel; 6. WireGuard Keys and AllowedIPs; 7. Four Ways to Decide Who May Open the File; 8. Roles on Linux, and an Access Design on Paper; 9. A Policy Engine That Decides Every Request; 10. Scoring Yourself Against the Blueprint and Running a Decoy |
| 12 | 1. Signatures, Anomalies, and the Math of Whether a Detector Works; 2. Correlate Two Logs; 3. Ask a JSON Log Questions with jq; 4. Writing the Rule, Then Finding What the Rule Misses; 5. Measuring How Long You Were Exposed and How Much You Would Have Seen |
| 13 | 1. Evidence That Holds Up When Somebody Else Reads It |
| 14 | 1. Running an Incident by the Clock; 2. Rebuild an Incident from Four Files |
| 15 | 1. Fingerprinting Samples and Reading the Ransomware Economy; 2. Static Triage of a Sample and the Cost of an Outage; 3. Triage a Program Without Running It |
| 17 | 1. Splitting the Responsibility, Finding the Open Bucket, and Pricing a Misconfiguration; 2. Evaluating Firewall Rules, Wrapping a Key, and Counting a Mirai-Style Takeover; 3. Auditing a Tally, Sealing the Record, and Sizing the Post-Quantum Migration |
| 19 | 1. Turning a Policy Into a Register, a Register Into a Decision |
```

## J.5 Adapting These Materials

The modules and projects are starting points, not prescriptions. Scale them to the term: an introductory course
might use only the foundations module and the phishing or protocol-analyzer project, while an advanced course can
combine the exploitation labs of Chapter 9 with the fuzzer and the intrusion-detection prototype. The guidance in
the introduction on trimming the longer chapters from the back applies here too, keep the hands-on projects and
the case studies when time is short, because those are what students remember. All companion source code
referenced by these assignments is indexed in Appendix F and bundled in the repository's `code/` directory.
