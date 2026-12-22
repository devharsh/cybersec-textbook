# Appendix G: Book Statistics and Word Counts

This page reports the size of each chapter and of each section within it, measured in markdown words (the prose; code and figures are additional and reported separately per chapter). It is generated automatically from the book source. Approximate pages assume about 500 words per page.

Last generated: 2026-12-22.

## Summary by Chapter

{ref}`Table G.1 <tbl-appg-summary>` lists every part of the book with its prose word count, the words in its code cells, and an approximate page count, and ends with the totals for the whole book.

```{table} Table G.1: Words and approximate pages for every part of the book
:name: tbl-appg-summary

| Chapter | Markdown words | Code words | Approx. pages |
|---|---:|---:|---:|
| Introduction | 2,682 | 0 | 5.4 |
| Preface | 486 | 0 | 1.0 |
| Chapter 1: Introduction to Cybersecurity | 36,154 | 3,057 | 72.3 |
| Chapter 2: Cryptography | 117,414 | 24,779 | 234.8 |
| Chapter 3: Networking and Network Attacks | 28,785 | 1,268 | 57.6 |
| Chapter 4: Social Engineering and the Human Element | 24,987 | 4,228 | 50.0 |
| Chapter 5: Risk Management | 29,461 | 2,463 | 58.9 |
| Chapter 6: Penetration Testing Methodology | 13,128 | 549 | 26.3 |
| Chapter 7: Reconnaissance and Open-Source Intelligence | 8,566 | 464 | 17.1 |
| Chapter 8: Scanning and Enumeration | 17,268 | 3,008 | 34.5 |
| Chapter 9: Exploitation and Post-Exploitation | 41,033 | 3,663 | 82.1 |
| Chapter 10: Web Application Security | 35,757 | 6,335 | 71.5 |
| Chapter 11: Network Defense and Hardening | 65,414 | 6,430 | 130.8 |
| Chapter 12: Intrusion Detection and Prevention Systems | 24,037 | 2,393 | 48.1 |
| Chapter 13: Digital Forensics | 12,579 | 875 | 25.2 |
| Chapter 14: Incident Response | 16,811 | 2,657 | 33.6 |
| Chapter 15: Malware Analysis | 65,184 | 2,480 | 130.4 |
| Chapter 16: Capture the Flag and Competitive Security | 14,717 | 818 | 29.4 |
| Chapter 17: Emerging Threats and Future Challenges | 294,301 | 61,103 | 588.6 |
| Chapter 18: Privacy, Law, and Information Governance | 26,577 | 2,983 | 53.2 |
| Chapter 19: Security Governance, Policy, and Culture | 25,742 | 1,545 | 51.5 |
| Chapter 20: Industrial Control Systems and OT Security | 15,940 | 445 | 31.9 |
| Appendix A: Security Command Reference | 2,022 | 0 | 4.0 |
| Appendix B: Glossary | 7,189 | 0 | 14.4 |
| Appendix C: Certification Mapping | 7,291 | 0 | 14.6 |
| Appendix D: ABET Outcomes, Bloom's Taxonomy, and Career Readiness Mapping | 1,998 | 0 | 4.0 |
| Appendix E: Selected Works by the Author | 1,942 | 0 | 3.9 |
| Appendix F: Companion Code and Repositories | 1,361 | 0 | 2.7 |
| Appendix H: Capstone and Group Project Ideas | 3,000 | 0 | 6.0 |
| Appendix I: Protocol Security Reference | 4,838 | 0 | 9.7 |
| Appendix J: Course Materials and Sample Assignments | 2,590 | 0 | 5.2 |
| **TOTAL** | **949,254** | **131,543** | **1899** |
```

## Detailed Word Count by Section

Each chapter below has its own table that breaks the prose word count down by section, which shows where the reading load within a chapter sits.


### Introduction

*2,682 markdown words (5.4 pages); 0 code words.* {ref}`Table G.2 <tbl-appg-2>` breaks the prose down by section.

```{table} Table G.2: Words by section, Introduction
:name: tbl-appg-2

| Section | Words |
|---|---:|
| Course Mapping | 598 |
|     Adapting the Reading Load | 1,060 |
| What Every Chapter Contains | 64 |
| Companion Book: Generative AI with Amazon Bedrock | 260 |
| How to Cite This Book | 181 |
| Accessibility | 310 |
| Acknowledgment: Use of AI | 69 |
| License | 27 |
```

### Preface

*486 markdown words (1.0 pages); 0 code words.* {ref}`Table G.3 <tbl-appg-3>` breaks the prose down by section.

```{table} Table G.3: Words by section, Preface
:name: tbl-appg-3

| Section | Words |
|---|---:|
| About This Textbook | 38 |
| Who This Book Is For | 49 |
| How This Book Is Organized | 145 |
| Ethical Commitment | 65 |
| Using This Book in a Course | 83 |
| A Note on Currency | 53 |
```

### Chapter 1: Introduction to Cybersecurity

*36,154 markdown words (72.3 pages); 3,057 code words.* {ref}`Table G.4 <tbl-appg-4>` breaks the prose down by section.

```{table} Table G.4: Words by section, Chapter 1: Introduction to Cybersecurity
:name: tbl-appg-4

| Section | Words |
|---|---:|
| Learning Objectives | 437 |
| Key Terms | 1,236 |
| 1.1 What Is Cybersecurity? | 636 |
| 1.2 The CIA Triad and Its Extensions | 1,152 |
|     The DIE Model: A Modern Complement to CIA | 372 |
|     Authentication Without Authorization, and Authorization Without Authentication | 927 |
| 1.3 The Anatomy of an Attack | 987 |
|     A Concept Map of the Core Terms | 145 |
| 1.4 Threat Actors and the Adversary Model | 849 |
| 1.5 Defense in Depth and Security Controls | 655 |
| 1.6 Hardware Foundations: Rings, Modes, and the Trusted Computing Base | 1,400 |
|     What Runs at Each Level | 700 |
|     Why Rings 1 and 2 Were Meant for Device Drivers | 936 |
|     Beneath Ring 0: The Hypervisor, System Management Mode, and the Security Processor | 755 |
|     The Trusted Platform Module Up Close | 566 |
|     From BIOS to UEFI: How a PC Starts | 1,433 |
|     Platform Configuration Registers: How Measured Boot Works | 1,616 |
|     The Memory Hierarchy: Where Data Lives, and What Each Level Leaks | 1,773 |
|     Trusted Execution Environments: Enclaves, Secure Worlds, and Confidential Virtual Machines | 978 |
|     The Trusted Computing Base and the Reference Monitor | 170 |
| 1.7 The NIST Cybersecurity Framework | 522 |
| 1.8 Quantifying Risk in Monetary Terms | 837 |
| 1.9 The Saltzer and Schroeder Design Principles | 641 |
|     The Principle of Least Privilege (PoLP) | 249 |
| 1.10 The Security Mindset, Ethics, and the Law | 369 |
| 1.11 A Taxonomy of Threats and a Roadmap to This Book | 547 |
| 1.12 Classic Security Models | 96 |
|     Confidentiality: Bell-LaPadula | 230 |
|     Integrity: Biba and Clark-Wilson | 485 |
|     Hybrid and Specialized Models | 218 |
|     Foundational System Models | 239 |
|     Security Models versus Cryptographic Security Definitions | 224 |
| 1.13 Security versus Resilience | 362 |
| 1.14 Learning by Doing: The Practice Loop | 1,202 |
|     Showing the Skills: NACE Career Readiness Competencies | 895 |
| 1.15 Attacks Classified: Active, Passive, Inside, and Outside | 67 |
|     Active and Passive Attacks | 301 |
|     Inside and Outside Attacks | 156 |
| 1.16 Security Strategy: Policy, Mechanism, and Assurance | 40 |
|     Policy: What Should Happen | 94 |
|     Mechanism: How It Happens | 56 |
|     Assurance and Evaluation: Whether It Works | 192 |
| Chapter Summary | 396 |
| Why This Matters | 133 |
| News in Focus: The Colonial Pipeline Ransomware Incident (2021) | 215 |
|     A Second Case: The SolarWinds Supply-Chain Compromise (2020) | 266 |
| News in Focus: Cyber Warfare and the US-Iran Cyber Conflict | 535 |
| Review Questions (MCQ) | 1,668 |
|     Answer Key | 79 |
| Lab Assignment | 290 |
| Practice Questions: Security Properties and Risk | 1,328 |
| Guided Lab 1: Proving the Security Properties on a Real Machine | 42 |
|     Part 0: Set up | 141 |
|     Part 1: Classify the incident | 609 |
|     Part 2: Break each property, then repair it | 1,056 |
|     Part 3: Put a number on the risk | 498 |
|     Part 4: Wrap up | 221 |
|     Part 5: On Your Own | 741 |
| References | 2,081 |
```

### Chapter 2: Cryptography

*117,414 markdown words (234.8 pages); 24,779 code words.* {ref}`Table G.5 <tbl-appg-5>` breaks the prose down by section.

```{table} Table G.5: Words by section, Chapter 2: Cryptography
:name: tbl-appg-5

| Section | Words |
|---|---:|
| Learning Objectives | 1,308 |
| Key Terms | 3,957 |
| 2.1 What Cryptography Is and What It Promises | 387 |
|     Encoding versus Encryption versus Hashing | 1,158 |
|     Codes, Ciphers, Cryptology, and the Words Around Them | 310 |
| 2.2 Classical Ciphers and Why They Fall | 730 |
|     Classical versus Modern Ciphers | 378 |
|     A Classification of Ciphers | 240 |
|     Classical Ciphers in Code | 295 |
|     Rotor Machines and Teleprinter Ciphers: Enigma and Tunny | 525 |
| 2.3 Perfect Secrecy and the One-Time Pad | 1,002 |
|     XOR, the One-Time Pad, and Perfect Secrecy, Formally | 694 |
|     From Information-Theoretic to Computational Security | 311 |
|     Game-Based (Provable) Security and Ciphertext Indistinguishability | 2,457 |
|     Real-World Case: The ANC's One-Time Pad and Operation Vula | 441 |
| 2.4 Randomness: True, Pseudo, and Cryptographically Secure | 570 |
|     Insecure versus Cryptographically Secure Randomness in Code | 168 |
|     Case Study: Private Keys Made from Numbers Under 256 (eMudhra, October 2026) | 987 |
|     Pseudorandom Generators and Pseudorandom Functions: The Definitions Behind Stream and Block Ciphers | 2,583 |
|     The Pseudorandom Vocabulary: PRG, PRNG, CSPRNG, DRBG, TRNG, PRF, PRP, MAC, KDF, XOF, and Random Oracle | 2,068 |
|     Keyed or Not, Invertible or Not: Hashes, PRFs, PRPs, Encryption Schemes, and Encodings | 1,818 |
| 2.5 Symmetric Encryption: Stream and Block Ciphers | 1,095 |
|     The Feistel Network: A Blueprint for Block Ciphers | 313 |
|     Legacy Symmetric Ciphers: DES, Triple DES, IDEA, RC4, and Skipjack | 471 |
|     Inside AES and DES: Rounds, S-Boxes, and Key Schedules | 1,492 |
|     Inside Triple DES: EDE, Keying Options, and Meet-in-the-Middle | 1,357 |
| 2.6 Block Cipher Modes of Operation | 812 |
|     AES Modes in Code: ECB versus CTR | 328 |
|     AES-CTR versus AES-GCM, and Which Modes Need Padding | 1,012 |
|     The Complete Catalog: NIST-Approved Modes and the Modes Outside the List | 1,731 |
| 2.7 Cryptographic Hash Functions | 803 |
|     The Length Extension Attack, and Why MAC Construction Is Not Obvious | 466 |
|     The Merkle-Damgard Construction | 214 |
|     Hash Security Notions, Generic Attacks, and the Davies-Meyer Compression Function | 1,135 |
|     Inside MD5 and SHA-256: Rounds, a Real Collision, and Length Extension | 1,443 |
|     Inside SHA-3: The Sponge, Keccak-f[1600], and Why Length Extension Fails | 1,487 |
|     Hashing in Code, and Why a CRC (Cyclic Redundancy Check) Is Not a Hash | 213 |
|     Error Detection versus Error Correction: CRC and Hamming Codes | 205 |
|     Hash Functions as Building Blocks: Commitments, Forward-Secure Key Rotation, and Deduplication | 1,914 |
| 2.8 Message Authentication Codes and Authenticated Encryption | 596 |
|     Hash, MAC, and Digital Signature Compared | 857 |
|     Wrong-Key Behavior: Garbage Output versus Null Rejection | 833 |
|     The Three-Behavior Hierarchy of Incorrect Decryption | 3,695 |
|     Computing an HMAC in Code | 97 |
|     From a Fixed-Length MAC to Long Messages: Domain Extension and Hash-and-MAC | 809 |
|     HMAC and CMAC Are Not the Only MACs | 1,513 |
|     Authenticated Encryption in Practice: Encrypt-then-MAC | 190 |
| 2.9 Key Derivation and Password Storage | 816 |
|     Where Windows Keeps Password Hashes: The SAM Database and SYSKEY | 410 |
| 2.10 Public-Key Cryptography and RSA | 1,079 |
|     One-Way Functions, Trapdoor Functions, and the RSA Story | 859 |
|     Digital Envelopes: How Public-Key Encryption Is Used in Practice | 251 |
|     Inside RSA: Key Generation, CRT Decryption, OAEP, PSS, and Faults | 1,542 |
| 2.11 Diffie-Hellman Key Exchange | 798 |
|     ElGamal Encryption | 469 |
|     ElGamal in Code | 266 |
| 2.12 Elliptic-Curve Cryptography | 495 |
|     Elliptic Curves Up Close: Group Law, the ECDLP, and the Curve Zoo | 777 |
|     Inside Elliptic Curves: Point Arithmetic, ECDH, ECDSA, and the Reused Nonce | 1,523 |
|     P-256 in 2026: Where Its Seed Came From, and What Still Breaks It | 1,246 |
|     Hybrid Encryption the KEM/DEM Way: HPKE, ML-KEM, and Hybrid Key Exchange | 1,097 |
| 2.13 Digital Signatures, Certificates, and PKI | 955 |
|     Generating a Digital Signature in Code | 146 |
|     The Digital Signature Standard, Certificate Authorities, and PGP | 429 |
|     Merkle Trees, Authenticated Data Structures, and Certificate Transparency | 1,661 |
| 2.14 Putting It Together: The TLS Handshake | 770 |
|     TLS 1.2 and TLS 1.3 Side by Side: Round Trips, Removed Parts, Early Data, and Who Can Still Inspect | 1,634 |
| 2.15 Advanced and Emerging Cryptography | 841 |
|     Computing Paradigms: Mainframes, Classical, DNA, and Quantum | 395 |
|     Searchable, Deniable, and Functional Encryption | 341 |
|     The Algebra Beneath Cryptography: Finite Fields, Abelian and Non-Abelian Groups | 470 |
|     Finite Fields and Local Fields: AES Bytes, p-adic Numbers, and a Curve That Lifting Breaks | 1,997 |
|     Indian Contributions: From Kuttaka to AKS, BCH Codes, and Lattice Cryptanalysis | 1,718 |
|     Quantum Cryptography: What Quantum Mechanics Offers the Defender | 277 |
|     Lattice-Based Cryptography: The Hard Problems Behind Post-Quantum Schemes | 356 |
|     The Mathematics of Lattices | 315 |
|     Three Families by Underlying Structure: Abelian, Non-Abelian, and Lattice | 299 |
|     Inside CKKS: Encode, Encrypt, Multiply, Relinearize, Rescale, and Bootstrap | 1,181 |
| 2.15a Privacy-Preserving Cryptography and the Wider Toolbox | 116 |
|     Anonymous Credentials and Selective Disclosure | 1,535 |
|     The Signature Zoo: Variants Beyond Sign-and-Verify | 706 |
|     Primitives Beyond Encryption and Signatures | 952 |
| 2.16 Key Management | 780 |
|     Key Management Services and Key Escrow | 348 |
|     The Clipper Chip and Skipjack: Key Escrow Built into Hardware | 300 |
|     Inside Envelope Encryption: Data Keys, Encryption Context, the KMS Key Hierarchy, and HSMs | 1,523 |
|     Key Words That Trip People Up: Private Key, Symmetric Key, and Pre-Shared Key | 468 |
|     Security Strength in Bits: Why Key Length Is Not Security | 1,252 |
| 2.17 A Taxonomy of Cryptographic Attacks | 348 |
| 2.18 Applied Cryptographic Systems | 400 |
|     Operating-System Cryptography APIs: CryptoAPI and CNG | 203 |
| 2.19 Practical Guidance: Choosing and Using Cryptography | 412 |
| 2.19a Protecting Data in All Three States | 355 |
| 2.19b Tamper-Evident and Tamper-Proof Mechanisms | 207 |
| 2.20 Formal Security Analysis and Provable Security | 222 |
|     The Anatomy of a Security Definition | 362 |
|     Hardness Assumptions and the Random Oracle Model | 234 |
|     The Diffie-Hellman Family: DLP, CDH, DDH, and the Variants That Newer Schemes Rely On | 1,491 |
|     The Zoo of Security Notions | 285 |
|     Simulation-Based Security and Universal Composability | 234 |
|     Adversary Models: Behavior, Corruption, and the Game | 2,290 |
|     Symbolic Models: Dolev-Yao and Automated Verification | 500 |
|     Proof Assistants: Lean, Rocq, Isabelle, and F* | 1,444 |
|     A Taxonomy of Security Properties | 326 |
|     Writing a Security Analysis: Proof Sketches and Experimental Evaluation | 374 |
| 2.21 Post-Quantum Standards and the Migration Timeline | 378 |
|     Worked Example: Toy Ring-LWE Encryption | 221 |
|     When a Break Is Announced: AI-Found Lattice Results and the CIRG Review (November 2026) | 1,404 |
|     Walking on Ramanujan Graphs: Isogeny Cryptography from the CGL Hash to SQIsign | 1,661 |
| 2.22 Counting Keys: Why Large Groups Need Public-Key Cryptography | 46 |
|     The Formula and a Worked Example | 149 |
|     What Real Systems Do | 146 |
| 2.23 Encrypting Stored Data: Disk, Volume, and File | 66 |
|     Three Levels of Storage Encryption | 245 |
|     Protecting the Key | 89 |
|     A Short Decision Guide | 85 |
| Chapter Summary | 509 |
| Why This Matters | 161 |
| News in Focus: Heartbleed (2014) | 202 |
| Review Questions (MCQ) | 6,656 |
|     Answer Key | 274 |
| Lab Assignment | 622 |
| Practice Questions: Cryptographic Tools | 1,566 |
| Guided Lab 1: Telling Encoding, Hashing, and Encryption Apart at the Keyboard | 32 |
|     Part 0: Set up | 99 |
|     Part 1: Pick the right tool | 561 |
|     Part 2: Run each operation once | 1,239 |
|     Part 3: Count the keys | 498 |
|     Part 4: Wrap up | 252 |
|     Part 5: On Your Own | 705 |
| References | 8,897 |
```

### Chapter 3: Networking and Network Attacks

*28,785 markdown words (57.6 pages); 1,268 code words.* {ref}`Table G.6 <tbl-appg-6>` breaks the prose down by section.

```{table} Table G.6: Words by section, Chapter 3: Networking and Network Attacks
:name: tbl-appg-6

| Section | Words |
|---|---:|
| Learning Objectives | 214 |
| Key Terms | 778 |
| 3.1 Why Networking Is the Battleground | 359 |
| 3.2 The OSI Model | 854 |
|     Mapping the OSI and TCP/IP Models | 291 |
| 3.3 The TCP/IP Model and Encapsulation | 293 |
|     Network Devices and Segments | 194 |
|     Routing and the Route Table | 254 |
| 3.4 IP Addressing: IPv4 and IPv6 | 508 |
|     Subnetting, CIDR, and Network versus Host Addresses | 332 |
|     Network Scopes and Hardware: NIC, LAN, WLAN, and WAN | 410 |
|     Special and Reserved Addresses | 233 |
|     IP Address Management and Internet Registries | 223 |
| 3.5 Ports and Common Protocols | 461 |
|     Application Protocols and Their Security Posture | 400 |
|     Secure versus Insecure Protocols | 357 |
|     Voice, Video, and Storage on the Data Network: Converged Communications | 783 |
| 3.6 The Core Protocols: TCP, UDP, ICMP, and Their Headers | 888 |
|     Sockets: Programming the Transport Layer | 216 |
|     Sockets in Code: A TCP Server, Client, and a Tiny Web Server | 586 |
| 3.7 ARP and DHCP: Convenience and Its Abuse | 866 |
|     The Domain Name System (DNS) | 847 |
| 3.8 Sniffing: Listening on the Wire | 745 |
|     Wireless Networking Fundamentals | 250 |
|     Traffic Analysis and Network Monitoring | 158 |
|     Syslog and Centralized Logging | 358 |
| 3.9 Spoofing, Man-in-the-Middle, and Session Hijacking | 613 |
|     Packet Capture, On-Path Attacks, and SSL Stripping | 315 |
|     Hands-On: Capturing a Plaintext Password, Then Encrypting It | 501 |
| 3.10 Denial-of-Service and Distributed Denial-of-Service Attacks | 1,535 |
|     How the Classic Attacks Work: SYN Cookies, Fragment Checks, Echo Loops, and the Dyn Floods | 1,697 |
|     Access Control Lists, NACLs, and Security Groups | 558 |
| 3.11 Securing the Network: A Preview | 173 |
|     Secure Network Protocols | 203 |
|     Going Deeper: Routing Security and BGP Hijacking | 234 |
|     Network Access Control | 276 |
| 3.12 QUIC, HTTP/3, and Encrypted Client Hello | 454 |
| 3.13 The Access Link: How a Network Connects to the Internet | 754 |
|     Exercises | 116 |
|     Answer Key | 183 |
| 3.14 Premises Wireless: Wi-Fi Generations, Extenders, and Mesh | 802 |
|     Exercises | 102 |
|     Answer Key | 176 |
| 3.15 Application-Layer Floods: HTTP, Slowloris, and Voice Calls | 718 |
| 3.16 Backscatter: Seeing an Attack You Are Not Part Of | 399 |
| 3.17 Sizing an Attack and Sizing a Defense | 386 |
| 3.18 Responding to a Denial-of-Service Attack | 564 |
| Chapter Summary | 305 |
| Why This Matters | 153 |
| News in Focus: The Mirai Botnet and the Dyn Attack (2016) | 332 |
| Review Questions (MCQ) | 748 |
|     Answer Key | 40 |
| Lab Assignment | 440 |
| Practice Questions: Denial of Service | 262 |
| Guided Lab 1: Simulating State Exhaustion and Doing the DDoS Arithmetic | 31 |
|     Part 0: Set up | 102 |
|     Part 1: Name the attack, name the defense | 509 |
|     Part 2: Watch the states, run the simulation | 855 |
|     Part 3: Size the attack and the defense | 456 |
|     Part 4: Wrap up | 198 |
|     Part 5: On Your Own | 729 |
| References | 872 |
```

### Chapter 4: Social Engineering and the Human Element

*24,987 markdown words (50.0 pages); 4,228 code words.* {ref}`Table G.7 <tbl-appg-7>` breaks the prose down by section.

```{table} Table G.7: Words by section, Chapter 4: Social Engineering and the Human Element
:name: tbl-appg-7

| Section | Words |
|---|---:|
| Learning Objectives | 404 |
| Key Terms | 1,000 |
| 4.1 Why People Are the Weakest Link | 565 |
| 4.2 The Psychology of Influence | 468 |
| 4.3 The Social-Engineering Attack Lifecycle | 572 |
| 4.4 The Taxonomy of Social-Engineering Attacks | 979 |
| 4.5 Vectors and the Role of Open-Source Intelligence | 429 |
| 4.6 Recognizing and Analyzing Phishing | 677 |
|     Look-Alike Text: Homoglyphs, Confusable Characters, and Unicode Spoofing | 1,718 |
|     Case Study: The Free MyChart Medicare Kit Email | 3,305 |
|     Case Study: An Amazon Sign-In Alert Written in Look-Alike and Invisible Characters | 1,929 |
|     Verify, Do Not Judge: Amazon's 2026 Scam Guidance and Out-of-Band Verification | 1,157 |
| 4.7 Physical Security as Social Engineering's Partner | 523 |
|     Tailgating versus Piggybacking | 1,226 |
|     Environmental and Availability Threats | 338 |
|     Gas Fire Suppression: Alarms, Delays, Sealed Rooms, and Early Detection | 1,407 |
| 4.8 Authentication Factors | 614 |
| 4.9 Defending Against Social Engineering | 315 |
|     Technical Controls That Reinforce the Human Defenses | 233 |
|     Measuring and Sustaining the Human Firewall | 359 |
| 4.10 Social Engineering in the Age of Artificial Intelligence | 636 |
| 4.11 Deepfakes, Voice Cloning, and Synthetic Identities | 239 |
| 4.12 Spam and Malspam: Phishing at Industrial Scale | 560 |
| Chapter Summary | 382 |
| Why This Matters | 169 |
| News in Focus: The 2020 Twitter Account Takeover | 185 |
| Review Questions (MCQ) | 1,698 |
|     Answer Key | 76 |
| Lab Assignment | 275 |
| Practice Questions: Social Engineering | 830 |
| References | 1,565 |
```

### Chapter 5: Risk Management

*29,461 markdown words (58.9 pages); 2,463 code words.* {ref}`Table G.8 <tbl-appg-8>` breaks the prose down by section.

```{table} Table G.8: Words by section, Chapter 5: Risk Management
:name: tbl-appg-8

| Section | Words |
|---|---:|
| Learning Objectives | 426 |
| Key Terms | 939 |
| 5.1 Risk as the Organizing Principle of Security | 395 |
| 5.2 The Vocabulary of Risk | 607 |
| 5.3 The Risk-Management Lifecycle | 475 |
| 5.4 Risk Identification | 275 |
|     Asset and Data Classification | 240 |
|     From Creation to Destruction: The Data Lifecycle and What Remains | 632 |
|     A Worked Risk Register | 301 |
| 5.5 Qualitative Risk Assessment | 674 |
| 5.6 Quantitative Risk Assessment | 722 |
|     Random, Stochastic, Aleatoric, and Intermittent | 1,724 |
| 5.7 Risk Treatment | 1,211 |
|     A Worked Analogy: The Skateboard and the Scraped Knee | 3,009 |
|     Five Names, One Choice: Treatment Across Frameworks, and What Insurance Cannot Take | 982 |
| 5.8 Threat Modeling | 1,091 |
|     STRIDE per Element and the Seven Stages of PASTA | 713 |
| 5.9 Risk Frameworks and Standards | 329 |
|     The NIST RMF Steps in Detail | 171 |
|     One System Through the RMF: Categorize, Select, Inherit, Authorize | 664 |
|     CSF Tiers and Profiles, and ISO/IEC 27001:2022 | 458 |
| 5.10 The Security Program: Policies, Standards, and Controls | 306 |
|     Control Catalogs and Foundational Control Principles | 509 |
|     Layers in Numbers: What a Second Control Adds, and When It Adds Nothing | 254 |
| 5.11 Business Continuity and Disaster Recovery | 960 |
|     Resilience Engineering: Backups, Redundancy, and Plan Testing | 590 |
|     Redundancy Engineering: RAID, Replication, and the Difference From Backup | 490 |
| 5.12 Third-Party and Supply-Chain Risk | 646 |
|     Fourth-Party Risk: Your Vendors' Suppliers | 1,092 |
| 5.13 Assurance Evaluation | 337 |
| 5.14 Security Roles, Responsibilities, and Accountability | 608 |
| 5.15 Measuring Risk: Metrics, Key Performance Indicators, and Key Risk Indicators | 236 |
| 5.16 Managing Risk Across the System Lifecycle | 244 |
| 5.17 Compliance as a Risk Driver | 303 |
| 5.18 Insider Risk and Human Factors | 279 |
| 5.19 Emerging Risks: AI, Quantum, and the Expanding Attack Surface | 293 |
| 5.20 Bringing It Together: An End-to-End Risk Scenario | 431 |
| 5.21 Common Pitfalls in Risk Management | 274 |
| 5.22 Comparing FAIR, NIST RMF, and ISO/IEC 27005 | 273 |
|     The FAIR Model Step by Step: Factors, Forms of Loss, and a Simulated Year | 778 |
| Chapter Summary | 320 |
| Why This Matters | 164 |
| News in Focus: Repeat Breaches at Neiman Marcus | 682 |
| Review Questions (MCQ) | 1,438 |
|     Answer Key | 74 |
| Lab Assignment | 242 |
| References | 1,389 |
```

### Chapter 6: Penetration Testing Methodology

*13,128 markdown words (26.3 pages); 549 code words.* {ref}`Table G.9 <tbl-appg-9>` breaks the prose down by section.

```{table} Table G.9: Words by section, Chapter 6: Penetration Testing Methodology
:name: tbl-appg-9

| Section | Words |
|---|---:|
| Learning Objectives | 155 |
| Key Terms | 246 |
| 6.1 Why Methodology Matters | 409 |
| 6.2 What Penetration Testing Is, and Is Not | 686 |
| 6.3 Hats and Team Colors | 487 |
| 6.4 Knowledge Levels: Black, Gray, and White Box | 501 |
| 6.5 The Phases of a Penetration Test | 904 |
| 6.6 Types of Penetration Tests | 409 |
| 6.7 Pre-Engagement: Scope and the Rules of Engagement | 746 |
| 6.8 The Legal Framework | 500 |
| 6.9 Ethics and Professional Conduct | 529 |
| 6.10 Vulnerability Disclosure | 725 |
|     Worked Example: CVE and CVSS in Practice (the Log4Shell case) | 524 |
| 6.11 The Test Environment and Toolkit | 494 |
|     Kali Linux and Parrot OS | 1,376 |
|     Verifying a Distribution Image Before You Boot It | 246 |
| 6.12 Threat Modeling and Intelligence in the Engagement | 183 |
| 6.13 Post-Exploitation, Pivoting, and Operational Discipline | 675 |
| 6.14 Compliance-Driven and Standards-Based Testing | 232 |
| 6.15 Reporting | 530 |
| 6.16 Professional Certifications for Penetration Testers | 209 |
| 6.17 An End-to-End Engagement, Start to Finish | 354 |
| 6.18 Limitations, Pitfalls, and Misconceptions | 307 |
| Chapter Summary | 227 |
| Why This Matters | 156 |
| Review Questions (MCQ) | 541 |
|     Answer Key | 34 |
| Lab Assignment | 250 |
| References | 299 |
```

### Chapter 7: Reconnaissance and Open-Source Intelligence

*8,566 markdown words (17.1 pages); 464 code words.* {ref}`Table G.10 <tbl-appg-10>` breaks the prose down by section.

```{table} Table G.10: Words by section, Chapter 7: Reconnaissance and Open-Source Intelligence
:name: tbl-appg-10

| Section | Words |
|---|---:|
| Learning Objectives | 93 |
| Key Terms | 207 |
| 7.1 Why Reconnaissance Comes First | 501 |
| 7.2 Footprinting: Passive and Active | 417 |
| 7.3 Open-Source Intelligence (OSINT) | 612 |
| 7.4 Search-Engine Reconnaissance ("Google Dorking") | 416 |
| 7.5 WHOIS and the Regional Internet Registries | 455 |
| 7.6 DNS Reconnaissance | 694 |
| 7.7 Email Harvesting, Metadata, and Social-Media Profiling | 211 |
| 7.8 Reconnaissance of Cloud and Modern Infrastructure | 525 |
| 7.9 The Intelligence Cycle and Organizing Findings | 500 |
| 7.10 Reconnaissance Tools | 512 |
| 7.11 Passive Fingerprinting | 265 |
| 7.12 Defending Against Reconnaissance | 485 |
| 7.13 AI-Assisted Reconnaissance and Modern WHOIS | 232 |
|     Lab: Reading Exposure Data the Way Shodan and Censys Present It | 72 |
| 7.14 Network Analysis Tools, and Reading a Tool's License | 279 |
| Chapter Summary | 232 |
| Why This Matters | 132 |
| News in Focus: Mass Scraping of Public Profiles (2021) | 215 |
|     Finding Exposed Devices with Shodan, and Defending Them | 448 |
| Review Questions (MCQ) | 406 |
|     Answer Key | 30 |
| Lab Assignment | 228 |
| References | 220 |
```

### Chapter 8: Scanning and Enumeration

*17,268 markdown words (34.5 pages); 3,008 code words.* {ref}`Table G.11 <tbl-appg-11>` breaks the prose down by section.

```{table} Table G.11: Words by section, Chapter 8: Scanning and Enumeration
:name: tbl-appg-11

| Section | Words |
|---|---:|
| Learning Objectives | 360 |
| Key Terms | 645 |
| 8.1 From Reconnaissance to Active Probing | 301 |
| 8.2 The Scanning Taxonomy and the Tyranny of Time | 311 |
|     Why Scanning Time Dominates Planning | 304 |
| 8.3 A TCP/IP Refresher for Scanners | 272 |
|     The Six Nmap Port States | 314 |
|     Refused, Dropped, or Slow: What the Missing Answer Tells You | 375 |
| 8.4 Host Discovery and Network Sweeps | 164 |
|     What Nmap Probes by Default | 336 |
| 8.5 Network Mapping: Traceroute, Firewalking, and Nmap | 376 |
|     Firewalking, Layer Four Traceroute (LFT), and Nmap's Smarter Traceroute | 219 |
| 8.6 Port Scanning with Nmap | 132 |
|     TCP Scan Types | 461 |
|     UDP Scanning, Timing, and Output | 423 |
| 8.7 hping3: Crafting Packets by Hand | 289 |
| 8.8 Always Sniff the Wire | 176 |
| 8.9 Operating-System Fingerprinting | 205 |
| 8.10 Service and Version Scanning, and Enumeration | 231 |
| 8.11 Vulnerability Scanning | 317 |
|     Outside and Inside: Unauthenticated, Credentialed, and Agent-Based Scans | 486 |
| 8.12 The Nmap Scripting Engine (NSE) | 160 |
| 8.13 Detection and Evasion | 483 |
| 8.14 Scanning Safely, Legally, and Within Scope | 195 |
|     Automated Discovery and Mapping Tools | 142 |
|     Scanning IPv6 | 143 |
|     The Pentester's Toolkit: Kali and BackTrack | 262 |
| 8.15 Attack Surface Management and Continuous Exposure Management | 345 |
|     Vulnerability Register versus Exposure Register | 1,148 |
|     Inside the Numbers: CVE Records, CVSS 3.1, EPSS, KEV, LEV, and BOD 26-04 | 1,713 |
|     Four Signals, Four Questions: Combining CVSS, EPSS, KEV, and SSVC | 1,585 |
|     Measuring Remediation Speed: MTTR by Priority, Deadlines Met, and Findings Still Open | 1,120 |
| Chapter Summary | 143 |
| Why This Matters | 125 |
| News in Focus: Internet-Scale Scanning as an Early-Warning Signal | 253 |
| Review Questions (MCQ) | 1,234 |
|     Answer Key | 284 |
| Lab Assignment | 310 |
| References | 744 |
```

### Chapter 9: Exploitation and Post-Exploitation

*41,033 markdown words (82.1 pages); 3,663 code words.* {ref}`Table G.12 <tbl-appg-12>` breaks the prose down by section.

```{table} Table G.12: Words by section, Chapter 9: Exploitation and Post-Exploitation
:name: tbl-appg-12

| Section | Words |
|---|---:|
| Learning Objectives | 177 |
| Key Terms | 600 |
| 9.1 What Exploitation Is (and Is Not) | 48 |
|     In a Penetration Test | 53 |
|     Ethical Boundaries | 64 |
| 9.2 Common Vulnerability Classes | 46 |
|     Injection Vulnerabilities | 123 |
|     Memory Corruption | 161 |
|     Authentication and Session Vulnerabilities | 33 |
| 9.3 From Source to Machine Code: The Compilation Pipeline | 398 |
| 9.4 Memory Corruption: The Stack, the Heap, and Buffer Overflows | 815 |
|     Stack Exhaustion and Heap Problems | 249 |
|     CWE-120: Copying Input Without Checking Its Size | 1,813 |
| 9.5 From Stack Smashing to Return-Oriented Programming | 736 |
| 9.6 Programming Survival Skills for Exploitation | 302 |
| 9.7 Shellcode and Shellcode Strategies | 277 |
| 9.8 The Exploit-Development Workflow | 414 |
|     Inside the Metasploit Framework | 281 |
| 9.9 Passive and Static Analysis: Reverse Engineering for Exploitation | 215 |
|     Privilege Escalation in Depth | 196 |
|     Post-Exploitation, Lateral Movement, and Defense Evasion | 391 |
|     Software Design Patterns and Security | 402 |
| 9.10 Metasploit Framework | 43 |
|     Structure | 51 |
|     Responsible Use | 46 |
| 9.11 Privilege Escalation | 45 |
|     Linux Privilege Escalation | 142 |
|     Windows Privilege Escalation | 129 |
| 9.12 Lateral Movement | 43 |
|     Pass-the-Hash | 233 |
|     Pass-the-Ticket | 62 |
| 9.13 Persistence | 35 |
|     Common Persistence Mechanisms and Their Detection Signatures | 157 |
| 9.14 Privilege Escalation Paths: Windows, Linux, and Active Directory | 303 |
| 9.15 A Worked Stack Buffer Overflow, Start to Finish | 388 |
| 9.16 Format-String and Heap Vulnerabilities | 186 |
| 9.17 Defeating Mitigations: Return-Oriented Programming | 258 |
|     Exercises | 124 |
|     Answer Key | 162 |
| 9.18 Linux Privilege Escalation in Depth | 267 |
| 9.19 Windows Exploitation Specifics | 143 |
| 9.20 Command-and-Control and Post-Exploitation Frameworks | 343 |
|     Exercises | 129 |
|     Answer Key | 132 |
| 9.21 Finding Vulnerabilities: Fuzzing in Depth | 360 |
|     Four Kinds of Testing: Regression, Fuzzing, Spike, and Soak | 1,396 |
| 9.22 From Crash to Exploit: Reliability and Weaponization | 208 |
|     Exercises | 121 |
|     Answer Key | 164 |
| 9.23 Case Study: Chaining Vulnerabilities into a Full Compromise | 341 |
| 9.24 Defending Against Exploitation | 248 |
|     Exercises | 130 |
|     Answer Key | 173 |
| 9.25 Shellcode in Practice | 270 |
| 9.26 The Metasploit Workflow, End to End | 226 |
|     Exercises | 98 |
|     Answer Key | 139 |
| 9.27 The Machine Underneath: Registers, the Stack, and Calling Conventions | 854 |
|     The Prologue and Epilogue, Instruction by Instruction | 1,282 |
|     Worked Examples: Registers and the Stack, Step by Step | 1,984 |
|     Exercises | 296 |
|     Answer Key | 439 |
| 9.28 A Debugger Session, Step by Step | 510 |
|     Exercises | 114 |
|     Answer Key | 154 |
| 9.29 Return-Oriented Programming, Worked | 445 |
|     Exercises | 107 |
|     Answer Key | 154 |
| 9.30 Heap Exploitation Internals | 648 |
|     Exercises | 100 |
|     Answer Key | 177 |
| 9.31 Defeating Modern Mitigations: Information Leaks and Canary Bypasses | 456 |
|     Exercises | 101 |
|     Answer Key | 174 |
| 9.32 Windows Exploitation: Structured Exception Handler Overwrites | 383 |
|     Exercises | 95 |
|     Answer Key | 145 |
| 9.33 Patch Diffing and N-Day Exploitation | 420 |
|     Exercises | 94 |
|     Answer Key | 159 |
| 9.34 Toward Automated Vulnerability Discovery: Symbolic Execution | 383 |
|     Exercises | 83 |
|     Answer Key | 169 |
| 9.35 A Field Guide to Bug Classes | 514 |
|     Exercises | 111 |
|     Answer Key | 159 |
| 9.36 Password Cracking and Credential Attacks | 587 |
|     Exercises | 93 |
|     Answer Key | 152 |
| 9.37 Lab: Memory-Corruption Bugs in C | 585 |
|     Exercises | 107 |
|     Answer Key | 167 |
| 9.38 How Kerberos Works, and Where Each Attack Breaks In | 45 |
|     The problem single sign-on solves | 184 |
|     The three exchanges | 466 |
|     Where each attack breaks in | 467 |
| 9.39 Landmark Bugs, from the Morris Worm to the Year 2038 | 1,067 |
|     Y2K and the Year 2038, Worked | 128 |
|     Scheduled Date Limits, and Why a 64-Bit Processor Is Not the Whole Fix | 2,014 |
| 9.40 Nonmalicious Programming Flaws | 328 |
| 9.41 Spatial and Temporal Memory Safety | 717 |
| 9.42 Working with the Operating System Safely | 331 |
| Chapter Summary | 289 |
| Why This Matters | 62 |
| News in Focus: The Ransomware Post-Exploitation Playbook | 78 |
| Review Questions (MCQ) | 993 |
| Lab Assignment | 226 |
| Practice Questions: Software Security | 1,182 |
| Guided Lab 1: Walking an Overflow From the Buffer to the Return Address | 30 |
|     Part 0: Set up | 120 |
|     Part 1: Name the bug, name the root-cause fix | 723 |
|     Part 2: Model the frame and overflow it | 1,117 |
|     Part 3: Compute the overflow offset | 503 |
|     Part 4: Wrap up | 257 |
|     Part 5: On Your Own | 735 |
| References | 1,398 |
```

### Chapter 10: Web Application Security

*35,757 markdown words (71.5 pages); 6,335 code words.* {ref}`Table G.13 <tbl-appg-13>` breaks the prose down by section.

```{table} Table G.13: Words by section, Chapter 10: Web Application Security
:name: tbl-appg-13

| Section | Words |
|---|---:|
| Learning Objectives | 496 |
| Key Terms | 1,403 |
| 10.1 How the Web Works: HTTP, Sessions, and the Same-Origin Policy | 432 |
|     Status Codes Through a Security Lens: 200, 401, 403, and 404 | 1,258 |
|     201 Created and 401 Unauthorized in Depth: Location, Retries, Challenges, and Protected Resource Metadata | 1,569 |
|     Browsers, Engines, and the User-Agent String | 1,524 |
| 10.2 The OWASP Top 10 | 62 |
|     Broken Access Control | 169 |
|     The OWASP Top 10:2025 | 513 |
| 10.3 Injection Attacks | 51 |
|     Introducing SQL Injection | 179 |
|     Cross-Site Scripting | 154 |
|     Cross-Site Request Forgery | 99 |
|     Server-Side Request Forgery | 65 |
| 10.4 SQL Injection in Depth | 51 |
|     Database Models: Traditional and Modern | 972 |
|     Finding SQL Injection with Tools: Taint Analysis, Bandit, Pixy, sqlmap, and Practice Targets | 1,365 |
| 10.5 Cross-Site Scripting (XSS) | 559 |
| 10.6 Broken Access Control, CSRF, SSRF, and Other High-Impact Flaws | 546 |
|     Insecure Direct Object References in Depth | 1,195 |
| 10.7 Authentication and Session Management | 49 |
|     Broken Authentication | 165 |
|     Authentication, Sessions, and the Insufficient-Session-Expiration Flaw | 145 |
| 10.8 Security Misconfigurations | 51 |
|     Security Headers | 124 |
|     Error Messages That Leak: CWE-209 and OWASP A10:2025 | 615 |
| 10.9 The Web-Application Testing Toolkit | 355 |
| 10.10 Application Security Testing: Static, Dynamic, Interactive, and DevSecOps | 433 |
|     Linters: The First and Cheapest Static Check | 1,215 |
| 10.11 Web Application Firewalls and Their Limits | 40 |
|     WAF Bypass Techniques | 218 |
| 10.12 The OWASP API Security Top 10 | 366 |
|     Rate Limiting and HTTP 429 Too Many Requests | 3,042 |
| 10.13 Database Systems in Depth: Engines, Replication, and Security | 41 |
|     Relational Database Management Systems | 247 |
|     Non-Relational, In-Memory, and Graph Databases | 197 |
|     Schemas: Schema-on-Write versus Schema-on-Read | 137 |
|     Database Kernels and Engines | 150 |
|     Replication: Synchronous versus Asynchronous | 159 |
|     Read (Only) Replicas | 100 |
|     Cloud Database Instance Classes | 561 |
|     Attacks and Defenses | 264 |
|     Checks That Hold: Complete Mediation, TOCTOU, Two-Phase Updates, and Inference | 1,664 |
| 10.14 Two Server-Side Bugs from One Week in October 2026: PHP2Shell and a GitLab Regex | 345 |
|     PHP2Shell | 440 |
|     A GitLab Bug Reachable Since 2014 | 347 |
| 10.15 NemesIIS and the December 10 Out-of-Band IIS Update | 507 |
|     How One Request Becomes Code | 357 |
|     Seven Days from Report to Mass Exploitation | 243 |
|     Patching Does Not Evict an Attacker | 512 |
| 10.16 Input at a Trust Boundary: Canonicalize, Then Validate | 342 |
| 10.17 Encoding for the Place Where Data Lands | 368 |
| Chapter Summary | 284 |
| Why This Matters | 79 |
| News in Focus: SQL Injection Breaches That Persist | 78 |
| Review Questions (MCQ) | 2,435 |
| Lab Assignment | 187 |
| Practice Questions: Input Handling and Injection | 1,128 |
| Guided Lab 1: Injecting a Query, Encoding the Output, and Scoring the Flaw | 30 |
|     Part 0: Set up | 105 |
|     Part 1: Name the injection, name the fix | 626 |
|     Part 2: Break it, then close it | 845 |
|     Part 3: Score the flaw with CVSS | 520 |
|     Part 4: Wrap up | 199 |
|     Part 5: On Your Own | 788 |
| References | 1,906 |
```

### Chapter 11: Network Defense and Hardening

*65,414 markdown words (130.8 pages); 6,430 code words.* {ref}`Table G.14 <tbl-appg-14>` breaks the prose down by section.

```{table} Table G.14: Words by section, Chapter 11: Network Defense and Hardening
:name: tbl-appg-14

| Section | Words |
|---|---:|
| Learning Objectives | 725 |
| Key Terms | 1,828 |
| 11.1 Firewalls | 161 |
|     Firewall Types and Evolution | 188 |
|     Writing Firewall Rules | 151 |
| 11.2 Firewall Types and Topologies | 502 |
|     Physical and Virtual Firewalls | 174 |
|     Stateless and Stateful Packet Filtering | 514 |
| 11.3 Network Segmentation | 49 |
|     DMZ Architecture | 200 |
|     VLAN and Micro-Segmentation | 198 |
| 11.4 Zero-Trust Architecture | 50 |
|     The Zero-Trust Principle | 713 |
|     Service-to-Service Authentication: Scoped Identities, Mutual TLS, and Why Network Trust Fails | 1,558 |
| 11.5 DNS Security | 20 |
|     DNSSEC | 44 |
|     DNS over HTTPS and DNS over TLS | 53 |
|     DNS Sinkholing | 57 |
|     NXDOMAIN and the DNS_PROBE_FINISHED_NXDOMAIN Error | 252 |
|     Inside DNSSEC: Forged Answers, Signed Records, and Proofs That a Name Does Not Exist | 1,951 |
| 11.6 VPNs and Remote Access | 140 |
|     IPsec and WireGuard | 57 |
|     Split Tunneling and Its Risks | 213 |
| 11.7 Proxies, VPNs, and Tor | 459 |
| 11.8 Network Access Control and 802.1X | 49 |
|     802.1X Operation | 210 |
|     The Decision Before the Port Opens: 802.1X, MAC Bypass, Posture, and Guests | 803 |
|     RADIUS and TACACS+: Getting On the Network and Getting Into the Router | 789 |
| 11.9 DDoS and Mitigation | 46 |
|     DDoS Attack Categories | 127 |
|     DDoS Mitigation | 60 |
|     The First Ten Minutes: Time to Divert, and Why Per-Source Limits Miss a Flood | 311 |
| 11.10 Authentication, Identity, and Access | 355 |
|     Biometrics and the Reality of False Positives and Negatives | 440 |
|     How Sure Are You? Identity Proofing and the Three Assurance Scales | 643 |
|     Identity Providers, Identity Management, and Who Does What | 2,904 |
|     What a Login Proves: Identification, the Trusted Path, One-Time Codes, and 1:n Matching | 3,318 |
|     Inside OAuth 2.0 and OpenID Connect: PKCE, ID Tokens, and the Rules of RFC 9700 | 1,574 |
|     Inside a SAML Assertion: What the Service Provider Must Check, and Where SAML, OpenID Connect, and SCIM Each Fit | 1,160 |
| 11.11 Network Monitoring and Visibility | 365 |
| 11.12 Deception: Honeypots, Honeynets, and Honeytokens | 321 |
| 11.13 Network Forensics in Defense | 159 |
| 11.14 CVE Case Study: When the Firewall Is the Door (CVE-2024-3400) | 345 |
| 11.15 Operating System and Host Hardening | 437 |
|     From Checklist to Proof: Testing a Hardening Baseline | 1,044 |
|     Which Programs May Run: Allowlisting, and Knowing That Every Host Is Watched | 504 |
|     Mobile Devices, Bring Your Own Device (BYOD), and the Hardware Root of Trust | 479 |
|     A Lost Phone, Step by Step: Ownership Decides the Wipe | 626 |
| 11.16 Network Device Hardening: Switches and Routers | 327 |
| 11.17 Software-Defined Networking, Virtualization, and Clustering | 333 |
|     Inside SDN: Planes, Interfaces, and the Controller as the Prize | 719 |
|     Network Functions Virtualization: Firewalls as Software | 165 |
|     Clusters That Survive Failure: Balancing, Failover, Quorum, and the Math | 760 |
| 11.18 Asset, Configuration, Change, and Patch Management | 658 |
|     Change Control in Detail: Classes, Impact Analysis, Freezes, and Drift | 583 |
|     Releasing Changes Safely: Staging, Canary, and Staged Rollouts | 2,402 |
| 11.19 Capstone and Group Project Ideas (Network Defense) | 269 |
| 11.20 How a Firewall Decides, and the Four Ways a Ruleset Lies | 78 |
|     The evaluation model is not universal, and the default is the part people get wrong | 320 |
|     A ruleset with three defects | 422 |
|     The four anomalies, named | 181 |
|     Why this is a tool problem | 163 |
|     Exercises | 189 |
|     Answer Key | 237 |
| 11.21 What Connection State Costs | 104 |
|     How big the table is | 149 |
|     How long an entry lives | 166 |
|     How fast an attacker fills it | 188 |
|     What happens when it is full | 49 |
|     What state buys, and the honest trade | 264 |
|     Exercises | 163 |
|     Answer Key | 248 |
| 11.22 Network Address Translation, and the Security It Does Not Provide | 128 |
|     What the standard actually says | 433 |
|     A column-by-column answer | 271 |
|     Carrier-grade NAT, and the arithmetic that broke attribution | 227 |
| 11.23 A Worked Segmentation of a Small Enterprise | 69 |
|     Step one: inventory, grouped by who owns the risk | 97 |
|     Step two: addresses and VLANs | 201 |
|     Step three: the decision count, which is the real cost | 103 |
|     Step four: the matrix, written as permitted flows only | 633 |
|     Step five: micro-segmentation, and why it is a different kind of problem | 115 |
|     Exercises | 127 |
|     Answer Key | 187 |
| 11.24 The 802.1Q Tag, and the Two Ways Out of a VLAN | 78 |
|     What a VLAN is, on the wire | 647 |
|     The native VLAN, which is the exception that the attacks live in | 76 |
|     Way out one: become a trunk | 101 |
|     Way out two: two tags, one strip | 384 |
|     The configuration that closes both | 280 |
|     Exercises | 128 |
|     Answer Key | 233 |
| 11.25 Egress Filtering, and the Price of Seeing Inside TLS | 118 |
|     Restrict the destinations | 201 |
|     Or inspect the contents, and pay for it | 367 |
| 11.26 SMB File Sharing on Windows and macOS, and How to Secure It | 200 |
|     How SMB works | 468 |
|     Turning sharing on in Windows | 356 |
|     Turning sharing on in macOS | 216 |
|     What the defaults do not protect: a measured example | 336 |
|     What attackers do with SMB | 430 |
|     Hardening Windows | 625 |
|     Hardening macOS | 320 |
|     Exercises | 266 |
|     Answer Key | 490 |
| 11.27 Authorization Models: Who Decides, and on What Basis | 50 |
|     The Access-Control Matrix | 149 |
|     Four Models | 267 |
|     Counting the Administration | 89 |
| 11.28 Case Study: Role-Based Access Control in a Large Bank | 41 |
|     How the Roles Were Built | 70 |
|     How Rights and Changes Were Controlled | 70 |
|     What to Learn From It | 67 |
| 11.29 Case Study: What a Cash Machine Sends in the Clear | 55 |
|     What the Auditors Found | 70 |
|     The Two Risks | 45 |
|     The Fixes, and the General Lesson | 86 |
| 11.30 Biometrics at Scale: Verification, Identification, and the Size of the List | 56 |
|     Why the List Size Multiplies the Errors | 168 |
|     Choosing a Threshold From the Purpose | 115 |
| 11.31 Identity as a Program: Proofing, Credentials, Access, and Trust | 39 |
|     The Three Parts | 99 |
|     Trust Frameworks | 117 |
|     The Joiner, Mover, and Leaver Test | 79 |
| 11.32 Planning a Server Before Installing It | 296 |
| 11.33 Reading and Setting Unix Permission Bits | 615 |
| 11.34 Securing the Applications on a Host | 259 |
| Chapter Summary | 404 |
| Why This Matters | 72 |
| News in Focus: Flat Networks and Nation-State Lateral Movement | 64 |
| Review Questions (MCQ) | 2,348 |
| Lab Assignment | 192 |
| Practice Questions: Authentication and Access Control | 1,730 |
| Guided Lab 1: Storing Secrets and Measuring Password Strength on Kali | 42 |
|     Part 0: Set up | 116 |
|     Part 1: Read the sign-in | 541 |
|     Part 2: Store and prove a secret | 1,046 |
|     Part 3: Put a number on password strength | 486 |
|     Part 4: Wrap up | 258 |
|     Part 5: On Your Own | 803 |
| Practice Questions: Operating System Security | 2,405 |
| Guided Lab 2: Reading Permission Bits and Finding the Privileged Programs | 34 |
|     Part 0: Set up | 89 |
|     Part 1: Classify the host weaknesses | 548 |
|     Part 2: Set, read, and reason about permissions | 799 |
|     Part 3: Convert and reason about modes | 397 |
|     Part 4: Wrap up | 197 |
|     Part 5: On Your Own | 744 |
| References | 3,724 |
```

### Chapter 12: Intrusion Detection and Prevention Systems

*24,037 markdown words (48.1 pages); 2,393 code words.* {ref}`Table G.15 <tbl-appg-15>` breaks the prose down by section.

```{table} Table G.15: Words by section, Chapter 12: Intrusion Detection and Prevention Systems
:name: tbl-appg-15

| Section | Words |
|---|---:|
| Learning Objectives | 202 |
| Key Terms | 559 |
| 12.1 Detection System Types | 127 |
|     Network-Based IDS and IPS | 141 |
|     Host-Based IDS | 49 |
|     Intrusion Detection Systems: What They Watch | 216 |
|     Intrusion Prevention Systems: From Alert to Action | 407 |
| 12.2 Detection Methods | 159 |
|     Signature-Based Detection | 133 |
|     Anomaly-Based Detection | 173 |
|     Stateful Protocol Analysis | 50 |
|     Detection Methods: Signature, Heuristic, and Anomaly | 548 |
| 12.3 SIEM and Log Aggregation | 123 |
|     SIEM Architecture | 292 |
|     SIEM Challenges | 59 |
|     SIEM, SOAR, XDR, and EDR: The Detection Stack | 300 |
| 12.4 UEBA and Threat Hunting | 54 |
|     User and Entity Behavior Analytics | 1,091 |
|     Threat Hunting | 168 |
|     Detection Engineering, Threat Hunting, and Deception | 350 |
| 12.5 The Cyber Kill Chain and MITRE ATT&CK | 708 |
| 12.6 Modern SOC Operations: EDR, XDR, SOAR, and Detection Engineering | 393 |
| 12.7 Writing Detection Rules: Snort, YARA, and Sigma | 457 |
| 12.8 SIEM Correlation and Tuning | 190 |
|     Exercises | 147 |
|     Answer Key | 149 |
| 12.9 Network Security Monitoring | 349 |
|     Passive, Active, and Real-Time Monitoring, and What Each One Misses | 403 |
| 12.10 Host Telemetry and EDR Internals | 164 |
| 12.11 Threat Hunting | 179 |
|     Hunting in DNS: Generated Names, Tunnels, and a Resolver That Says No | 282 |
|     Exercises | 126 |
|     Answer Key | 150 |
| 12.12 Deception: Honeypots and Honeytokens | 190 |
| 12.13 Log Sources, Normalization, and the SOC Workflow | 115 |
|     Log Management: Retention, Integrity, and the Questions Logs Must Survive | 677 |
|     Planning the Numbers: Storage, Retention Tiers, and Analyst Time | 465 |
| 12.14 Evading Detection | 159 |
|     Exercises | 131 |
|     Answer Key | 158 |
| 12.15 Case Study: Detecting an Intrusion Across the Kill Chain | 279 |
| 12.16 Measuring and Maturing Detection | 182 |
|     Continuous Monitoring as a Program | 280 |
|     Exercises | 143 |
|     Answer Key | 164 |
| 12.17 A Detection Content Library | 323 |
| 12.18 Lab: A Mini Detection Pipeline | 63 |
|     Exercises | 122 |
|     Answer Key | 159 |
| 12.19 Packet Analysis for Detection | 423 |
|     Exercises | 101 |
|     Answer Key | 146 |
| 12.20 Building and Tuning a Detection, End to End | 363 |
|     Exercises | 86 |
|     Answer Key | 143 |
| 12.21 Threat Hunting with the Logs You Already Have | 241 |
|     Hunt 1: the noisiest source of failed logins | 107 |
|     Hunt 2: a success after many failures from the same address | 258 |
|     Hunt 3: scanner user agents in the web logs | 234 |
|     Hunt 4: base64 blobs hidden in URLs | 186 |
|     Hunt 5: cron jobs that run from a temporary directory or pipe the web into a shell | 200 |
|     Hunt 6: every command run as root, and who reached for a shell | 228 |
|     Hunt 7: invert your normal egress ports | 226 |
|     A hunt is a habit, not a tool | 137 |
|     Exercises | 184 |
|     Answer Key | 288 |
| 12.22 The Base-Rate Fallacy: Why a Good Detector Produces Bad Alerts | 465 |
| 12.23 Distributed and Hybrid Intrusion Detection | 499 |
| 12.24 A Common Language for Alerts | 254 |
| Chapter Summary | 201 |
| Why This Matters | 85 |
| News in Focus: Breaches That Were Detectable but Missed | 220 |
| Review Questions (MCQ) | 434 |
| Lab Assignment | 216 |
| Practice Questions: Intrusion Detection | 2,181 |
| Guided Lab 1: Signatures, Anomalies, and the Math of Whether a Detector Works | 26 |
|     Part 0: Set up | 108 |
|     Part 1: Match the situation to the method | 487 |
|     Part 2: Be the detector | 652 |
|     Part 3: Compute whether the detector is any good | 509 |
|     Part 4: Wrap up | 228 |
|     Part 5: On Your Own | 822 |
| References | 498 |
```

### Chapter 13: Digital Forensics

*12,579 markdown words (25.2 pages); 875 code words.* {ref}`Table G.16 <tbl-appg-16>` breaks the prose down by section.

```{table} Table G.16: Words by section, Chapter 13: Digital Forensics
:name: tbl-appg-16

| Section | Words |
|---|---:|
| Learning Objectives | 99 |
| Key Terms | 285 |
| 13.1 Forensic Principles | 53 |
|     The Locard Exchange Principle | 69 |
|     Forensic Soundness | 345 |
|     The Forensic Process, Order of Volatility, and Chain of Custody | 234 |
| 13.2 Evidence Acquisition | 47 |
|     Write Blockers | 64 |
|     Forensic Imaging | 107 |
|     Hash Verification | 244 |
| 13.3 File System Forensics | 62 |
|     NTFS Artefacts | 174 |
|     Deleted Files and Unallocated Space | 60 |
|     Disk, Memory, and Mobile Forensics in Practice | 289 |
| 13.4 Memory Forensics | 58 |
|     Why Memory Matters | 54 |
|     Acquiring Memory | 56 |
|     Analyzing Memory with Volatility | 113 |
| 13.5 Network Forensics | 45 |
|     PCAP Analysis | 143 |
| 13.6 Anti-Forensics | 85 |
|     Countermeasures | 55 |
| 13.7 Artificial Intelligence in Digital Evidence Triage | 224 |
| 13.8 IoT Forensics and Explainable AI | 244 |
| 13.9 AI-Driven Cybercrime Analytics and Attribution | 374 |
| 13.10 Legal Admissibility and Reporting | 285 |
| 13.11 Cloud Forensics | 389 |
| 13.12 Disk Imaging and File Carving in Practice | 455 |
| 13.13 Memory Forensics with Volatility | 289 |
| 13.14 Timeline Analysis | 337 |
| 13.15 Windows Forensic Artifacts | 270 |
| 13.16 File System Internals for Investigators | 299 |
| 13.17 Mobile Device Forensics | 201 |
| 13.18 Email, Log, and Cloud-Account Forensics | 183 |
| 13.19 The Forensic Report and Expert Testimony | 139 |
|     Exercises | 146 |
|     Answer Key | 171 |
| 13.20 Acquisition in Practice: Live versus Dead, and Verification | 221 |
| 13.21 Anti-Forensics in Depth | 234 |
| 13.22 From Artifact to Narrative | 259 |
|     Exercises | 139 |
|     Answer Key | 148 |
| 13.23 Case Study: Reconstructing an Intrusion | 359 |
| 13.24 The Forensic Toolkit | 270 |
|     Exercises | 120 |
|     Answer Key | 165 |
| 13.25 Windows Event Log Reference for Investigators | 383 |
| 13.26 Lab: Parsing Artifacts at Scale | 50 |
|     Exercises | 135 |
|     Answer Key | 168 |
| 13.27 A Disk Forensics Walkthrough with The Sleuth Kit | 403 |
|     Exercises | 105 |
|     Answer Key | 127 |
| 13.28 Windows Registry Forensics in Depth | 482 |
|     Exercises | 97 |
|     Answer Key | 146 |
| 13.29 Artificial Intelligence in Digital Forensics | 401 |
|     Exercises | 95 |
|     Answer Key | 158 |
| Chapter Summary | 96 |
| Why This Matters | 76 |
| News in Focus: When Digital Forensic Evidence Decides a Case | 70 |
| Review Questions (MCQ) | 412 |
| Lab Assignment | 206 |
| References | 212 |
```

### Chapter 14: Incident Response

*16,811 markdown words (33.6 pages); 2,657 code words.* {ref}`Table G.17 <tbl-appg-17>` breaks the prose down by section.

```{table} Table G.17: Words by section, Chapter 14: Incident Response
:name: tbl-appg-17

| Section | Words |
|---|---:|
| Learning Objectives | 216 |
| Key Terms | 481 |
| 14.1 Incidents Versus Events | 63 |
|     Incident Severity Classification | 157 |
| 14.2 The NIST SP 800-61 Lifecycle | 13 |
|     Preparation | 123 |
|     Detection and Analysis | 209 |
|     Containment | 107 |
|     Eradication | 117 |
|     Recovery | 87 |
|     Post-Incident Activity | 164 |
|     NIST SP 800-61 Rev. 3 and the CSF 2.0 Framing | 139 |
| 14.3 Legal and Regulatory Obligations | 49 |
|     Breach Notification Laws | 60 |
|     Law Enforcement and Evidence Preservation | 68 |
| 14.4 The Assume-Breach Mindset | 133 |
| 14.5 Before, During, and After: An Operational IR Playbook | 482 |
| 14.6 Case Study: The Locky Ransomware Incident | 452 |
| 14.7 The CSIRT, Roles, and Communication | 297 |
| 14.8 Triage, Severity, Containment, and Recovery in Depth | 289 |
| 14.9 Postmortem, Metrics, and Exercises | 200 |
|     Five Whys and Fishbone Diagrams: Finding Causes, Not Culprits | 908 |
| 14.10 Playbooks, Ransomware Negotiation, and Executive Communication | 229 |
| 14.11 A Ransomware Incident, Hour by Hour | 587 |
| 14.12 Writing and Running Playbooks | 58 |
| 14.13 Evidence Handling and Communication Templates | 225 |
| 14.14 Tabletop Exercises and Purple Teaming | 119 |
|     Playbooks as Data, and Tabletop Exercises That Measure Something | 924 |
|     Exercises | 152 |
|     Answer Key | 197 |
| 14.15 Threat Intelligence and Attribution in Response | 206 |
|     Sharing Intelligence by Machine: STIX 2.1 and TAXII 2.1 | 1,079 |
| 14.16 Cloud and SaaS Incident Response | 189 |
| 14.17 A Second Scenario: A Data-Breach Investigation | 253 |
| 14.18 Metrics and Continuous Improvement | 144 |
|     Exercises | 163 |
|     Answer Key | 193 |
| 14.19 Incident Response for Operational Technology | 181 |
| 14.20 Insider and Account-Compromise Incidents | 196 |
| 14.21 Building the Response Program | 199 |
|     Exercises | 136 |
|     Answer Key | 144 |
| 14.22 Case Study: Business Email Compromise and Wire Fraud | 632 |
| 14.23 Coordinating with Law Enforcement, Insurers, and Regulators | 210 |
|     Exercises | 117 |
|     Answer Key | 157 |
| 14.24 Communication Templates | 240 |
| 14.25 A Ransomware Readiness Checklist | 205 |
| 14.26 Breach Notification Quick Reference | 253 |
|     Exercises | 123 |
|     Answer Key | 152 |
| 14.27 An Incident Report, Annotated | 447 |
|     Exercises | 93 |
|     Answer Key | 138 |
| 14.28 Containment Decisions Under Uncertainty | 361 |
|     Exercises | 89 |
|     Answer Key | 146 |
| 14.29 Incident Response at National Scale: Japan, October 2026 | 868 |
| Chapter Summary | 133 |
| Why This Matters | 75 |
| News in Focus: Attacker Dwell Time in Major Ransomware Incidents | 88 |
| Review Questions (MCQ) | 923 |
| Lab Assignment | 254 |
| References | 638 |
```

### Chapter 15: Malware Analysis

*65,184 markdown words (130.4 pages); 2,480 code words.* {ref}`Table G.18 <tbl-appg-18>` breaks the prose down by section.

```{table} Table G.18: Words by section, Chapter 15: Malware Analysis
:name: tbl-appg-18

| Section | Words |
|---|---:|
| Learning Objectives | 295 |
| Key Terms | 967 |
| 15.1 Malware Taxonomy | 52 |
|     Viruses and Worms | 81 |
|     Trojans and RATs | 53 |
|     Ransomware | 157 |
|     Rootkits | 65 |
|     Botnets and Command and Control | 233 |
| 15.2 Analysis Environment Setup | 123 |
|     Safe Lab Requirements | 101 |
|     REMnux and FlareVM | 209 |
| 15.3 Static Analysis | 55 |
|     File Identification | 86 |
|     PE Analysis | 93 |
|     YARA Rules | 76 |
|     Reverse Engineering Malware with Ghidra | 480 |
| 15.4 Dynamic Analysis | 40 |
|     Behavioral Monitoring Tools | 75 |
|     Common Malware Behaviors to Watch | 156 |
| 15.5 Anti-Analysis and Evasion Techniques | 45 |
|     VM and Sandbox Detection | 201 |
|     Packers and Obfuscators | 55 |
|     Fileless Malware | 44 |
| 15.6 Malware Analysis Report Structure | 73 |
| 15.7 Antivirus and Antimalware Defenses | 387 |
|     The Anti-* Family: Beyond Antivirus | 326 |
| 15.8 A Field Guide to Malware Types | 262 |
| 15.9 The Malware Lifecycle and a Ransomware Deep Dive | 372 |
|     Notable Ransomware Strains: LockBit 3.0 and Rorschach | 214 |
|     Free Recovery: The No More Ransom Project | 141 |
| 15.10 Software Reverse Engineering in Depth | 171 |
|     The Reverse-Engineering Workflow | 111 |
|     An x86 and x86-64 Assembly Primer | 394 |
|     The PE Format and the Windows API | 148 |
|     Disassemblers, Decompilers, and Debuggers | 115 |
|     Code Injection: DLL Injection and Process Injection | 199 |
|     Obfuscation and Deobfuscation | 156 |
|     Anti-Analysis: Anti-Disassembly, Anti-Debugging, and Anti-VM | 246 |
|     Packing and Unpacking | 145 |
|     Shellcode, Buffer Overflows, and Network Attacks | 381 |
|     Exercises | 169 |
|     Answer Key | 243 |
| 15.11 An End-to-End Analysis Walkthrough | 320 |
| 15.12 Extracting Indicators of Compromise | 196 |
|     Exercises | 127 |
|     Answer Key | 154 |
| 15.13 Ransomware Internals and the Criminal Economy | 258 |
| 15.14 Rootkits, Bootkits, and Firmware Malware | 487 |
| 15.15 Mobile and Cross-Platform Malware | 142 |
|     Exercises | 125 |
|     Answer Key | 184 |
| 15.16 Fileless and Living-off-the-Land Malware | 177 |
| 15.17 Worms, Botnets, and Supply-Chain Malware | 368 |
| 15.18 Threat Intelligence and Malware Families | 169 |
|     Exercises | 118 |
|     Answer Key | 453 |
| 15.19 Case Study: Dissecting a Ransomware Sample | 450 |
|     Exercises | 132 |
|     Answer Key | 169 |
| 15.20 A YARA Rule Cookbook | 457 |
| 15.21 Building and Operating an Analysis Lab | 231 |
|     Exercises | 114 |
|     Answer Key | 163 |
| 15.22 Reading x86-64 Disassembly | 492 |
|     How cmp and a Conditional Jump Build a Branch | 1,638 |
|     Exercises | 225 |
|     Answer Key | 318 |
| 15.23 Windows Internals for Malware Analysts | 770 |
|     Exercises | 94 |
|     Answer Key | 152 |
| 15.24 Obfuscation and Deobfuscation, Worked | 425 |
|     Exercises | 93 |
|     Answer Key | 147 |
| 15.25 A Dynamic Analysis Session | 369 |
|     Exercises | 104 |
|     Answer Key | 145 |
| 15.26 Analyzing Script and .NET Malware | 458 |
|     Exercises | 110 |
|     Answer Key | 167 |
| 15.27 Linux and ELF Malware Analysis | 612 |
|     Exercises | 94 |
|     Answer Key | 118 |
| 15.28 Extracting Malware Configuration at Scale | 406 |
|     Exercises | 87 |
|     Answer Key | 137 |
| 15.29 Case Study: The WannaCry Worm | 450 |
|     Inside EternalBlue: A 32-Bit Size Written as 16 Bits, the Check That Finds It, and SMBv1 Today | 1,085 |
|     Exercises | 100 |
|     Answer Key | 158 |
| 15.30 A Catalog of Anti-Analysis Techniques | 574 |
|     Exercises | 90 |
|     Answer Key | 175 |
| 15.31 Writing the Malware Analysis Report | 363 |
|     From Observation to Finding | 292 |
|     Exercises | 129 |
|     Answer Key | 207 |
| 15.32 Recognizing C++ in Disassembly | 674 |
|     Demangling Names with c++filt | 977 |
|     PE Versus the Microsoft C++ ABI: The Container and the Compiler's Rules | 1,278 |
|     Exercises | 148 |
|     Answer Key | 231 |
| 15.33 Covert and Stealthy Launching | 431 |
|     Exercises | 84 |
|     Answer Key | 189 |
| 15.34 Malware-Focused Network Signatures | 352 |
|     From Two Captures to One Rule | 528 |
|     Exercises | 127 |
|     Answer Key | 225 |
| 15.35 Debuggers, Disassemblers, and Kernel Debugging | 439 |
|     Exercises | 90 |
|     Answer Key | 169 |
| 15.36 AI-Assisted Reverse Engineering | 1,376 |
|     Agent Harnesses for Reverse Engineering: REA (2026) | 1,109 |
|     Exercises | 208 |
|     Answer Key | 454 |
| 15.37 A Linux-Only Reverse Engineering Workflow | 1,200 |
|     Translating an Address, Worked | 306 |
|     Exercises | 173 |
|     Answer Key | 417 |
| 15.38 From Source Code to Binary: Toolchains, Artifacts, and What Separates Malware from Software | 1,531 |
|     Exercises | 274 |
|     Answer Key | 652 |
| 15.39 Reverse Engineering as a Discipline: Software, Hardware, AI, Law, and Careers | 775 |
|     What Reverse Engineering Is, and Why It Is Done | 580 |
|     Is It Reverse Engineering? Four Questions and Twelve Cases | 1,260 |
|     Three Domains | 457 |
|     Reverse Engineering in Cybersecurity | 225 |
|     Law and Ethics | 532 |
|     A Case Worth Knowing | 200 |
|     Learning It, and Being Paid For It | 216 |
|     Exercises | 491 |
|     Answer Key | 820 |
| 15.40 The Disassembler Landscape: Ghidra, radare2, Cutter, IDA, and Binary Ninja | 848 |
| 15.41 The User and Kernel Boundary, and What Crosses It | 464 |
|     15.41.1 Before the boundary exists: the initramfs and the boot chain | 686 |
| 15.42 Tool Hygiene: Where the Data Goes, and Whether the Project Is Alive | 622 |
| 15.43 Number Representation for the Analyst | 76 |
|     Two's complement | 562 |
|     Endianness | 368 |
|     Reading a memory operand | 263 |
|     Exercises | 117 |
|     Answer Key | 142 |
| 15.44 Launching Versus Attaching: How a Debugger Takes Control | 136 |
|     15.44.1 The two control paths | 957 |
|     15.44.2 Linux: ptrace and the one-tracer rule | 507 |
|     15.44.3 Windows: DebugActiveProcess, kill on exit, and privilege | 316 |
|     15.44.4 macOS: task ports, entitlements, and System Integrity Protection | 126 |
|     15.44.5 IDEs and language runtimes: the cooperative attach | 333 |
|     15.44.6 Remote hosts and containers | 443 |
|     15.44.7 Why the distinction matters for analysis and security | 564 |
|     Exercises | 315 |
|     Answer Key | 656 |
| 15.45 Pointers and Process Memory for the Analyst | 512 |
|     Exercises | 120 |
|     Answer Key | 169 |
| 15.46 How Fast a Worm Spreads, and What Slows It Down | 410 |
| 15.47 Payloads: What Malware Does After It Arrives | 386 |
| 15.48 Prevention and Detection on the Endpoint | 397 |
| Chapter Summary | 250 |
| Why This Matters | 61 |
| News in Focus: WannaCry and the Worm That Used a Leaked Exploit (2017) | 286 |
| News in Focus: Fileless and Living-off-the-Land Attacks | 68 |
| Review Questions (MCQ) | 1,180 |
| Lab Assignment | 218 |
| Practice Questions: Malicious Software | 1,973 |
| Guided Lab 1: Fingerprinting Samples and Reading the Ransomware Economy | 48 |
|     Part 0: Set up | 109 |
|     Part 1: Classify the sample | 491 |
|     Part 2: Fingerprint, decode, and spot the beacon | 740 |
|     Part 3: Read the ransomware economy | 387 |
|     Part 4: Wrap up | 264 |
|     Part 5: On Your Own | 768 |
| Guided Lab 2: Static Triage of a Sample and the Cost of an Outage | 31 |
|     Part 0: Set up | 97 |
|     Part 1: Read the human attack | 540 |
|     Part 2: Profile the sample without running it | 715 |
|     Part 3: Put a number on the outage | 428 |
|     Part 4: Wrap up | 196 |
|     Part 5: On Your Own | 758 |
| References | 2,032 |
```

### Chapter 16: Capture the Flag and Competitive Security

*14,717 markdown words (29.4 pages); 818 code words.* {ref}`Table G.19 <tbl-appg-19>` breaks the prose down by section.

```{table} Table G.19: Words by section, Chapter 16: Capture the Flag and Competitive Security
:name: tbl-appg-19

| Section | Words |
|---|---:|
| Learning Objectives | 140 |
| Key Terms | 264 |
| 16.1 What Is a CTF? | 46 |
|     Jeopardy Format | 174 |
| 16.2 Category Deep Dives | 57 |
|     Web Challenges | 213 |
|     Forensics Challenges | 188 |
|     Cryptography Challenges | 204 |
|     Binary Exploitation (Pwn) | 140 |
|     Reverse Engineering | 118 |
|     Tooling, Chapter Mapping, and Workflow | 183 |
| 16.3 The National Cyber League (NCL) | 81 |
|     Structure of a Season | 146 |
|     Challenge Categories | 78 |
|     Scoring and the NICE Framework | 175 |
|     How to Prepare and Compete Well | 175 |
| 16.4 CTF Platforms for Learning | 141 |
| 16.5 CTF Skills and Professional Mapping | 136 |
| 16.6 Formats: Jeopardy, Attack-Defense, and King-of-the-Hill | 440 |
| 16.7 Why CTFs Build Real Skill | 280 |
| 16.8 Hosting a CTF and Competition Etiquette | 294 |
| 16.9 Notable Competitions: picoCTF, CyberPatriot, and the Collegiate Cyber Defense Competition | 250 |
|     Case Study Competitions: When the Deliverable Is a Recommendation | 362 |
| 16.10 A CTF Toolkit by Category | 550 |
| 16.11 Free Platforms and Cyber Ranges for Teaching | 400 |
| 16.12 The Reverse Engineering Category, End to End | 332 |
|     Eight Archetypes | 291 |
|     The Solve Loop | 324 |
|     A Worked Example | 414 |
|     The Write-Up | 95 |
|     Tooling, and One Constraint Worth Knowing | 157 |
|     Exercises | 246 |
|     Answer Key | 373 |
| 16.13 The Teaching and Research Toolkit: Cost and License | 595 |
| 16.14 A Two-Part Workshop: From CyberChef Challenges to a Case Briefing | 360 |
|     Telling the Three Families Apart | 498 |
|     Part 1: Five Challenges | 1,031 |
|     Part 2: Crack the Case | 1,265 |
|     Running the Workshop | 452 |
|     News in Focus: The Workshop's Mistakes in Recent Incidents | 1,344 |
| Chapter Summary | 164 |
| Why This Matters | 62 |
| News in Focus: Government-Sponsored CTF Competitions | 58 |
| Review Questions (MCQ) | 354 |
| Lab Assignment | 196 |
| References | 787 |
```

### Chapter 17: Emerging Threats and Future Challenges

*294,301 markdown words (588.6 pages); 61,103 code words.* {ref}`Table G.20 <tbl-appg-20>` breaks the prose down by section.

```{table} Table G.20: Words by section, Chapter 17: Emerging Threats and Future Challenges
:name: tbl-appg-20

| Section | Words |
|---|---:|
| Learning Objectives | 4,346 |
| Key Terms | 15,487 |
| 17.1 Post-Quantum Cryptography | 56 |
|     The Quantum Threat to Current Cryptography | 60 |
|     NIST PQC Standardization | 332 |
|     Quantum Key Distribution and the Quantum Horizon | 383 |
| 17.2 AI-Enabled Attacks and Defenses | 66 |
|     Offensive AI | 161 |
|     Defensive AI | 77 |
|     Agentic Offensive Frameworks: The ARTEX Case (2026) | 1,607 |
|     The OWASP Top 10 for LLM Applications (2026) | 382 |
|     Privacy in LLM Chat and AI Agents | 384 |
| 17.3 Pattern Matching, Machine Learning, and Deep Learning in Security | 63 |
|     Pattern Matching: Rules and Signatures | 123 |
|     Machine Learning: Learning Patterns from Data | 235 |
|     Deep Learning: Neural Networks at Scale | 364 |
|     Symbolic, Pattern, and Semantic AI: Three Ways to Hold Knowledge | 988 |
|     Machine Learning, Large Language Models, and the Architecture Families | 4,162 |
|     Narrow, Foundation, and Agentic AI; How Attention Computes; and Keeping Answers Current | 1,295 |
|     Regression Models: Least Squares, Penalties, and Logistic Regression | 1,225 |
|     AI Basics That Change a Security Decision: Model Types, Size, Training, Compression, Prompts, and Data | 1,865 |
|     Tokens, Not Letters, and a Finite Window: Tokenization, Text Normalization, and Context Limits | 1,403 |
|     Adversarial Machine Learning | 490 |
| 17.4 Privacy-Preserving and Collaborative Machine Learning | 463 |
|     Adversary Models for Collaborative Protocols: Behavior and Corruption | 2,011 |
|     Case Study: A Privacy-Preserving ML Research Program (SigML, SplitML, Fairis) | 6,555 |
|     Applied Privacy and Trust Systems | 858 |
| 17.5 Anomaly Detection Across Domains | 271 |
| 17.6 Modeling, Simulation, and Control for Security | 275 |
| 17.7 Probability Distributions in Security | 198 |
|     Four Distributions from Everyday Life | 3,541 |
|     The Laplace Distribution: A Sharp Peak, Heavier Tails, and Privacy Noise | 1,311 |
|     Other Symmetric Distributions: Peaks, Tails, and Kurtosis | 1,750 |
|     Peak Density: How High a Distribution Rises | 776 |
|     A Specialized Case: Soliton Distributions in Fountain Codes | 291 |
|     Exercises | 484 |
|     Answer Key | 777 |
| 17.8 Supply Chain Attacks | 95 |
|     Why Supply Chain Is a High-Value Target | 32 |
|     Notable Supply Chain Attack Patterns | 157 |
|     SBOM and Dependency Management | 1,446 |
|     Build Provenance with in-toto and SLSA | 2,165 |
|     Case Study: The LiteLLM 1.107.0 Release (October 2026) | 1,036 |
| 17.9 Cloud Security | 64 |
|     The Shared Responsibility Model | 270 |
|     Cloud-Native Threats | 34 |
|     Control Plane and Data Plane | 159 |
|     Static and Dynamic Stability | 165 |
|     Availability and Durability Risk | 205 |
|     Cloud Compute Audit and Security | 181 |
|     VPC and Cloud Network Isolation | 376 |
|     Service Models and Deployment Models: Who Runs Which Layer | 286 |
|     Cloud Compute Models: VMs, Containers, Serverless, and Edge | 347 |
|     Infrastructure as Code, Containers, and Monitoring: Terraform, Docker Compose, and Prometheus | 1,543 |
|     Closing the Metadata Path: What IMDSv2 Changes | 181 |
|     Cloud Service Scope, Resiliency, and Data Protection | 304 |
|     Reliability Properties: Availability, Resiliency, Reliability, Scalability, Elasticity, Durability | 293 |
|     Cloud Storage Models: Object, Block, and File | 894 |
|     Storage Media: Solid-State versus Hard Disk Drives | 1,233 |
|     Cryptographic Erase: Destroy the Key, Not the Data | 1,289 |
|     Tag Naming Conventions, and Why a Tag Is a Security Decision | 1,315 |
|     Load Balancers, Hypervisors, and Content Delivery | 274 |
|     Type 1 and Type 2 Hypervisors: Where the Line Blurs and Where Escapes Happen | 1,146 |
|     Running Virtual Machines Safely: Hyperjacking, Snapshots, Sprawl, and Hidden Traffic | 387 |
|     Cloud Security Services and the Cost of DDoS | 230 |
|     Event-Driven Architecture: Queues, Pub/Sub, and Event Buses | 226 |
|     AI for Security and Security for AI | 269 |
| 17.10 Internet of Things Security | 57 |
|     The IoT Attack Surface | 51 |
|     Consequences | 268 |
|     Smart-Home Energy Data and Privacy-Preserving Forecasting | 234 |
| 17.11 Zero-Day Markets and Disclosure | 46 |
|     The Zero-Day Economy | 54 |
|     Responsible Disclosure and Bug Bounties | 48 |
| 17.12 Securing AI Systems: Agentic AI, Red Teaming, and the Model Supply Chain | 497 |
|     Lab: Crafting an Adversarial Example | 83 |
|     Lattice Cryptography Meets Large Language Models: A Systems View | 406 |
|     Lab: Recognizing Prompt Injection | 104 |
|     Gandalf: Learning Prompt Injection Level by Level | 1,915 |
|     Case Study: AI Agents Inside Bank Accounts (October 2026) | 842 |
| 17.13 Securing AI in Practice: Governance, Data, Identity, and Operations | 192 |
|     AI Building Blocks That Shape the Attack Surface | 1,242 |
|     Evaluating Models Under Class Imbalance: Beyond Accuracy | 1,024 |
|     Four Ways Models Go Off Track: Concept Drift, Label Drift, Behavioral Drift, and Model Collapse | 2,643 |
|     Data Drift Between Regions: A Baseline per Region, Not per Service | 1,209 |
|     Measure, Then Manage: Drift Beyond Tolerance as a Reassessment Trigger | 1,098 |
|     Choosing Between RAG and Fine-Tuning: Knowledge Versus Behavior | 2,230 |
|     The PEFT Family and QLoRA: Fine-Tuning on Modest Hardware | 1,397 |
|     Vector Databases: Approximate Nearest Neighbor Search, Hybrid Retrieval, and Embedding Inversion | 2,589 |
|     Keeping Tenants Apart in One RAG System: A Pooled Filter, a Namespace per Tenant, or a Silo | 953 |
|     Governing AI: Laws, Standards, and Roles | 3,301 |
|     Running an AI Security Program: Charter, Structures, Roles, Inventory Tiers, and Risk Indicators | 2,322 |
|     Certificate, Attestation, or Guidance: ISO/IEC 42001, ISO/IEC 27701, SOC 2, and ISO/IEC 23894 | 1,606 |
|     How the Reports Are Made: SOC 2 Type 1 and Type 2, and CSA STAR for AI Level 1 and Level 2 | 1,463 |
|     Impact Versus Risk, Framework Claims, Vendor Triggers, Clinical Exceptions, and Training Results | 1,652 |
|     Article 25: When Another Party Becomes the Provider | 1,134 |
|     Article 53: The Training-Content Summary and the Copyright Policy | 2,275 |
|     Article 50 and Article 15: Transparency Versus Accuracy, Robustness, and Cybersecurity | 1,687 |
|     Social Scoring: Where the EU AI Act Draws the Line | 1,465 |
|     Responsible AI, Risk Assessment, and Human Oversight | 4,258 |
|     Testing a Hiring Model for Adverse Impact: The Four-Fifths Rule and Counterfactual Fairness | 3,052 |
|     Global and Local Explanations: Permutation Importance, SHAP, and Counterfactuals | 3,175 |
|     Concentration Risk: Many Processes, One Model | 1,306 |
|     Human Oversight Models: In the Loop, On the Loop, and In Command | 3,069 |
|     Protecting AI Data: Anonymization, Synthetic Data, and Unlearning | 4,839 |
|     Lab: Checking k-Anonymity Before a Release | 113 |
|     Attacks on k-Anonymous Releases: Homogeneity, Background Knowledge, Similarity, and Composition | 1,398 |
|     Differential Privacy for AI Training: Composition, Local DP, and DP-SGD | 1,274 |
|     Data Around the Model: Clean First, Inferred Traits, Personalized Prices, Health Data Outside HIPAA, and DSPM | 1,341 |
|     Protecting Models in Use: CPU TEEs and GPU Confidential Computing | 1,474 |
|     Attacks on Models: Inversion, Extraction, Membership Inference, and Poisoning | 1,622 |
|     Model Extraction Versus Model Inversion: Stealing the Model or Its Data | 2,998 |
|     Poisoning Up Close: Clean Labels, Hard Samples, and a Near-Constant Count | 1,762 |
|     Drift Is Not Poisoning, and Poisoning Need Not Drift | 726 |
|     Finding Poison at Scale: Tight Clusters and Outliers, Not Spot Checks or Random Deletion | 1,238 |
|     Web-Scale Datasets as URL Manifests: Link Rot, Split-View Poisoning, and Frontrunning | 1,250 |
|     Influence Analysis: Which Training Records Drove This Output? | 1,134 |
|     Model Integrity and Provenance: Signing, AI Bills of Materials, and Watermarks | 1,489 |
|     Open Datasets as a Supply Chain: An Intake Gate, Three Records, and the Advisory Join | 1,402 |
|     Model Cards and System Cards: The Model Versus the Deployed System | 1,170 |
|     Lab: Verifying a Model File Before Loading It | 134 |
|     Pickle Scanning: How Scanners Work and How They Are Evaded | 1,343 |
|     Trusting Derived Models: Quantized, Converted, and Fine-Tuned Copies | 886 |
|     Model Fingerprints: Recognizing Your Model and Its Derivatives | 1,173 |
|     Build Provenance for Model Files | 307 |
|     Content Credentials: Showing Where Media Came From | 1,562 |
|     Identity and Authorization for AI Agents | 1,994 |
|     Separation of Duties for AI Agents: Who Initiates and Who Approves | 2,319 |
|     Keeping Secrets Out of Reach: Brokered Credentials, Runtime Injection, Complete Revocation, and Every Copy Erased | 1,040 |
|     Identity Security Posture Management: Watching Every Identity at Once | 2,333 |
|     Who Watches the Data and the Apps: DSPM, CASB, SSPM, CSPM, and DLP | 1,322 |
|     Trust Nothing by Position: No Privilege Bit in Attention, Assume Breach, ABAC, and a Record for Every Non-Human Identity | 1,177 |
|     Buying Agent Governance: Microsoft 365 E5, E7, and Agent 365 | 1,009 |
|     Copilot, Security Copilot, and Securing Copilot: Three Jobs That Share a Name | 977 |
|     Prompt Injection as a Weakness: CWE-1427, CWE-1426, and the CVEs Behind Them | 933 |
|     Designing Agents to Contain Prompt Injection | 884 |
|     What an Agent Can Reach, and What Actually Confines It | 925 |
|     Browser Isolation for People and Agents | 931 |
|     MCP Tool Poisoning: When Tool Metadata Is the Attack | 1,215 |
|     Threat Modeling AI Systems, from STRIDE to MAESTRO | 1,624 |
|     One System, Five Lenses: STRIDE, PASTA, MAESTRO, and the Two OWASP Lists | 1,441 |
|     The OWASP Top 10 for Agentic Applications (2026) | 698 |
|     Architecture Decision Records: Writing Down Why, and When to Revisit | 680 |
|     Where to Look Up AI Threats: The OWASP Lists, MITRE ATLAS, the MIT AI Risk Repository, and the CVE Program | 1,701 |
|     Multi-Agent Systems and Coding Agents: Split Tasks, SHIELD, Agent Cards, Skills, and Tests That Prove Nothing | 1,096 |
|     AI in the Security Workflow: Assistants, MCP Servers, Low-Code Automations, and AI at the Change and CI/CD Gates | 1,052 |
|     Building and Running AI Platforms Securely | 3,002 |
|     Recording the Accelerator Stack: GPUs, Firmware, Drivers, Toolkits, and Security Settings | 1,222 |
|     Choosing an Inference Accelerator: Families, the Memory-Bandwidth Ceiling, and Benchmarks You Can Check | 997 |
|     How Chips Split the Work: Processor Types, MapReduce, Parameter Servers, and All-Reduce | 1,072 |
|     Prompts as Configuration Items: Detecting Unapproved Edits | 2,055 |
|     Chaos Testing for AI Services: Injected Failures of Models, Tools, and Stores | 1,191 |
|     NIST SP 800-218A: The SSDF Profile for Generative AI | 636 |
|     The Output Channel as an Exfiltration Path | 1,843 |
|     Monitoring and Responding to AI Incidents | 3,555 |
|     Recovering From an AI Incident: Freeze the Pipeline, One Timeline in UTC, and a Clean Point to Return To | 1,200 |
|     Running an AI Service Day to Day: Logs Worth Keeping, the Change Type for a New Data Source, Routing by Category, and a Staged Return | 1,174 |
|     Protecting AI Telemetry: Redact Before the SIEM | 908 |
|     Measuring a Redaction or DLP Control: Seeded Records, Misses, and False Hits | 925 |
|     Retrieval Telemetry: Which Documents Came Back, for Whom, and Under What Filter | 1,366 |
|     Hijacked AI Compute: ShadowRay, LLMjacking, and Signals That Disagree | 1,126 |
|     Runaway Agent Loops: Abnormal Consumption per Task | 1,494 |
|     Controls You Can Use During an Incident: Feature Flags, Run Limits, and Oversight That Can Act | 1,335 |
|     Sampling Temperature and Decoding: A Security View | 3,175 |
|     A Chatbot's Word Is the Company's Word: Liability, Enforced Limits, and Expected Variation | 1,041 |
|     Adversarial Robustness and Jailbreaks: Attacks, Defenses, and Guardrail Models | 1,613 |
|     FGSM, Gradient Masking, and the Accuracy-versus-Budget Curve | 1,341 |
|     Best-of-N Jailbreaking: Volume, Temperature Zero, and the Controls That Cap It | 1,186 |
|     A Guardrail Is One Layer: Measure It on Your Own Traffic, Defend Past It, and Assess the Joins | 1,048 |
|     The AI Gateway: Rate Limits, Token Budgets, Input Caps, and Modality Limits in Front of Every Model Call | 1,617 |
|     Open Weights: White-Box Access for Every Attacker | 1,170 |
|     Models Shipped to Devices: Extraction Is a Matter of Effort | 1,068 |
|     Evasion Across Three Layers: Packets, Programs, and Models | 1,088 |
|     Detection Models Under Pressure: Thresholds by Cost, Evasion Below the Line, Adversarial Training, and Clean Scans | 980 |
|     Testing AI Systems and Reporting Findings | 1,307 |
|     Inside PyRIT: Seeds, Attacks, Converters, Targets, Scorers, and Memory | 1,095 |
|     Success Rates Over Repeated Attempts: Intervals, Retries, and Per-Scenario Results | 1,168 |
|     Benchmark Contamination and Private Held-Out Sets | 994 |
|     Invariance, Directional, and Metamorphic Tests, and How They Differ from Robustness, Regression, and Calibration Tests | 1,100 |
|     Assurance That Holds Up: Seeded Cases Against Automation Bias, Verification at Load Time, a Living Threat Model, and Resold Model Access | 1,084 |
| 17.14 Big Data Security and Access Control | 576 |
|     Governing a Data Warehouse: Grants, Row Policies, Masking, and Watching the Queries | 925 |
| 17.15 Sandbox and Virtual-Machine Escape, and What "AI Escaped the Sandbox" Really Means | 1,171 |
|     What a Container Separates: Namespaces and Control Groups | 289 |
|     Seccomp Profiles: Filtering System Calls | 1,745 |
|     gVisor, Kata Containers, and MicroVMs: A Second Kernel Between the Workload and the Host | 1,894 |
|     QEMU: Three Uses, One Security Promise, and QEMU in a Browser | 1,032 |
|     Exercises | 177 |
|     Answer Key | 306 |
| 17.16 Election Security and Electronic Voting | 665 |
|     Risk-Limiting Audits Up Close: Why a Few Hundred Ballots Can Confirm Millions | 1,221 |
| 17.17 A Map of Open Research Problems | 517 |
| Chapter Summary | 981 |
| Why This Matters | 71 |
| News in Focus: The Post-Quantum Migration Begins | 225 |
| Review Questions (MCQ) | 30,136 |
| Lab Assignment | 360 |
| References | 25,958 |
```

### Chapter 18: Privacy, Law, and Information Governance

*26,577 markdown words (53.2 pages); 2,983 code words.* {ref}`Table G.21 <tbl-appg-21>` breaks the prose down by section.

```{table} Table G.21: Words by section, Chapter 18: Privacy, Law, and Information Governance
:name: tbl-appg-21

| Section | Words |
|---|---:|
| Learning Objectives | 520 |
| Key Terms | 1,456 |
| 18.1 Foundational Privacy Principles | 53 |
|     The 1973 HEW Report and Fair Information Practice Principles | 91 |
|     The OECD Privacy Guidelines | 109 |
| 18.2 GDPR | 54 |
|     Scope and Jurisdiction | 75 |
|     Lawful Bases for Processing | 138 |
|     Data Subject Rights | 135 |
|     GDPR Breach Notification | 264 |
|     International Transfers: Adequacy, Standard Contractual Clauses, and Schrems II | 262 |
|     Data in One Country, Provider in Another: The CLOUD Act, Article 48, and European Orders | 1,144 |
| 18.3 US Privacy Law | 72 |
|     HIPAA | 3,226 |
|     CCPA and the California Privacy Rights Act (CPRA) | 60 |
|     FERPA and COPPA | 46 |
|     Financial Data and Financial Controls: GLBA, the Safeguards Rule, FCRA, SOX, and FCPA | 1,131 |
| 18.4 PCI DSS | 59 |
|     Scope and Requirements | 73 |
|     Scoping and Cardholder Data Environment | 249 |
|     Card Data in Call Recordings | 283 |
| 18.5 Privacy by Design | 68 |
|     The Seven Foundational Principles | 60 |
|     Data Protection Impact Assessments | 515 |
| 18.6 The Fourth Amendment and the Reasonable Expectation of Privacy | 54 |
|     The Katz Reasonable-Expectation-of-Privacy Test | 314 |
|     The Third-Party Doctrine and Its Erosion | 147 |
|     Current Issue: Geofence Warrants and Chatrie v. United States | 375 |
|     What the Chatrie Oral Argument Signaled, and How the Court Ruled | 661 |
| 18.7 Entrapment versus Enticement in Investigations | 496 |
| 18.8 Computer-Crime Law: CFAA, DMCA, and the Ethical Hacker | 232 |
| 18.9 The Global Privacy Landscape and Breach Notification | 222 |
| 18.10 Cryptography, Lawful Access, and Privacy-Enhancing Technologies | 318 |
|     The Crypto Wars, 1993 to 2026: Export Limits, Their Long Tail, and Access Systems as Targets | 1,147 |
|     Hashing Is Not Anonymization: Keyed Hashes, Tokens, and What Differential Privacy Adds | 1,399 |
|     Delete, Archive, Encrypt, or Tag: What Each Does to Exposure, and Where Compelled Decryption Applies | 1,158 |
| 18.11 Anonymity Networks and Privacy-Focused Operating Systems | 898 |
|     Exercises | 124 |
|     Answer Key | 187 |
| 18.12 Mass Surveillance and the Reasonable Expectation of Privacy: Automated License Plate Readers | 575 |
|     Exercises | 119 |
|     Answer Key | 218 |
| 18.13 Case Study: An AI Scribe Across Germany and the United States | 452 |
|     The Four Controls | 364 |
|     Why the Shortcuts Fail | 185 |
| 18.14 Export Controls on AI Chips, Cloud Compute, and Models (2026) | 1,707 |
| Chapter Summary | 253 |
| Why This Matters | 50 |
| News in Focus: Billion-Euro GDPR Enforcement | 76 |
| Review Questions (MCQ) | 2,085 |
| Lab Assignment | 263 |
| References | 2,166 |
```

### Chapter 19: Security Governance, Policy, and Culture

*25,742 markdown words (51.5 pages); 1,545 code words.* {ref}`Table G.22 <tbl-appg-22>` breaks the prose down by section.

```{table} Table G.22: Words by section, Chapter 19: Security Governance, Policy, and Culture
:name: tbl-appg-22

| Section | Words |
|---|---:|
| Learning Objectives | 280 |
| Key Terms | 624 |
| 19.1 What Security Governance Is | 48 |
|     Why Governance Matters | 50 |
| 19.2 The CISO Role | 61 |
|     Strategic Responsibilities | 44 |
|     Organizational Models | 146 |
|     Reporting Lines and Independence | 102 |
| 19.3 The Policy Hierarchy | 62 |
|     Policy | 92 |
|     Standard | 47 |
|     Process | 157 |
|     Procedure | 54 |
|     Guideline | 217 |
|     A Worked Example: When Claude Ends an Abusive Chat | 1,918 |
| 19.4 Board-Level Security Reporting | 52 |
|     Communicating Risk in Business Language | 227 |
|     Key Metrics for Board Reporting | 137 |
|     Key Risk Indicators | 47 |
| 19.5 Security Culture | 63 |
|     What Culture Is and Why It Matters | 89 |
|     Tone at the Top | 66 |
|     Building a Positive Security Culture | 183 |
| 19.6 Common Compliance Frameworks | 262 |
|     Frameworks, Methodologies, and Tools | 117 |
|     NIST CSF, the Risk Management Framework (RMF), ISO/IEC 27001, and the RMF Compared | 222 |
|     FISMA in Depth | 275 |
|     NIST SP 800-53 in Depth | 316 |
|     FedRAMP in Depth | 449 |
| 19.7 NIST Cybersecurity Framework 2.0 and the Govern Function | 343 |
|     The NIST AI Risk Management Framework (AI RMF 1.0) | 343 |
|     The SI RMF 2.0 Draft (December 2026) | 312 |
|     CSF 2.0 versus AI RMF 1.0 | 261 |
| 19.8 Cybersecurity Governance at the Municipal Level | 135 |
|     Benchmarking Readiness with Automated Policy Analytics | 350 |
|     Governance and Supply-Chain Gaps | 349 |
|     When a State Portal Goes Dark: Maryland's BEACON Outage, December 2026 | 2,013 |
|     Compliance Reports, Certifications, and Agreements | 471 |
| 19.9 Governance, Risk, and Compliance (GRC) as an Integrated Discipline | 229 |
| 19.10 Audits, Assurance, and Security Maturity | 259 |
|     Writing a Finding That Gets Fixed | 519 |
| 19.11 Third-Party Risk and the Human Layer of Governance | 344 |
| 19.12 What a Security Program Costs, and How It Gets Funded | 100 |
|     A build-up, with numbers | 228 |
|     Sticker price is not cost | 151 |
|     Exercises | 103 |
|     Answer Key | 88 |
|     The Security Poverty Line: Who Cannot Buy the Program Above, and How They Cope | 1,081 |
| 19.13 Risk Appetite and Tolerance, Written So a Board Can Act on Them | 145 |
|     Writing appetite in numbers | 256 |
| 19.14 The Three Lines Model, and the Criticisms of It | 361 |
|     Where it breaks, and what its critics say | 186 |
| 19.15 One Control at Four Levels, and the Metadata That Makes It Auditable | 258 |
|     The verb decides everything, and the header block proves it | 179 |
| 19.16 Exceptions and Risk Acceptance, Where Governance Usually Fails | 363 |
|     The arithmetic that decides whether the register survives | 187 |
| 19.17 Metrics That Survive an Executive Audience | 62 |
|     Why the mean misleads, worked | 192 |
|     The vanity metric this field cannot let go of | 243 |
|     Exercises | 94 |
|     Answer Key | 117 |
| 19.18 Committees, Decision Rights, and Who Actually Decides | 175 |
|     Decision rights on one real decision | 401 |
| 19.19 Third-Party and Supply-Chain Governance | 236 |
|     What the artifacts prove, and which clauses work | 212 |
| 19.20 The CISO Reporting Line, and What the Evidence Actually Says | 135 |
|     What the data shows, and what it does not | 323 |
| 19.21 Duties That Reach Officers Personally | 46 |
|     The SEC cybersecurity disclosure rules | 316 |
|     SolarWinds, and what it established | 140 |
|     New York's Part 500, where governance produces a signature | 182 |
|     One conviction, and two duties abroad | 260 |
|     Exercises | 123 |
|     Answer Key | 142 |
| 19.22 Tabletop Exercises at Board Level | 155 |
|     A worked inject | 225 |
| 19.23 Measuring Culture Instead of Asserting It | 270 |
|     What the evidence says about the standard intervention | 166 |
|     Exercises | 111 |
|     Answer Key | 138 |
| 19.24 Security Across the Four Stages of Employment | 539 |
| 19.25 E-Mail and Internet Use Policies | 387 |
| Chapter Summary | 298 |
| Why This Matters | 63 |
| News in Focus: What the SolarWinds Case Did and Did Not Settle | 321 |
| Review Questions (MCQ) | 1,404 |
| Lab Assignment | 243 |
| Practice Questions: Human Resources Security | 412 |
| References | 1,420 |
```

### Chapter 20: Industrial Control Systems and OT Security

*15,940 markdown words (31.9 pages); 445 code words.* {ref}`Table G.23 <tbl-appg-23>` breaks the prose down by section.

```{table} Table G.23: Words by section, Chapter 20: Industrial Control Systems and OT Security
:name: tbl-appg-23

| Section | Words |
|---|---:|
| Learning Objectives | 173 |
| Key Terms | 428 |
| 20.1 IT Versus OT: A Fundamental Difference in Priorities | 75 |
|     Safety as the Overriding Priority | 57 |
| 20.2 ICS Components | 58 |
|     Programmable Logic Controllers | 72 |
|     SCADA Systems | 53 |
|     Human-Machine Interfaces | 224 |
| 20.3 The Purdue Model and Network Segmentation | 555 |
|     The Industrial DMZ | 57 |
|     Air Gaps and Their Limitations | 66 |
| 20.4 OT-Specific Security Challenges | 54 |
|     Legacy Equipment and Long Lifecycles | 69 |
|     Availability Requirements | 51 |
|     Protocol Insecurity | 65 |
| 20.5 ICS Malware Case Studies | 52 |
|     Stuxnet (2010) | 197 |
|     Industroyer/CRASHOVERRIDE (2016) | 93 |
|     TRITON/TRISIS (2017) | 56 |
| 20.6 IEC 62443 and NIST SP 800-82 | 47 |
|     IEC 62443 | 49 |
|     NIST SP 800-82 | 41 |
| 20.7 OT Defense-in-Depth | 277 |
| 20.8 OT Incident Response, Safety, and Resilience | 557 |
| 20.9 Why OT Networks Stay Flat | 97 |
|     Four reasons the flatness is load bearing | 362 |
|     What the Purdue model assumes, and what breaks it | 231 |
|     Where to start when you cannot re-architect | 77 |
| 20.10 The Protocols, and Why the Old Ones Cannot Authenticate Anything | 65 |
|     Modbus, byte by byte | 646 |
|     The rest of the family | 507 |
|     Why the old designs cannot simply be fixed | 160 |
|     Exercises | 138 |
|     Answer Key | 210 |
| 20.11 Safety Instrumented Systems, and Where Safety and Security Collide | 59 |
|     The problem an independent layer solves | 436 |
|     The arithmetic, with real numbers | 516 |
|     Five places the two disciplines actually collide | 375 |
|     Exercises | 169 |
|     Answer Key | 189 |
| 20.12 IEC 62443 in Practice: Zones, Conduits, and Security Levels | 67 |
|     Which part answers which question | 214 |
|     The seven foundational requirements | 118 |
|     Three different security levels, and why people confuse them | 178 |
|     The method: seven steps to a zone and conduit model | 500 |
|     A worked partition | 225 |
| 20.13 NERC CIP: What Happens When OT Security Is Mandatory | 228 |
|     The patch clock, worked | 200 |
|     The reporting clock | 109 |
|     What was added most recently | 128 |
|     Exercises | 137 |
|     Answer Key | 171 |
| 20.14 The Incidents That Changed Practice | 1,193 |
|     Cyber Warfare, Cyber Operations, and the Law of Armed Conflict | 491 |
| 20.15 Why Active Scanning Is Dangerous, and What Passive Monitoring Buys | 45 |
|     The mechanism of harm | 363 |
|     What passive monitoring sees, and what it misses | 436 |
|     Where active discovery is still appropriate | 78 |
| 20.16 Patching You Cannot Do, Access You Cannot Refuse, Response You Cannot Rush | 43 |
|     Vulnerability management without patching | 371 |
|     Remote access, which you cannot simply forbid | 308 |
|     Response you cannot rush | 300 |
|     Exercises | 136 |
|     Answer Key | 183 |
| Chapter Summary | 176 |
| Why This Matters | 79 |
| News in Focus: Attacks on Water-Treatment Facilities | 423 |
| Review Questions (MCQ) | 671 |
| Lab Assignment | 236 |
| References | 310 |
```

### Appendix A: Security Command Reference

*2,022 markdown words (4.0 pages); 0 code words.* {ref}`Table G.24 <tbl-appg-24>` breaks the prose down by section.

```{table} Table G.24: Words by section, Appendix A: Security Command Reference
:name: tbl-appg-24

| Section | Words |
|---|---:|
| Network Scanning and Enumeration | 37 |
|     Nmap | 129 |
|     DNS Enumeration | 79 |
|     Web Enumeration | 70 |
| Password and Credential Tools | 98 |
| Forensics | 121 |
| Network Analysis | 79 |
| Cryptography | 111 |
| Python One-Liners | 72 |
| Security Tools Reference | 30 |
|     Metasploit Framework (exploitation, Chapter 9) | 39 |
|     Wireshark / tshark (packet analysis, Chapters 3, 8) | 36 |
|     hping3 (packet crafting / testing, Chapters 3, 8) | 40 |
|     LOIC (Low Orbit Ion Cannon) (DoS demonstration, Chapter 3) | 27 |
|     Nmap (scanning and mapping, Chapters 7, 8) | 36 |
|     John the Ripper (password cracking, Chapters 2 and 9) | 22 |
|     Hashcat (GPU password cracking, Chapters 2 and 9) | 31 |
|     Aircrack-ng (wireless auditing, Chapters 3, 16) | 40 |
|     Snort (intrusion detection/prevention, Chapters 12, 17) | 50 |
|     Zeek (network security monitoring, Chapters 12, 17) | 54 |
|     pfSense (firewall / router, Chapters 11, 17) | 103 |
| OWASP Tools and Projects | 43 |
|     ZAP (Zed Attack Proxy) (web app testing, Chapter 10) | 74 |
|     OWASP WebGoat (deliberately vulnerable app, Chapters 6, 10) | 43 |
|     OWASP Juice Shop (deliberately vulnerable app, Chapter 10) | 27 |
|     OWASP Amass (attack-surface discovery, Chapter 7) | 33 |
|     OWASP Dependency-Check (software composition analysis, Chapters 5, 10) | 80 |
| Reverse Engineering with Ghidra | 388 |
```

### Appendix B: Glossary

*7,189 markdown words (14.4 pages); 0 code words.* {ref}`Table G.25 <tbl-appg-25>` breaks the prose down by section.

```{table} Table G.25: Words by section, Appendix B: Glossary
:name: tbl-appg-25

| Section | Words |
|---|---:|
| Acronyms Used in More Than One Chapter | 1,434 |
| Cloud and Infrastructure Terminology | 1,514 |
| Adversary and Threat-Model Terminology | 581 |
| Reverse Engineering Acronyms and Notation | 54 |
|     Executable formats and file structure | 284 |
|     Processor and architecture | 134 |
|     Windows internals | 148 |
|     Tools and projects | 289 |
|     Standards, law and certification | 157 |
|     Notation that is not an acronym | 102 |
| Cryptography Terms from the FOLDOC Category | 1,269 |
```

### Appendix C: Certification Mapping

*7,291 markdown words (14.6 pages); 0 code words.* {ref}`Table G.26 <tbl-appg-26>` breaks the prose down by section.

```{table} Table G.26: Words by section, Appendix C: Certification Mapping
:name: tbl-appg-26

| Section | Words |
|---|---:|
| C.1 (ISC)2 CISSP - 8 Domains | 240 |
| C.2 CompTIA Security+ SY0-701 - 5 Domains | 186 |
| C.3 EC-Council CEH v13 - 9 Domains | 242 |
| C.4 ISACA CISA - 5 Domains | 194 |
| C.5 (ISC)2 CGRC / CAP - 7 Job Practice Areas (the NIST Risk Management Framework, RMF) | 234 |
| C.6 (ISC)2 SSCP - 7 Domains | 162 |
| C.7 (ISC)2 Certified in Cybersecurity (CC) - 5 Domains | 179 |
| C.8 GIAC GREM (Reverse Engineering Malware) - Topic Areas | 175 |
| C.9 ISC2 AI Security Certification (Pilot) - 6 Domains | 1,659 |
| C.10 CompTIA SecAI+ (CY0-001) - 4 Domains | 1,095 |
| C.11 ISACA AAISM - 3 Domains | 972 |
| C.12 Chapter-to-Certification Coverage Matrix | 441 |
| C.13 The Wider AI Security and Governance Credential Landscape | 1,212 |
```

### Appendix D: ABET Outcomes, Bloom's Taxonomy, and Career Readiness Mapping

*1,998 markdown words (4.0 pages); 0 code words.* {ref}`Table G.27 <tbl-appg-27>` breaks the prose down by section.

```{table} Table G.27: Words by section, Appendix D: ABET Outcomes, Bloom's Taxonomy, and Career Readiness Mapping
:name: tbl-appg-27

| Section | Words |
|---|---:|
| ABET Student Outcomes (computing programs, Criterion 3) | 277 |
| Bloom's Revised Cognitive Taxonomy (lowest to highest order) | 152 |
| NACE Career Readiness Competencies | 241 |
| Chapter Mapping | 847 |
| Coverage Summary | 228 |
| References | 107 |
```

### Appendix E: Selected Works by the Author

*1,942 markdown words (3.9 pages); 0 code words.* {ref}`Table G.28 <tbl-appg-28>` breaks the prose down by section.

```{table} Table G.28: Words by section, Appendix E: Selected Works by the Author
:name: tbl-appg-28

| Section | Words |
|---|---:|
| Cryptography and Privacy-Preserving Computation | 311 |
| Privacy-Preserving Machine Learning and Emerging Topics | 233 |
| Security Analytics, Monitoring, and Detection | 99 |
| Networking, Wireless, and Packet Analysis | 163 |
| Offensive Security, Social Engineering, and Capture the Flag | 179 |
| Software, Systems, Data, and Governance | 465 |
| Additional Notes, Talks, and Early Works (by topic) | 405 |
```

### Appendix F: Companion Code and Repositories

*1,361 markdown words (2.7 pages); 0 code words.* {ref}`Table G.29 <tbl-appg-29>` breaks the prose down by section.

```{table} Table G.29: Words by section, Appendix F: Companion Code and Repositories
:name: tbl-appg-29

| Section | Words |
|---|---:|
| Worked Code Examples in This Book | 450 |
| Author Repositories (github.com/devharsh) | 246 |
| Computer Tips Organization (github.com/com-puter-tips) | 241 |
| Companion Blog Tutorials (com.puter.tips) | 350 |
```

### Appendix H: Capstone and Group Project Ideas

*3,000 markdown words (6.0 pages); 0 code words.* {ref}`Table G.30 <tbl-appg-30>` breaks the prose down by section.

```{table} Table G.30: Words by section, Appendix H: Capstone and Group Project Ideas
:name: tbl-appg-30

| Section | Words |
|---|---:|
| H.1 Deliverables and Scholarly Lifecycle | 85 |
| H.2 Track 1: Advanced Research, Innovation, and Privacy-Preserving Systems | 170 |
| H.3 Track 2: Autonomous Threats, AI Security, and Offensive Security | 77 |
| H.4 Track 3: Specialized Technical Tools and Ethical Hacking | 156 |
| H.5 Track 4: Defensive Security, Detection, and Digital Forensics | 88 |
| H.6 Track 5: Penetration Testing, Governance, Privacy, and Society | 208 |
| H.7 Track 6: Encoding, Provenance, and Data Integrity | 816 |
| H.8 GitHub Submission Standards | 71 |
| H.9 Approved Preprint Servers for DOI Generation | 34 |
| H.10 Where to Publish Each Type of Research Output (Free Platforms) | 906 |
| H.11 Example Completed Student Projects (Spring 2026) | 195 |
```

### Appendix I: Protocol Security Reference

*4,838 markdown words (9.7 pages); 0 code words.* {ref}`Table G.31 <tbl-appg-31>` breaks the prose down by section.

```{table} Table G.31: Words by section, Appendix I: Protocol Security Reference
:name: tbl-appg-31

| Section | Words |
|---|---:|
| I.1 Internet and Transport Layer | 353 |
| I.2 Naming and Address Assignment | 338 |
| I.3 Web, Transport Security, and Identity | 463 |
| I.4 Email | 189 |
| I.5 File Transfer, Remote Access, and Sharing | 405 |
| I.6 Management, Authentication, Time, and Logging | 369 |
| I.7 VPN and Tunneling | 299 |
| I.8 Routing, Switching, and Redundancy | 272 |
| I.9 Wireless | 197 |
| I.10 Multimedia, Messaging, IoT, and Discovery | 404 |
| I.11 Industrial Control Systems and Operational Technology | 247 |
| I.12 Storage Interfaces | 171 |
| I.13 How to Use This Reference | 127 |
```

### Appendix J: Course Materials and Sample Assignments

*2,590 markdown words (5.2 pages); 0 code words.* {ref}`Table G.32 <tbl-appg-32>` breaks the prose down by section.

```{table} Table G.32: Words by section, Appendix J: Course Materials and Sample Assignments
:name: tbl-appg-32

| Section | Words |
|---|---:|
| J.1 Source-Materials Coverage Map | 628 |
|     J.1.1 Software Reverse Engineering: A Malware-Analysis Course Map | 342 |
|     J.1.2 Three Systems- and Network-Security Course Maps | 644 |
| J.2 Sample Lecture Modules | 28 |
|     J.2.1 Social Engineering and the Human Attack Surface (pairs with Chapter 4) | 180 |
|     J.2.2 Ethical Hacking Foundations (pairs with Chapters 1, 5, and 6) | 131 |
|     J.2.3 Intrusion Detection and Prevention Systems (pairs with Chapters 11 and 12) | 139 |
| J.3 Sample Assignments and Group Projects | 321 |
| J.4 Adapting These Materials | 102 |
```
