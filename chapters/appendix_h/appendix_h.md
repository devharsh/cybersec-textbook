# Appendix H: Capstone and Group Project Ideas

This appendix collects team-project ideas suitable for a semester-long capstone or final group project in any
cybersecurity course or self-study program. The ideas are organized into research tracks and each is mapped to
the chapters that develop the underlying material, so a team can study, build, and critically evaluate a real
cybersecurity tool or controlled exploit, and reflect on its societal, ethical, legal, and policy implications.
Teams may pick an idea as written or use it as a starting point for an original, instructor-approved topic.

```{note}
Taken together, the tracks below provide at least one project idea mapped to every chapter of the book
(Chapters 1 through 20), so a team can find a capstone aligned with any part of the curriculum.
```

```{admonition} Ethical mandate (read first)
:class: warning
All technical work must be conducted **ethically and only within controlled, authorized environments**.
Offensive techniques (exploitation, phishing simulation, Wi-Fi auditing, fuzzing) must target only systems you
own or have explicit written permission to test, in line with the legal and professional-responsibility
material of Chapters 6 and 18. Build deliberately vulnerable labs (DVWA, WebGoat, Metasploitable) or use your
own infrastructure; never test third parties.
```

## H.1 Deliverables and Scholarly Lifecycle

A rigorous capstone mirrors a real research-and-development lifecycle over roughly sixteen weeks: topic
selection, proposal, literature review, methodological design, implementation, evaluation, and dissemination.
Typical required deliverables include:

- a professional scholarly **manuscript** (for example 20+ pages, single-spaced, with a similarity score below
  20 percent);
- a formal **preprint** with a Digital Object Identifier (DOI);
- a **live technical demonstration** of a working proof of concept (for example in Kali Linux);
- a public **GitHub repository** showing professional software-engineering practice and contributions from all
  team members.

## H.2 Track 1: Advanced Research, Innovation, and Privacy-Preserving Systems

These map to Chapters 2 and 17 (cryptography, privacy-preserving machine learning, emerging topics).

- **AI-powered offensive cybersecurity agent** for Capture-the-Flag competitions (an autonomous agent that
  solves CTF challenges and resists prompt injection and code obfuscation). (Ch. 16, Ch. 17)
- **Hybrid privacy-preserving analytics** combining Fully Homomorphic Encryption and Secure Multi-Party
  Computation (for example collaborative fraud detection across institutions). (Ch. 2, Ch. 17)
- **Fully Homomorphic Encryption in distributed tax or audit systems** (privacy-enhanced civic analytics).
  (Ch. 2, Ch. 17)
- **Split-learning architectures** for on-device privacy protection. (Ch. 17)
- **Deepfake detection using polynomial approximation** of facial micro-expressions (an error-detection
  framing). (Ch. 2, Ch. 17)
- **Comparative evaluation of post-quantum cryptography** schemes (lattice-, hash-, and isogeny-based) for
  enterprise migration. (Ch. 2, Ch. 17)
- **Automated malware attribution** using large-language-model embeddings and graph neural networks. (Ch. 15,
  Ch. 17)
- **Adaptive deep-learning systems for real-time fraud detection.** (Ch. 17)
- **Dynamic risk management for third-party and supply-chain vulnerabilities.** (Ch. 5, Ch. 17)
- **Zero-Trust Architecture migration and enterprise design proposal.** (Ch. 11)

## H.3 Track 2: Autonomous Threats, AI Security, and Offensive Security

These map to Chapters 4, 6, 9, and 12.

- **Agentic AI for offensive Capture-the-Flag challenges.** (Ch. 16, Ch. 17)
- **Automated deepfake-detection logic using nonlinear modeling.** (Ch. 17)
- **Modern phishing simulation and human-risk analysis**: a multi-stage spear-phishing campaign using OSINT
  reconnaissance, controlled spoofed landing pages, and phish-rate analytics. (Ch. 4, Ch. 7)
- **Adversary emulation and detection engineering** using MITRE ATT&CK: emulate a known threat and build the
  detections for it. (Ch. 9, Ch. 12)

## H.4 Track 3: Specialized Technical Tools and Ethical Hacking

These map to Chapters 3, 8, 9, 10, 16, and 17.

- **Simplified mobile API vulnerability scanner** for Broken Access Control and insecure direct object references, IDOR (modify object
  identifiers across API endpoints through an intercepting proxy). (Ch. 10)
- **Mobile application vulnerability analysis** using Frida or mitmproxy. (Ch. 16)
- **Automated web-application fuzzer** (boundary-value, mutation, and generation fuzzing; boofuzz, Atheris).
  (Ch. 10)
- **Network protocol analyzer and packet sniffer** (Scapy, libpcap). (Ch. 3, Ch. 8, Ch. 11)
- **Wi-Fi security auditing tool** for authorized hardware only. (Ch. 16)
- **Hardware security analysis of embedded systems** using firmware extraction. (Ch. 1, Ch. 20)
- **Ethical exploit-development proof of concept** using a controlled stack-based buffer overflow. (Ch. 9)
- **Exploit-development framework** for controlled environments. (Ch. 9)
- **Cloud security misconfiguration auditing** with Infrastructure-as-Code ("shift-left") scanning. (Ch. 17)
- **Container security scanner** for Docker images. (Ch. 17)
- **Cloud security posture assessment tool** across major providers. (Ch. 17)

## H.5 Track 4: Defensive Security, Detection, and Digital Forensics

These map to Chapters 11, 12, 13, and 14.

- **Lightweight SIEM**: ingest logs and flow records, correlate events, and raise alerts. (Ch. 12)
- **Network detection and visibility tool**: build flow analysis or anomaly detection over captured traffic.
  (Ch. 11, Ch. 12)
- **Digital Forensics and Incident Response (DFIR) playbook** for a ransomware (or business-email-compromise)
  scenario, including a tabletop exercise. (Ch. 13, Ch. 14)
- **AI-assisted digital-evidence triage** prototype with explainable outputs. (Ch. 13)
- **Honeypot or deception toolkit** that captures and characterizes attacker interactions. (Ch. 11)

## H.6 Track 5: Penetration Testing, Governance, Privacy, and Society

These map to Chapters 6, 18, and 19, the methodology, legal, and governance dimensions of security.

- **Full-scope penetration test with rules of engagement and a professional report**: plan and execute an
  authorized assessment end to end (scoping, recon, scanning, exploitation, reporting), producing a
  client-grade report with CVSS-rated findings and remediation. (Ch. 6, Ch. 8, Ch. 9, Ch. 10)
- **Coordinated vulnerability-disclosure and computer-crime-law analysis**: design a responsible-disclosure
  policy and analyze the legal boundaries (authorization, CFAA/DMCA) that govern security testing. (Ch. 6,
  Ch. 18)
- **Privacy-compliance assistant**: a tool that checks a data-handling workflow or privacy policy against GDPR, the California Consumer Privacy Act (CCPA) and the California Privacy Rights Act (CPRA) requirements (data-subject rights, breach-notification clocks) and flags gaps. (Ch. 18)
- **Data-subject-access-request (DSAR) / breach-notification workflow tool**: automate the intake, tracking,
  and deadline management of privacy requests and breach reporting. (Ch. 18)
- **Governance, risk and compliance (GRC) and security-policy maturity assessment**: map an organization's controls and policies to NIST CSF 2.0
  or ISO/IEC 27001 and produce a maturity-tier scorecard with prioritized recommendations. (Ch. 19)
- **Societal and ethical impact analysis of a security technology**: a scholarly evaluation of a chosen
  technology's effects on privacy, trust, equity, and policy (the cybersecurity-and-society perspective).
  (Ch. 18, Ch. 19)

## H.7 Track 6: Encoding, Provenance, and Data Integrity

These start from a file format or a wire format rather than from a system or a network. They map to
Chapters 2, 13, 15, and 18. Each is scoped so a semester produces a measurement rather than an opinion, and
each has a genuinely open question at its center rather than a solved one.

- **Privacy leakage when the same image crosses different platforms**: build a controlled corpus of images
  carrying known Exif, GPS, and maker-note fields, send each through several messaging and social platforms,
  and recover what survived. Measure three layers separately: which metadata fields are stripped, kept, or
  newly added; whether the recompression itself fingerprints the platform, since quantization tables and
  chroma subsampling have been used for source attribution; and whether any platform-assigned identifier
  persists. The honest gap is that the empirical per-platform studies date from the 2011 to 2019 JPEG era, so
  a current measurement is a contribution rather than a repetition. Extend it by asking whether Coalition for Content Provenance and Authenticity (C2PA) Content
  Credentials survive the same round trip, and whether a manifest that does survive has quietly become a
  cross-context tracking identifier. (Ch. 13, Ch. 18)
- **Allergen-aware menu presentation, and whether the data underneath can be trusted**: the finding comes
  before the code. In the United States, the Food Allergen Labeling and Consumer Protection Act (FALCPA) labels packaged food and the FASTER Act recognizes sesame as
  the ninth major allergen, but the law largely excludes restaurant food, so no federal rule requires a menu
  to declare allergens at all. In the European Union, Regulation (EU) No 1169/2011 does require disclosure for
  the fourteen allergens in Annex II, including for non-prepacked food under Article 44, while leaving the
  presentation to member states. On top of that asymmetry sits a data gap: schema.org models menus and menu
  items but has no allergen property, pending or otherwise. Design one, implement a filter that renders a menu
  for a given allergen profile, then audit published restaurant or delivery-app allergen data against the dish
  descriptions and report the disagreement rate, counting a missing field and a wrong field as different
  failures. Any such tool is an aid and never a substitute for asking the kitchen, and the paper must say so.
  (Ch. 18, Ch. 19)
- **The quick response (QR) code authentication function inside a QR code**: a QR code is a container, not a security
  mechanism. Reverse two or three deployed schemes end to end and state precisely what each authenticates. The
  EU Digital COVID Certificate is the cleanest teaching case because its specification pins every layer: a Concise Binary Object Representation (CBOR) Web Token (RFC 8392) signed with CBOR Object Signing and Encryption (COSE) (RFC 9052) using ES256, zlib compressed, Base45 encoded, prefixed
  `HC1:`. Compare it against the Swiss QR-bill, an EMVCo payment QR, and a W3C Verifiable Credential. The open
  problem is worth naming in the abstract: every deployed scheme authenticates the payload and none
  authenticates placement, so a sticker pasted over a legitimate code defeats all of them, which is the
  mechanism behind quishing. A strong project also asks whether a post-quantum signature fits at all, given an
  ML-DSA-44 signature of 2420 bytes against a maximum QR payload well under 3 kB. (Ch. 2, Ch. 4, Ch. 10)
- **Reed-Solomon error correction, and what its slack lets you get away with**: implement encoding and syndrome
  decoding, then Berlekamp-Massey, and read Guruswami and Sudan to see where the classical half-distance bound
  stops being the limit. Then turn to QR codes, where ISO/IEC 18004 defines levels L, M, Q, and H recoverable
  at roughly 7, 15, 25, and 30 percent of codewords. The research angle is the slack itself: published work has
  shown a single symbol can be built to yield two different readable messages, which makes error-correction
  capacity both an attack surface and a covert channel. Measure the hidden capacity each level really affords,
  then attack one of three unanswered questions: there is no published notion of canonical decoding for a QR
  symbol, no detector for whether a symbol admits more than one valid reading, and no measurement of how far
  deployed scanners diverge from the reference decoder in Annex B. (Ch. 2, Ch. 15)

Anchor references for this track, all verified against primary sources: Reed and Solomon, *Journal of the
Society for Industrial and Applied Mathematics* 8(2):300-304, 1960 (doi:10.1137/0108018); Guruswami and Sudan,
*IEEE Transactions on Information Theory* 45(6):1757-1767, 1999 (doi:10.1109/18.782097); Tkachenko and
colleagues, *IEEE Transactions on Information Forensics and Security* 11(3):571-583, 2016
(doi:10.1109/TIFS.2015.2506546); Caldelli, Becarelli, and Amerini, *IEEE Transactions on Information Forensics
and Security* 12(6):1299-1308, 2017 (doi:10.1109/TIFS.2017.2656842); Castiglione, Cattaneo, and De Santis,
INCoS 2011 (doi:10.1109/INCoS.2011.17); James, Welham, and Rose, *Food Control* 162:110462, 2024
(doi:10.1016/j.foodcont.2024.110462); Sharevski and colleagues, USEC 2024 (doi:10.14722/usec.2024.23050);
ISO/IEC 18004:2024; Regulation (EU) No 1169/2011; FALCPA (Public Law 108-282) and the FASTER Act (Public Law
117-11); RFC 8392 and RFC 9052; FIPS 204; and the C2PA Technical Specification.

## H.8 GitHub Submission Standards

A professional repository should contain: a `/src` directory with modular, commented source code and proper
error handling; a `/docs` directory with the report, user manual, and DOI link; a `/tests` directory with unit
and integration tests and sample logs; a `README` with setup instructions, usage examples, and ethical
considerations; a dependencies/`requirements` file; and a `.gitignore` excluding build artifacts and sensitive
data. Use version control with meaningful commits from every team member.

## H.9 Approved Preprint Servers for DOI Generation

To obtain a citable DOI for the preprint deliverable, teams may use, for example: **Zenodo**
(https://zenodo.org), **Preprints.org** (https://www.preprints.org), **ResearchGate**
(https://www.researchgate.net), **arXiv** (https://arxiv.org), and **TechRxiv** (https://www.techrxiv.org).
Always confirm a server's scope and licensing before submitting.

## H.10 Where to Publish Each Type of Research Output (Free Platforms)

When you want to share your research with the world for free, the trick is matching each type of output to
the platform built for it. Posting a dataset to a preprint server, or a manuscript to a code host, only
makes your work harder to find and cite. The map below gives one well-established, free, public platform for
each kind of academic content. It complements the preprint-server list in Section H.8, which focuses
specifically on the manuscript or preprint deliverable. Nearly all of these platforms also mint a Digital
Object Identifier (DOI) so the work stays permanently citable.

{ref}`Figure H.1 <fig-apph-platforms>` pairs each type of output with one free platform in ten numbered steps,
read down the left column and then the right. Step 1 sends preprints to arXiv, step 2 datasets to Zenodo, step 3
author copies of papers to ResearchGate, step 4 open journals to PubPub, and step 5 supplementary media to Figshare.
Step 6 sends research software to GitHub, step 7 study protocols to OSF, step 8 lab methods to Protocols.io, step 9
open courseware to Wikiversity, and step 10 theses and other institutional output to DSpace. The note at the bottom
is the reason the pairing matters: nearly all of these platforms mint a DOI, so the work stays citable.
{ref}`Table H.1 <tbl-apph-platforms>` gives the same pairs with a link to each platform and a one-line description.

```{figure} ../../assets/figures/v2/apph_research_platforms.*
:name: fig-apph-platforms
:alt: Ten numbered rows pairing each type of research output with a free platform. Step 1, preprints to arXiv. Step 2, datasets to Zenodo. Step 3, academic papers to ResearchGate. Step 4, open journals to PubPub. Step 5, supplementary media to Figshare. Step 6, research software to GitHub. Step 7, study protocols to OSF. Step 8, lab methodologies to Protocols.io. Step 9, open courseware to Wikiversity. Step 10, institutional output to DSpace. Nearly all of these platforms mint a DOI.
:width: 95%
:align: center
:class: anim-fig

Figure H.1: Free platforms for public academic content, one for each type of research output
```

```{table} Table H.1: Free platforms by type of research output
:name: tbl-apph-platforms

| Output type | Platform | What it is |
|---|---|---|
| Preprints (un-reviewed manuscripts) | [arXiv](https://arxiv.org) | The standard preprint server for physics, mathematics, computer science, and related fields |
| Datasets (raw research data) | [Zenodo](https://zenodo.org) | A CERN-backed general-purpose repository that mints a DOI for any deposited file |
| Academic papers (author PDFs) | [ResearchGate](https://www.researchgate.net) | A scholarly social network for sharing author copies of published papers |
| Open journals (HTML and rich text) | [PubPub](https://www.pubpub.org) | An open-source platform by Knowledge Futures for community-led open-access journals |
| Supplementary media (figures, charts) | [Figshare](https://figshare.com) | A repository for figures, posters, and other media, each assigned its own DOI |
| Research software (code and scripts) | [GitHub](https://github.com) | The standard host for code; pair a release with Zenodo for citation |
| Study protocols (pre-registrations) | [OSF](https://osf.io) | The Open Science Framework, for pre-registering studies and organizing project materials |
| Lab methodologies (step-by-step) | [Protocols.io](https://www.protocols.io) | A repository for detailed, versioned, citable lab protocols |
| Open courseware (notes, slides) | [Wikiversity](https://www.wikiversity.org) | A Wikimedia project hosting open learning materials |
| Institutional output (theses) | [DSpace](https://dspace.org) | Open-source repository software that powers many university archives |
```

Every platform below is free to use and makes your content publicly accessible:

- **[arXiv](https://arxiv.org), Preprints:** the standard preprint server for physics, mathematics, computer
  science, and related fields, where you post un-reviewed manuscripts before or alongside formal peer review.
- **[Zenodo](https://zenodo.org), Datasets:** a CERN-backed, OpenAIRE-affiliated general-purpose repository
  that issues a DOI for any file you deposit, which makes it ideal for raw research data (it is also where
  this textbook is archived, mirrored from a GitHub release).
- **[ResearchGate](https://www.researchgate.net), Academic papers:** a scholarly social network where you
  can share author copies of your published papers and connect with other researchers; check each
  publisher's self-archiving policy before posting a version.
- **[PubPub](https://www.pubpub.org), Open journals:** an open-source platform from the nonprofit Knowledge
  Futures for running community-led open-access journals, publishing content as living HTML and rich text
  rather than static PDFs, and able to mint CrossRef DOIs; a free tier is always available.
- **[Figshare](https://figshare.com), Supplementary media:** a repository for figures, charts, posters, and
  other supplementary media, each assigned its own DOI.
- **[GitHub](https://github.com), Research software:** the standard host for code and scripts; pairing a
  GitHub release with Zenodo (as this book's repository does) makes your software formally citable.
- **[OSF](https://osf.io), Study protocols:** the Open Science Framework, a free hub for pre-registering
  studies and organizing all of a project's materials in one place.
- **[Protocols.io](https://www.protocols.io), Lab methodologies:** a repository for detailed, versioned,
  step-by-step lab protocols that others can follow and cite.
- **[Wikiversity](https://www.wikiversity.org), Open courseware:** a Wikimedia project for hosting open
  learning materials, lecture notes, and slides.
- **[DSpace](https://dspace.org), Institutional output:** the open-source repository software, originally
  built by MIT and HP Labs in 2002 and now maintained under Lyrasis, that powers many university libraries'
  archives of theses and dissertations.

The takeaway is to pick the home that fits the content. Manuscripts go to preprint servers and journals,
data and media to repositories that mint DOIs, code to GitHub (mirrored to Zenodo for citation), and
institutional work to your university's DSpace archive. Putting each piece where readers expect it maximizes
both discoverability and proper credit. This guide is adapted from the companion tutorial at
https://com.puter.tips/2026/06/where-to-publish-your-research-for-free.html.

## H.11 Example Completed Student Projects (Spring 2026)

The following capstone projects were completed by students and published with DOIs, and they show the level and
form of a finished deliverable. Each maps to one of the tracks above.

- Lewis, J., Johnson, R., and Trivedi, D. (2026). *Modern Phishing Simulation and Human Risk Analysis: A
  Behavioral Cybersecurity Framework.* https://doi.org/10.5281/zenodo.20189747 (Track 2; Chapters 4 and 7)
- Hayes, N., Komi, J., and Trivedi, D. (2026). *Agentic Artificial Intelligence for Offensive
  Capture-the-Flag Challenges: Design, Ethical Boundaries, and Security Evaluation.*
  https://doi.org/10.5281/zenodo.20195275 (Tracks 1 and 2; Chapters 6, 16, and 17)
- Miller, C., Price, A., and Trivedi, D. (2026). *Network Traffic Analyzer.*
  https://doi.org/10.13140/RG.2.2.12538.86724 (Track 3; Chapters 3 and 8)
- Adebayo, D., Jackson, Jr., A., and Trivedi, D. (2026). *Network Protocol Analyzer and Packet Sniffer.*
  https://doi.org/10.13140/RG.2.2.23981.45284 (Track 3; Chapters 3 and 8)
- Montgomery, T., Teru, B., Lomax, Jr., D., and Trivedi, D. (2026). *Modern Phishing Simulation and Human
  Risk Analysis Through Document-Based Tracking.* https://doi.org/10.13140/RG.2.2.36144.93448 (Track 2;
  Chapter 4)
- Despeignes, S., Lomax, D., Theodore, J., and Trivedi, D. (2026). *Design and Implementation of a
  Python-Based Network Protocol Analyzer and Packet Sniffer in a Controlled Kali Linux Environment.*
  https://doi.org/10.13140/RG.2.2.30574.37449 (Track 3; Chapters 3 and 8)
