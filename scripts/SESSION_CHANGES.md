# What changed in this pass, and what is left for you to judge

Five commits: `15caa79` (sidebar), `fa546d9` (two new sections), `51d3dbd` (expansion,
acronyms, facts and links), `398789e` (this file) and `cbe53c8` (the overview, five factual
corrections and the Ch11 figures). The first four are pushed and live. `cbe53c8` is committed
and waiting on you, since this sandbox holds no GitHub credentials.

## The sidebar toggle was two bugs, not one

`sphinx-book-theme.js` binds its handler with `document.querySelector(".primary-toggle")`,
which takes the first match. This build renders two elements with that class: the pydata
navbar icon, hidden above 992px, and the button a desktop reader actually sees. The handler
landed on the invisible one.

Even with the handler attached, the theme's own hide rule never applied: the element matches
`.bd-sidebar-primary.pst-sidebar-hidden`, its media query matches, and computed visibility
stays `visible`.

`_static/sidebar-toggle-fix.js` and `.css` bind to every toggle and hide with their own class.
The hide uses `display: none`, not `width: 0`, because the sidebar's parent is a flex
container and the sidebar sizes from `flex-basis: 20%`. Verified on the deployed site: the
article's left edge moves from 822px to 540px and back.

Both files are safe to leave if the upstream bug is fixed. The theme registers its
capture-phase listener first and calls `stopImmediatePropagation`, so on any element it has
already claimed, its handler runs and ours never fires.

## Four factual corrections

Each was found by checking a claim, not by reading the prose.

| Where | Was | Is |
|---|---|---|
| Ch18 | the Supreme Court "has not yet issued a decision" in Chatrie | decided 29 June 2026; a geofence warrant for Location History is a Fourth Amendment search |
| Ch20 | 230,000 customers attributed to Industroyer, 2016 | that is the December 2015 attack, carried out by operators at a keyboard |
| Ch20 | the Oldsmar intrusion stated as fact | the FBI later said it could not confirm it; now the chapter's attribution lesson |
| Ch19 | SEC enforcement "established" duties for CISOs and boards | SolarWinds was dismissed with prejudice at the SEC's own request, 20 Nov 2025 |

Smaller ones: Log4Shell's affected range ended at 2.14.1 and 2.15.0 is the fix; TLS 1.3 is
now RFC 9846; SP 800-88 is at Revision 2; Cutter is built on Rizin, not radare2; and
`IAST (Interactive AST)` in Ch10 was residue from an earlier mechanical pass.

## Two rendering bugs on the published site

Ch11 had two MyST `{admonition}` fences that opened and never closed. An unclosed fence
swallows the content after it, so material was silently missing from the live page.

## A bug in the deck scanner, found by applying it to the book

The acronym matcher let an acronym match **itself**. `loose_match` anchors the last letter
inside the run's last word, so a run that merely contains the acronym satisfied it. On the
block cipher modes line `ECB CBC CFB OFB CTR GCM CCM`, CCM was reported as expanded by the
run `CBC CFB OFB CTR GCM`. CCM on that slide is the exact term the original complaint named,
and it was passing silently.

The guard is ported back to `LAGCC/_audit/depth/check_acronyms.py`. Re-running the corrected
matcher over the 82 decks surfaced 50 more silent passes, now cleared. **The 871 figure
reported earlier was an undercount.**

## The eleven open items, resolved

Everything in the previous version of this section is now closed. What the checking found:

- **GREM.** Correct as written. giac.org lists exactly 15 objectives, and 36 CPEs over four
  years. No edit.
- **Ch2 Turing Award.** ACM's own press release makes no first claim, so the superlative is
  out and the citation now follows ACM's wording.
- **Binary Ninja Free.** Was stale. The comparison table gives five decompilation
  architectures: x86, x86-64, ARMv7, Thumb2 and ARMv8.
- **Neiman Marcus.** 350,000 cards, not 370,000, per the Seventh Circuit opinion in *Remijas*.
  The settlement was up to 1.6 million dollars, not a payment of it. The 4.6 million customer
  count and the Mandiant attribution are **removed**: no primary source carries either.
- **ISO 31000.** 2018 is current, confirmed from the ANSI catalog record. Ch5 now dates it.
- **OWASP LLM Top 10.** The 2026 PDF was obtained. Ch17 carries the 2026 list, including
  LLM08 Hidden Context Exposure, which replaces 2025's System Prompt Leakage.
- **exploit-db.com.** Still 502 site-wide. The link stays, with a pointer to the GitLab
  repository that does resolve and carries the same `ghdb.xml`.
- **Ch20 redundant blocks.** Removed, 525 words net, after moving the unique material into
  the numbered sections: the Chapter 12 cross-reference, the Knowledge Check, Stuxnet's
  zero-days and the Colonial Pipeline cross-reference.
- **Ch19 19.2.** Softened. It now presents the recommendation as resting on the
  conflict-of-interest argument rather than on outcome evidence, and points to 19.20.
- **Ch11 figures.** Two added, generated by committed scripts: an 802.1Q tag layout and a
  zone diagram for 11.23, both at 200 dpi.
- **FIPS 206.** Checked, not stale. No FIPS 206 entry exists on csrc.nist.gov, so Ch17's
  statement that FN-DSA is still under development is accurate.

## What the checking turned up that nobody had flagged

**Burp Suite was taught as an open-source tool.** It is proprietary: Professional lists at
499 US dollars, and the Community edition is free of charge but not open source. Ch10 section
10.9 now draws the distinction and names ZAP as the one the labs use.

**ZAP has not been an OWASP project since August 2023.** It moved to the Software Security
Project and is maintained today as ZAP by Checkmarx, still open source under Apache 2.0. The
book called it OWASP ZAP in eight places. zaproxy.org runs a page specifically telling people
to stop.

**ISO 27001 appeared bare in ten places**, with no edition and in several cases no ISO/IEC
prefix. Now ISO/IEC 27001, with 2022 given at first use in each chapter.

**A third bug in the acronym checker.** An acronym could match a fragment of a hyphenated
proper name, so FN in the NIST standard FN-DSA was asked to expand as false negative. The
guard is hyphens only: a slash pairs two terms that each stand alone, and suppressing IDS
inside IDS/IPS dropped it from the glossary's defined set and broke two appendices.

**Appendix G is generated.** `scripts/gen_wordcounts.py` rebuilds it from the other chapters'
headings and re-stamps the date in `intro.md`. Anyone who edits a heading must re-run it.

## Still left for you

**Ch20 cell 10** ends with an unnumbered five-bullet term recap after a horizontal rule, which
duplicates the Key Terms cell and looks like the same merge residue as the three blocks that
were removed. It was outside the named scope, so it stays until you say otherwise.

**Ch20's Purdue levels.** One removed block referred in passing to Levels 4-5, the chapter's
only mention of a Level 5, and it conflicts with the chapter's own table, which defines
Levels 0 to 4 plus 3.5. Adding a table row would have meant inventing model content.

**Three tool licenses are stated only as open source**, not by name: Metasploit Framework,
WebGoat and ZAP. GitHub's license detector reports NOASSERTION for the first two.

## Scripts added

- `scripts/check_acronyms.py` plus `scripts/acronyms.json`, so the book checks standalone
- `scripts/check_links.py`, which distinguishes dead links from anti-bot 403s
- `scripts/add_session_sections.py`, which computes and asserts every number in 15.43 and 9.38
- `scripts/_edit_helper.py`, the notebook-safe substitution helper. Delete if unwanted.
- `scripts/figures/ch11_8021q_tag.py` and `ch11_segmentation_zones.py`, the two Ch11 figures

## 2026-09-27: reading-load figures in the Introduction follow Appendix G

The Introduction said Chapter 2 ran about 68 pages and was nearly twice the length of the next-longest
chapters, while Appendix G reported 74.1 pages for it and 73.3 for Chapter 15. The Introduction's page
figures were typed by hand against an older edition and had drifted; the course table understated
every course by 10 to 70 pages, and the stated book length was about 570 pages against 628.

- `scripts/gen_wordcounts.py` now also writes the Introduction's Approx. Pages column, the page-basis
  paragraph and the outliers paragraph, between `generated:` markers, from the same word counts and
  the same 500 words per page as Appendix G. It settles the Introduction before writing Appendix G,
  because the Introduction is itself counted. Course names and chapter lists stay editable in the
  Introduction; chapters in parentheses are optional and not counted.
- The outliers paragraph now names Chapters 2 and 15 and gives trimming guidance for both. The
  script warns if the two longest chapters ever stop being 2 and 15.
- The Appendix C sentence listed CGRC twice and omitted SSCP, CC and GREM; it now lists the eight
  certifications Appendix C maps.

## 2026-09-30: new Section 15.44, Launching versus Attaching

Chapter 15 gains Section 15.44, "Launching Versus Attaching: How a Debugger Takes Control," inserted
after 15.43 and before the Chapter Summary. It started from a reader's uploaded note that compared
launching a debugger with attaching to a process; the note was expanded into a full section and every
claim in it was checked against primary sources before anything was written.

Two claims in the source note were wrong or too loose and are corrected in the section:

- The note implied Ctrl+Alt+P is the Attach-to-Process shortcut in both Visual Studio and the
  JetBrains IDEs. It is Visual Studio only. IntelliJ IDEA uses Ctrl+Alt+F5 in its default Windows
  keymap, Ctrl+Alt+5 in its Linux keymaps and Option+Shift+F5 on macOS (read from the keymap files
  in the intellij-community repository); Rider adds Ctrl+Alt+Shift+F5 to reattach. The section
  states this and Exercise 7 makes students correct it.
- The note said disconnecting the debugger leaves the app running safely, stated unconditionally. On
  Windows the default is the opposite: DebugSetProcessKillOnExit's KillOnExit parameter defaults to
  TRUE, and DebugActiveProcess's own documentation says exiting the debugger also exits the target
  unless that default is cleared. The section explains that IDEs and WinDbg (qd, .detach) opt out of
  the kill-on-exit default, and that q closes the target.

What the section adds beyond the note: the operating-system mechanism and permission check behind each
path. Linux ptrace (PTRACE_TRACEME for launch, PTRACE_ATTACH/PTRACE_SEIZE for attach), the
one-tracer-per-thread rule, GDB's attach-stops / detach-continues / exit-detaches / run-kills behavior,
Yama ptrace_scope 0 to 3 and CAP_SYS_PTRACE; Windows DebugActiveProcess, SeDebugPrivilege, Session 0
and w3wp.exe, and the WinDbg -p/-pn/-pv/-o options; macOS task ports, the com.apple.security.cs.debugger
entitlement, get-task-allow and SIP; the cooperative attach of language runtimes (JDWP suspend and
binding, the Node.js inspector, Python debugpy); and a security section covering the startup gap for
packed samples, detach safety for live analysis, anti-debugging (MITRE ATT&CK T1622), and the debugger
interface itself as an attack surface (unauthenticated JDWP and exposed Node inspectors as
remote-code-execution exposures).

Every command transcript in the section (launch, attach, detach, quit-while-attached, the self-trace
anti-debugging check, cross-user attach, lldb wait-for-launch, JDWP suspend and interface binding, the
Node inspector) was reproduced in a Linux lab (GDB 15.1, LLDB 18.1.3, OpenJDK 21, Node 22) rather than
recalled. YouTube links from the source note were not reachable to verify and are not used; the section
cites primary documentation instead (GDB manual, ptrace(2), Yama, Microsoft Learn, JetBrains, Node.js,
Oracle JPDA, Apple, MITRE, Wiz).

Other files touched, all mechanical:

- references.bib is not used by Chapter 15; the chapter keeps its own numbered list, which gains
  entries 44 to 69 for the primary sources above.
- Appendix B gains a JDWP glossary entry.
- Chapter 9 (Section 9.28) and Section 15.35 gain one-sentence cross-references to 15.44.
- gen_wordcounts.py was re-run, so the Introduction and Appendix G now read Chapter 15 at about 83
  pages and the book at about 637, and the Introduction's deep-material range reads 15.22 through 15.44
  (about 58 pages).

Checks: check_acronyms.py passes with 0 failures; check_links.py finds no dead links among the new
references (GitHub and a few others return anti-bot 403s, as before); jupyter-book build succeeds with
only the two pre-existing asm-lexer warnings in older Chapter 15 cells, none from the new section.

An independent agent that had not seen the drafting re-verified every claim against primary sources and
found no factual errors; its two minor precision notes (the per-thread nature of the tracer limit, and
the JDWP example binding) were folded in.

### Second pass, same day

The note was sent again, and the section was re-reviewed and extended where the first pass was thin.
Every new claim was checked against primary documentation and, where possible, in the lab:

- 15.44.1 now says that both modes give the same core tools once connected; that a launched program
  inherits the debugger's permissions (a sample detonated from an elevated debugger runs elevated);
  that code optimized before an attach can hide local variables; that building is a separate step
  (the VS Code preLaunchTask) except where the debugger builds the program itself (Go's Delve); the
  Start Debugging keys (F5 in Visual Studio and VS Code, Shift+F9 for Debug in IntelliJ IDEA); and that
  PIDs are reused (pid_max). The table gains a While connected row, a corrected Gate on use row
  (Yama 2 and 3 can refuse even launch-mode tracing) and a clearer On disconnect row, and a new
  paragraph covers GDB's all-stop mode and the cost of pausing a live service.
- New 15.44.6, Remote hosts and containers: gdbserver launch and attach, Visual Studio's msvsmon.exe,
  and the gdbserver no-security warning. A lab run found that `gdbserver 127.0.0.1:2345` still listens
  on every interface (the manual says the host part is ignored), so the section recommends a firewall
  or the manual's stdio-over-ssh route, which opens no port. For containers: Docker's default seccomp
  profile and CAP_SYS_PTRACE, the VS Code dev container guidance, and `kubectl debug --target`, with
  the general profile's SYS_PTRACE grant to the ephemeral container and the baseline Pod Security
  Standard that forbids it. The former 15.44.6 is now 15.44.7.
- Exercise 9 and its answer, and references 57 to 69.
- References 45 and 62 now credit the Linux man-pages project, maintained by Alejandro Colomar since
  2020 (release 5.09 onward), with the man7.org HTML rendering by Michael Kerrisk. Reference 37,
  which predates this work, still names Kerrisk as editor without a version. That is accurate for
  pages up to 5.13, so it is left for you to decide.
- A second independent review of the changed passages found no errors in the core claims. Its
  precision corrections were each verified before being applied.

### Still left for you

- Done: after the Claude GitHub App was installed, the change was pushed to main as 74de5b0 on
  2026-09-30, the Build and Deploy Jupyter Book run succeeded, and 15.44 is live. The patch files
  delivered to Downloads earlier (v1 and v2) are now redundant; do not apply them.
- The build here ran in a fresh cloud venv. The venv path recorded from earlier work,
  /Users/devharsh/Downloads/venv311/bin, no longer exists (Downloads is empty), so rebuild with your
  current local environment.

## 2026-10-05: new Section 11.26, SMB file sharing on Windows and macOS

Chapter 11 gains Section 11.26, "SMB File Sharing on Windows and macOS, and How to Secure It", after 11.25
and before the Chapter Summary. It began from a reader's note on what SMB is, how to share a folder in Windows,
and how to turn on SMB sharing in macOS. Every claim in the note was checked before anything was written, and
the section adds what the note lacked: the security settings that decide whether a share is safe.

Corrections to the source note, each now stated correctly in the section:

- SMB is not a LAN protocol. It runs over any IP network, Microsoft describes SMB 3 improvements for branch
  offices on WAN links, and SMB over QUIC carries it across the internet on UDP 443.
- TCP 445 is right for direct-hosted SMB, but the legacy NetBIOS ports (UDP 137 and 138, TCP 139) are only
  needed by SMB 1, and the note did not mention QUIC.
- The Windows steps omitted the conditions that make sharing safe: enable discovery only on the Private
  profile, keep password-protected sharing on (Microsoft's own troubleshooting page says to turn it off, with no
  warning), and remember that share and NTFS permissions both apply.
- The macOS steps were right, but left out Apple's own warning that passwords for Windows File Sharing accounts
  may be stored less securely, and that those accounts should be deselected before turning file sharing off.
- The note's numbered sources were bare domains, not pages, and could not be verified. The section cites
  primary pages instead.

What the section adds: how SMB works (ports, dialects from MS-SMB2 Appendix A, SMB 2.0.2 shipping with Windows
Vista SP1), Windows and macOS sharing steps for Windows 11 and macOS 27 Golden Gate, a measured lab table, the
attack techniques (MS17-010, CVE-2020-0796, CVE-2021-34527, ATT&CK T1135, T1021.002, T1187 with its WebDAV
fallback, T1557.001), and hardening lists for both platforms built from Microsoft's current defaults (signing,
encryption, guest logons, SMB 1, dialect floor, NTLM deprecation and the September 2026 retirement FAQ, firewall,
SMB over QUIC) and Apple's documented client and server settings (nsmb.conf protocol_vers_map, port445,
signing_required; ProtocolVersionMap on the server).

The lab table comes from a real run: Samba 4.19.5 on loopback, observed with smbstatus. At defaults an SMB 3.1.1
session was neither encrypted nor fully signed, anonymous share listing succeeded, and SMB 1 was refused;
restrict anonymous = 2, server signing = mandatory and server smb encrypt = required fixed all three, imposed
protection even on a client run with --client-protection=off, and refused an SMB 2.1 client.

Also changed: Chapter 11 learning objective 14 and key terms SMB signing and SMB over QUIC; references 27 to 52;
one-sentence cross-references in Sections 3.5 and 8.10 and in Appendix I's SMB row; regenerated word counts
(Chapter 11 about 45 pages, just under Chapter 9, and the book about 646).

Checks: check_acronyms.py 0 failures; no dead links (samba.org returns an anti-bot 403 to the checker but was read
directly); jupyter-book build succeeds with only the two older asm-lexer warnings; no em dashes, curly quotes,
prose quotation marks or non-ASCII characters in the new text.

An independent agent re-verified every claim and found eleven precision problems, all checked and fixed before
publishing: guest-logon defaults by edition, the WebDAV fallback when outbound SMB is blocked, Microsoft's
Guest or Everyone wording as an instruction, SMB 1 on Windows 10, Vista SP1, the NTLM wording, Apple's warning
placement and the Firewall Options path, lab wording, Linux's kernel SMB client and ksmbd, and reference dates
and URLs.

### Still left for you

- No Microsoft page states the Windows 11 Home guest-logon default for version 24H2 and later, so the section
  names only the editions Microsoft documents.
- Microsoft's PrintNightmare workaround page is JavaScript-only, so the section's advice stays general (share
  printers only where needed, patch).
- The macOS nsmb.conf keys come from Apple support articles and the macOS 15.2 manual page; Apple's open-source
  SMB repository is from the 2013 era and was not relied on.

## 2026-10-08: workshop coverage in Chapters 2, 3 and 16

The two-part CyberChef workshop for the CyberNinjas club (Encode, Encrypt, or Hash? and Crack the Case) now
cites the book section by section, so every concept the workshop teaches had to be in the book first. Most
already were: Sections 2.1 to 2.9, 2.13, 2.15a, 2.16, 2.17, 13.2, 13.14, 13.22, 14.2, 14.10, 14.22, 14.27,
15.24, 15.42, 16.1, 16.2, 16.10, 17.2, 17.4 and 17.12. The gaps were filled as follows.

- Section 2.1: the kitchen picture gains its third limit. Water keeps its amount, while Base64 output runs about
  a third longer than its input.
- Section 2.2: ROT13, the Caesar cipher with its shift fixed at 13, has no key, so by the two questions of
  Section 2.1 it sits with the encodings even though it is usually listed among the classical ciphers.
- Section 2.3: single-byte XOR has only 256 keys and the work is recognizing the right one; cribs, the
  known-plaintext attack, and why a crib reveals nothing beyond itself under a one-time pad.
- Section 2.5: the 2 to the 128th arithmetic (about 3.4 times 10 to the 38th keys, on the order of 10 to the
  19th years at a trillion guesses a second), why practical attacks go after the key, the implementation and the
  mode instead, and the Grover caveat that points to Section 2.15.
- Section 2.16: deleting a leaked key does not un-leak it; GitHub's revoke-or-rotate guidance, push protection
  and its limits (off by default for repositories, bypassable), and CWE-798.
- Section 3.7: reserved names from RFC 2606 and RFC 6761, why names under .invalid never resolve, and why
  .localhost and the example domains still do.
- Section 16.9: new subsection, Case Study Competitions: When the Deliverable Is a Recommendation, with the
  Cybersecurity Case Competition of ISACA's New York Metropolitan Chapter as the example.
- Section 16.10: CyberChef 11.5.0 (September 18, 2026) ships 505 operations; the project's statement that no
  recipe or input reaches its web server, and the two operations that contact outside servers by design.

Also changed: key terms ROT13, Crib, Reserved domain names and Case study competition, also added to each
chapter's static index cell; Chapter 2 references 62 to 64 (and the blank line that loosened the list removed);
Chapter 3 references 14 and 15; a new Chapter 16 reference group for Sections 16.9 and 16.10 with five entries;
regenerated word counts (Chapter 2 about 76 pages, the book about 649).

Sources were read directly: the ISACA chapter's competition overview and Past Winners pages, the Stevens
(May 31, 2023) and Baruch Zicklin (June 26, 2024) articles, GitHub Docs on removing sensitive data and on push
protection, MITRE CWE-798, RFC 2606 and RFC 6761, and CyberChef's README, CHANGELOG and Categories.json at tags
v11.3.0, v11.4.0 and v11.5.0 (501, 504 and 505 distinct operations; gchq.github.io/CyberChef serves 11.5.0).

Checks: check_acronyms.py 0 failures for Chapters 2, 3 and 16; new links return 200 except two the container
cannot test (the Baruch host fails TLS verification from the shell and was read through a fetcher, and
github.com/gchq/CyberChef is the canonical repository); jupyter-book build in a CI-mirror copy succeeds with only
the two older asm-lexer warnings; no em dashes, curly quotes, prose quotation marks or non-ASCII characters in
the new text.

An independent agent re-verified every claim and found precision problems, all checked and fixed before
publishing: the ROT13 classification wording, the Section 16.2 and 15.24 cross-references, an AES sentence that
contradicted Section 2.17, GitHub's stated reason for rotating and the limits of push protection, a claim that
reserved names can never exist, CyberChef's client-side wording, the competition's official name, an unsupported
time span, a phrase copied from the ISACA page, and the grouping of the new Chapter 16 references.

### Still left for you

- The lecture decks' bottle picture does not yet carry the third limit now stated in Section 2.1.
- CyberChef releases often; the version and operation count in Section 16.10 will need a refresh.
- The ISACA chapter's overview says Over six years (2020 to 2025 on its Past Winners page); when it updates the
  totals, Section 16.9 should follow.

## 2026-10-08: skateboard risk analogy (Section 5.7) and everyday distributions (Section 17.7)

Two additions requested in one note: a skateboard analogy for the risk treatments, and everyday examples for
the probability distributions (a fair die for uniform, student grades for normal, wealth for Poisson).

Correction to the request, made before writing: wealth across a population is not Poisson distributed. A
Poisson quantity has variance equal to its mean, so wealth with a mean of 100,000 dollars would have a standard
deviation of about 316 dollars. Wealth is heavy tailed, and its upper tail is commonly modeled with a Pareto
distribution. The section therefore uses wealth as the Pareto example and gives Poisson its own correct
examples (horse-kick deaths, failed logins per hour, phishing clicks per day, annualized rates of occurrence),
with a short paragraph explaining why wealth fails the Poisson test. Standard normal is explained as the one
bell curve with mean 0 and standard deviation 1, not a synonym for normal.

Chapter 5, Section 5.7: new subsection A Worked Analogy: The Skateboard and the Scraped Knee, after the
existing bicycle paragraph and encryption example. It states the risk in Section 5.2 terms, maps each element
to an organizational counterpart, and walks through avoidance (whole and partial; AAP advice that children
under 5 not ride), mitigation split into likelihood and impact controls (AAOS gear functions: knee and elbow
pads against scrapes, wrist guards against fractures, helmet), transfer (deductible, coinsurance, out-of-pocket
maximum, and the cyber equivalents: retention, sublimits, conditions, policy limits), acceptance (decision by
the risk owner, appetite by severity, revisit when conditions change), a combined plan table, residual risk,
and secondary risk (risk compensation, Morrongiello et al. 2007). A worked-numbers subsection with a code cell
computes the Poisson chance of at least one clinic visit, the ALE and ROSI of the gear, and the insurance split,
and notes that likelihood versus impact depends on how the loss event is defined. Six exercises with an answer
key, learning objective 9, two key terms, review questions 16 and 17, references 10 to 13, index terms, and a
pointer to Section 17.7 in the Section 5.6 admonition.

Chapter 17, Section 17.7: new subsection Four Distributions from Everyday Life (fair die and uniform, with
the chi-square fairness test, Diceware and modulo bias; student grades and the normal curve, with z-scores, the
68-95-99.7 rule, the central limit theorem and its finite-variance condition, and base-rate false alarms; Poisson
counts with the Bortkiewicz data, the law of rare events and negative binomial burstiness; wealth and the
Pareto distribution with Fed DFA 2026 Q2 shares, SCF 2022 mean and median, the 80/20 tail index, the Clauset et
al. tests, and heavy-tailed breach losses), a comparison table, a code cell, and a new four-panel figure
(assets/figures/ch17_everyday_distributions.png). The existing soliton paragraph is unchanged under a new
heading. Eight exercises with an answer key, learning objective 9, six key terms, review questions 11 and 12,
references 14 to 27, and index terms.

Also changed: one-sentence cross-references in Section 2.4 (randomness) and Section 12.2 (anomaly thresholds);
eight glossary entries in Appendix B (heavy tail, modulo bias, normal distribution, Pareto distribution, Poisson
distribution, risk compensation, uniform distribution, z-score); regenerated word counts (book about 665 pages).

Sources were read directly: AAOS OrthoInfo Skateboarding Safety; HealthCare.gov glossary (deductible,
out-of-pocket maximum, 2026 limits); NIST CSRC glossary (risk response) and NISTIR 8286 wording; ISO 31000:2018
treatment options (secondary sources, the standard is paywalled); Morrongiello et al. via PubMed and Crossref;
NIST/SEMATECH e-Handbook; EFF Diceware post and dice page; NIST SP 800-22 Rev. 1a; Python secrets docs and the
CPython randbelow source; FRED series WFRBST01134, WFRBSN09161, WFRBSN40188 and WFRBSB50215 (updated September
18, 2026); the October 2023 SCF bulletin; Pareto, Poisson and Bortkiewicz bibliographic records; Newman 2005;
Clauset et al. 2009 (arXiv full text); Edwards et al. 2016 (OUP); Maillart and Sornette 2010 (arXiv, Crossref).
The PubMed search page for a 1996 in-line skating gear study returned HTTP 429 and was not used.

Checks: every number recomputed in code; check_acronyms.py 0 failures book-wide (FRED expanded); the 18 new
links return OK or a redirect, except three publisher DOIs that refuse scripts (verified through Crossref and
publisher pages) and FRED, which timed out from the shell but was read through a fetcher; clean jupyter-book
build with only the two older asm-lexer warnings; rendered pages screenshotted; no em dashes, curly quotes,
prose quotation marks or emojis in the new text.

An independent agent reviewed all new text and found 2 errors and 17 precision problems, all verified and
fixed before publishing, including: a sample sequence that was not actually uniform; the helmet wrongly called
the only gear AAOS says to wear every time; the Clauset et al. result misstated (it rejected a power law for
its wealth data); sample means said never to settle for any tail index of 2 or less; the central limit
theorem stated without its finite-variance condition; steep hills attributed to AAOS; nonces said to require
uniformity; EFF's short lists overlooked; the Pareto share formula given without its alpha greater than 1
condition; and answer letters rotated so the new questions are not all B.

### Still left for you

- The Chapter 5 answer key leans toward B for the original questions (10 of 15).
- The DFA shares change every quarter; refresh the 2026 Q2 figures in Section 17.7 when you next revise.

Follow-up the same day: two older passages had the same overstatements the review caught in the new text, and
were fixed. Section 5.7 twice said insurance never transfers reputational harm; it now says some policies pay
costs that follow reputational damage (crisis communications, lost profits), but the loss of trust itself and,
usually, legal accountability stay with the organization. The opening of Section 17.7 and the Section 17.6
figure called the uniform distribution the ideal for nonces; they now say keys, tokens and randomly generated
nonces, and assets/figures/ch17_distributions.png was regenerated from its own code cell with the new title.

## 2026-10-09: answer keys, reference numbering, privilege rings, and the times sign

Four problems reported by the reader, each fixed wherever it occurs in the book after a full audit.

MCQs inside answer keys: only Chapter 2 had this. Questions 17 and 18 (ElGamal) sat below the Answer Key
heading with their own key line; they now sit with the other questions and the key reads 1 to 18.

Reference numbering: Chapters 2 and 17 placed the related-work-by-the-author block in the middle of the
numbered list, so the list stopped and resumed (61 to 64 in Chapter 2, 13 to 27 in Chapter 17). The block now
follows the whole list in both. Chapter 16 had one numbered item followed by three unnumbered groups; it is now
one list numbered 1 to 19 with a sentence saying which items belong to which section. Chapter 8's item 14 was a
see-also note, not a reference, and is now a note after the list. Every chapter's references now run 1 to N.

Privilege rings: Section 1.6 drew the x86 rings as four rectangles in a mermaid graph, while its own text said
concentric circles. Two new figures replace it (scripts/figures/ch01_privilege_rings.py): the x86 rings as
concentric disks with the negative rings below ring 0 (ring -1 hypervisor, ring -2 System Management Mode,
ring -3 security processor), an SGX enclave and a TDX confidential VM marked as isolation rather than rank, a
firmware TPM in the security processor and a discrete TPM as a separate chip; and the Arm exception levels as
concentric disks split into the TrustZone normal and secure worlds with EL3 at the center. The text was
rewritten to match, quotation marks around the ring names removed, two new paragraphs explain where TPMs and
TEEs fit, and references 9 to 18, three key terms, index terms and learning objective 9 were added.

Times sign: x used for multiplication now uses the multiplication sign in Chapters 1, 5, 12, 17 and 19 and in
Appendix B, in two Chapter 5 code cells (outputs rerun), and in the text drawn inside the Chapter 11
segmentation figure (regenerated). Hex values such as 0x80, the ElGamal secret key x and a shell loop
variable were left alone.

Sources read directly: Tereshkin and Wojtczuk, Black Hat USA 2009; Domas, Black Hat USA 2015; Buhren and
Eichner, Black Hat USA 2020; Intel Community, Choose the Right TPM Type (2022); Trusted Computing Group TPM
summary; Costan and Devadas, Intel SGX Explained (ePrint 2016/086); Cheng et al., Intel TDX Demystified
(arXiv 2303.15540); Arm, Learn the architecture: AArch64 Exception Model (102412, version 1.3); Arm, SMC
Calling Convention (2013); Mann, Arm Community blog (2018). Intel's own SGX and TDX pages and the Linux kernel
SGX page could not be fetched from this session and were not used.

Checks: check_acronyms.py 0 failures book-wide; new links OK or redirect except the TCG page and the Arm blog,
which refuse scripts and were read through a fetcher; clean jupyter-book build; rendered pages screenshotted;
figure colors pass the dataviz ordinal ramp checks; word counts regenerated (book about 667 pages).

### Still left for you

- Nothing from this list: the plain-text formulas it named were typeset in the next entry.

## 2026-10-09: formulas typeset as math, and money no longer read as math

The reader asked for the plain-text formulas to be typeset. A book-wide audit (powers written with a caret,
products with an asterisk, subscripts with an underscore, spelled-out Greek letters, digit-suffixed variables
such as m0, and the same inside admonitions, which earlier audits had skipped) found them in Chapters 2, 3, 15,
17 and 19 and Appendices B, F and J. All are now MyST math: the one-time pad, the two-time pad (now a display
equation), the IND-CPA game, hash properties and length extension, the Feistel round, RSA, Diffie-Hellman and
the man in the middle, ElGamal and its C++ recap, elliptic-curve point arithmetic and the ECDLP, CDH and DDH,
GF(2^8) and the abelian-group identity, the lattice and Ring-LWE notation, the noise-flooding formula and its
parameters, the Fairis weights and bound, (epsilon, delta) for differential privacy, the deterrence factor, the
corruption thresholds, and every worked example and answer in Appendix J. Chapter 15's answer key now writes the
C conditions as code, as its body text does. Diagram labels use real subscripts and superscripts (Feistel,
IND-CPA game, Chapter 17 research map, Appendix J layers), and the Chapter 17 distributions figure reads
lambda = 4 in math type (assets/figures/ch17_distributions.png regenerated from the notebook code).

Notation: the decryption-oracle notion is written IND-CPA with a superscript D, as Li and Micciancio named it,
in every chapter and appendix; the glossary adds that it is also written IND-CPA-D, which the index entries
use, and the key-recovery notion is written KR with a superscript D. Reference titles keep their published
spelling.

Money read as math: with dollar math on, two dollar signs in one paragraph became a math span, so text such as
Q9 in Chapter 1 rendered as run-together italics on the live site. Every currency amount is now escaped (Chapters
1, 5, 16 and 19, including a Chapter 5 knowledge check and the Chapter 19 budget table), the MongoDB operators in
Chapter 10 and the NTFS journal names in Chapter 13 are code, and a parse of every cell with the book's own
MyST settings, admonition bodies included, finds no accidental math left. Three times signs hidden inside those
spans or diagrams were also fixed (Chapter 1 Q9 worked, Chapter 19 answer 2, the Chapter 5 and Appendix J
diagrams).

Corrections found while checking the typeset passages against the sources: the KR-D notion is defined by Li,
Micciancio, Schultz and Sorrell (CRYPTO 2022, Appendix A), not by Li and Micciancio (2021), and the proof that
Gaussian noise flooding achieves IND-CPA-D with nearly matching bounds is also from the 2022 paper; Chapter 2
and its reference notes now say so. Reference 30 of Chapter 2 adds its venue (ACM CCS 2024), reference 31 uses
the published title (IND-CPA-D and KR-D Security With Reduced Noise from the HintLWE Problem), and reference
33 now gives the repository's own description. Appendix J Example J.3 claimed that 2 active plus 2 passive
corruptions of 10 parties is feasible, but Fitzi, Hirt and Maurer (CRYPTO 1998) give perfect security if and
only if 3 t_a + 2 t_p + t_f < n, and 6 + 4 = 10 is not below 10; the example now uses 1 active plus 3 passive
(9 < 10) against 4 active (12 > 10), and the Mixed Adversaries paragraph states the condition. Three
cross-references sent readers to Section 2.8 for the IND-CPA-D material, which lives in Section 2.3 (the
Chapter 2 notions table and two places in Chapter 17); they now point to Section 2.3.

Sources read directly: ePrint 2020/1533 (Li and Micciancio, page and paper), 2022/816 (Li, Micciancio, Schultz
and Sorrell, page and paper), 2024/127 (Cheon et al., page and paper), 2025/1618 (Ogilvie); the
ucsd-crypto/DynamicEstimationAttack repository page; Fitzi, Hirt and Maurer (1998) from the ETH Zurich
publications server.

Checks: check_acronyms.py 0 failures; all notebooks validate; MyST token scan finds no accidental math;
jupyter-book build clean apart from the two existing asm lexer notices in Chapter 15; rendered pages
screenshotted (Chapters 1, 2, 3, 5, 13, 17, 19, Appendices B and J, all changed diagrams); word counts
regenerated.

## 2026-10-09: the policy hierarchy told through Claude's abuse rule (Section 19.3)

The reader asked for policy, process and procedure to be explained with the news that Anthropic's 2026 Usage
Policy update bans sustained abuse of its models and that Claude can end abusive chats, with the policy as the
high-level rule and the procedure as the exact steps and technology Claude uses.

Section 19.3 now has a Process level between Standard and Procedure, defined from ISO 9000:2015 (a process is a
set of interrelated or interacting activities that use inputs to deliver an intended result; a procedure is a
specified way to carry out an activity or a process) and illustrated with the Chapter 14 incident response
lifecycle and its playbooks. A new worked example, When Claude Ends an Abusive Chat, sorts Anthropic's public
statements into the five levels: the one-line Usage Policy prohibition (policy, including the trap that
Anthropic files it under a heading called Universal Usage Standards), the published conditions for ending a
conversation (standard), the Safeguards loop from writing the policy through training, pre-release testing,
enforcement, feedback and revision (process), the six steps inside one conversation, ending with the
end-conversation action shown in the Claude Opus 4 system card and the app closing the thread (procedure),
and the feedback advice and scope note (guideline). It closes with a five-level table, two exercises and an
answer key. Learning objective 3, a Process key term, the opening of Section 19.15, the chapter summary, review
questions 16 and 17 (answers C and A), references 22 to 30 and index terms were updated to match.

Where the procedure describes mechanics Anthropic has not published, the text says so: the system card's test
transcript shows the action as end_conversation, and the developer documentation explains that a tool call is
returned by the model and executed by the application, so the section calls the action a tool on that basis
and states that the product wiring is not public.

Sources read directly: Anthropic, 2026 Usage Policy update (October 8, 2026); Anthropic Usage Policy effective
November 12, 2026; Anthropic, Claude Opus 4 and 4.1 can now end a rare subset of conversations (August 15,
2025); Anthropic, Building safeguards for Claude (August 12, 2025); System Card: Claude Opus 4 & Claude Sonnet 4,
Section 5.7 and Transcript 5.7.A; the published Claude Opus 5.5 system prompt (September 22, 2026); Anthropic's
tool use documentation; Brandom, TechCrunch (October 8, 2026); the NIST glossary entry reproducing ISO 9000:2015
3.4.5. The Gadgets Now article the reader linked could not be fetched from this session and is not cited.

Checks: check_acronyms.py 0 failures; the nine new reference links return 200; no accidental math in the
chapter; jupyter-book build clean; the new section, table, exercises and questions screenshotted; word counts
regenerated (book about 672 pages).

## 2026-10-09: what runs at each privilege level, why rings 1 and 2 go unused, and Intel TDX (Section 1.6)

The reader asked for SMM firmware, TPMs, TEEs and TDX to be expanded, for examples of the software and hardware
that run at each CPU ring, and for an explanation of why there are two privilege levels for device drivers. They
also supplied two notes on TDX, the second stressing that TDX adds no numbered ring.

Section 1.6 gains five subsections before the trusted computing base, which now has its own heading:

- What Runs at Each Level: a table of real software and hardware for x86 rings 3 to -3 and the discrete TPM, a
  table for Arm EL0 to EL3 in both worlds (OP-TEE, Trusty, Trusted Firmware-A BL31, Hafnium, pKVM), and the
  Apple Secure Enclave.
- Why Rings 1 and 2 Were Meant for Device Drivers: Intel's graded-trust design, the IOPL and I/O permission
  bitmap, why mainstream systems use only rings 0 and 3 (paging treats rings 0 to 2 alike, 64-bit mode dropped
  segment limit checks, portability), Xen's use of ring 1, and today's replacements: user-mode drivers (UMDF),
  user-mode security products after the July 2024 CrowdStrike outage, virtualization-based security, and the
  IOMMU with Kernel DMA Protection.
- Beneath Ring 0: VMX root and non-root operation, SMM (SMI, SMRAM, RSM, the confused-deputy and Memory Sinkhole
  attacks, WSMT, the SMM-transfer monitor, the Secured-core SMM requirement), and the security processors (CSME,
  AMD Secure Processor, Pluton).
- The Trusted Platform Module Up Close: keys, measurements, sealing with PCR 7, attestation, the Windows 11
  requirement, Pluton no longer acting as the TPM on 2026 AMD and Qualcomm silicon, and three attack lines (bus
  sniffing, TPM-Fail timing, faulTPM fault injection) with the enhanced-PIN lesson.
- Trusted Execution Environments: enclaves, secure worlds and confidential virtual machines (SEV-SNP, Arm CCA),
  then TDX: SEAM beside VMX root, the Intel-signed TDX module, trust domains with their own rings 0 and 3, guest
  kernel support since Linux 5.19, Xeon generations, Azure and Google Cloud offerings and their live-migration
  limits, and a Going Deeper box on SEAMCALL, TDCALL and TDG.VP.VMCALL (TDVMCALL in the Linux source), MKTME,
  the owner bit and MAC, shared memory, and MRTD and RTMR attestation.

The x86 rings figure was redrawn: the TDX trust domain is now a dashed band across rings 3 to 0, and the TDX
module sits in a SEAM box in the ring -1 band with a callout that SEAM is a mode beside VMX root, not a new
ring. The alt text matches. Learning objective 9, three key terms, the chapter summary, review questions 13 to
15 (answers A, D, A), references 19 to 51, index terms and four Appendix B glossary entries were updated.

Left out because no primary source could be found: VMware vSphere support for TDX, a vTPM in TDX 1.5, and OS/2
specifics for rings 1 and 2. The supplied note's claim of unchanged guests was narrowed: applications run
unchanged, but the guest kernel needs TDX support.

An independent fact-check found no outright errors and twelve precision issues, all fixed: the PIN lesson now
says a long alphanumeric (enhanced) PIN, because faulTPM estimates even a ten-digit numeric PIN falls in about
half a minute; the bus-sniffing claim matches its source; the Memory Sinkhole is described as subverting SMRAM
protection; guest rings are cited to SDM Vol. 3C Sec. 26.3; the IOPL text mentions the I/O permission bitmap;
SMM's origin follows SDM Vol. 1 Sec. 3.1; TPM-Fail timing reads within minutes; the 2025 Microsoft post is cited
for the private preview; most Arm levels are split; 64-bit mode replaces long mode; both CrowdStrike posts are
credited to David Weston; and the discrete TPM examples are sourced to TPM-Fail.

Sources read directly: Intel SDM 325462-093US (September 2026); Barham et al. 2003; Cheng et al. 2023; Moghimi
et al. 2019; Jacob et al. 2023; the WSMT specification 1.0; Microsoft Learn pages on user and kernel mode, UMDF
failures, VBS, Kernel DMA Protection, System Guard, Silicon assisted security, Windows 11 Secured-core PCs, TPM
overview and fundamentals, BitLocker countermeasures, Hardware root-of-trust, Pluton and Pluton as TPM, and Azure
confidential VMs; Weston 2024a and 2024b; Microsoft 2025; Tanenbaum's open letter; OP-TEE, Trusty, TF-A, Hafnium,
AVF, Apple Secure Enclave, Kernel Newbies 5.19, canonical/tdx, Google Cloud supported configurations, and the
Linux TDX documentation and tdx.h header.

Checks: check_acronyms.py 0 failures (SL scoped as a Chapter 1 literal for the Intel386 SL); MyST math scan shows
no new math tokens; every new URL resolves (Intel's SDM page, doi.org and the canonical/tdx page refuse scripts
but were confirmed another way); jupyter-book build has no warnings; tables, figure and Going Deeper box
screenshotted; word counts regenerated.

## 2026-10-22: thread states, a pointers primer, and the shell/shellcode distinction (Chapter 15)

The reader asked to fold in a set of notes on Windows process and thread states, pointers, and the three things
called shell. Chapter 15 already covers DLL and process injection in an analyst frame (Section 15.10 Code
Injection, and Section 15.33 Covert and Stealthy Launching), so that material was left as is and not expanded;
the new work is the systems background around it.

Three additions:

- Section 15.23 (Windows Internals for Malware Analysts) gains a "Thread states" paragraph. This is where
  verifying the reader's notes paid off: the notes listed seven process-or-thread states including Suspended.
  In Windows the scheduler states are a thread property, and the documented set is Initialized, Ready, Standby,
  Running, Waiting, Transition, Deferred Ready, and Terminated. Suspended is not among them: a thread created
  CREATE_SUSPENDED or halted with SuspendThread is simply not a ready thread, which the text states and ties to
  process hollowing as a detection cue.
- A new Section 15.45 (Pointers and Process Memory for the Analyst) covers what a pointer is, data versus
  function pointers, the stack, heap, and static-data and code sections, the shared address space versus the
  per-thread stack, and the instruction and stack pointer registers (RIP/EIP, RSP/ESP), all framed for reading
  disassembly and tied to Sections 15.23, 15.43, and 15.44 and to Chapter 9. It has three exercises and an
  answer key.
- A note at the head of the shellcode subsection (Section 15.10) separates a shell (the command interpreter),
  a shell script (a .sh file), and shellcode (an exploit payload in native machine code, not managed byte
  code), a distinction the reader asked for and a common point of confusion.

Learning objective 9, three key terms (thread state, pointer, shellcode), the chapter summary, the index, and
references 70 to 74 were added. The injection subsections were not touched.

Sources read directly and cited: Microsoft Learn ThreadState enumerations (Microsoft.Windows.EventTracing.Cpu
and System.Diagnostics), the Context Switches page, and the SuspendThread function page, plus Windows Internals,
Part 1, 7th ed. (Yosifovich, Ionescu, Russinovich, and Solomon, 2017) for the full thread state machine. All
four Microsoft URLs were checked and resolve.

Checks: check_acronyms.py 0 failures (RIP, RSP, EIP, ESP already literals); the MyST math scan shows no new math
tokens in Chapter 15; jupyter-book build is clean apart from the two pre-existing asm-lexer notices in other
Chapter 15 code blocks; the new blocks were screenshotted; word counts regenerated.

## 2026-10-27: the CyberChef workshop as Section 16.14, with figures, worked solutions, and news

The reader asked that every material and challenge of the two-part CyberChef workshop (Decode, Defend,
Decide, built in fall 2026 for the CyberNinjas club at LaGuardia) be in the book, expanded with
illustrations, examples, and news, and verified. Section 16.14 (A Two-Part Workshop: From CyberChef
Challenges to a Case Briefing) now holds all of it, so the workshop can be rerun or practiced alone.

- Part 1: the three families of Section 2.1 and a five-column comparison table (with the security
  property each family buys), the five challenges with inputs, recipes, and section pointers, the
  bottle, napkin, and curd analogies, the dial picture for key length with the crib arithmetic
  (7c XOR 43 = 3f), the keyspace numbers, and the five-point debrief.
- Part 2: the Meridian Outfitters case, the five pieces of evidence with recipes, the four-step story,
  the two weak links (prompt injection, and an AES key left in a configuration backup, CWE-798 and
  CWE-321), the five-part executive briefing modeled on the incident report of Section 14.27, three
  starter recommendations, and a practice rubric (20, 20, 25, 25, 10).
- Running the Workshop: run-of-show tables for both hours, now with a slot to deliver and score the
  briefings, and notes for room, video call, and hybrid delivery.
- Two code cells reproduce every flag and finding with the standard library and `cryptography`; their
  output is stored and folded with the hide-output tag so the answers stay hidden until opened.
- Three new figures from scripts/figures/ch16_workshop.py: ch16_classify.png (two questions sort the
  five challenges), ch16_keyspace.png (time to try every key at 10^12 guesses a second), and
  ch16_case_chain.png (the evidence chain from E1 to the briefing).
- News in Focus: The Workshop's Mistakes in Recent Incidents maps each challenge to verified events:
  Tenda CVE-2026-22080, the Shai-Hulud worm, and XLab's Mr_Rot13 (Base64 and ROT13 as a lock); the
  Black Hills 0xFA loader, Huntress on DarkMe's broken RC4, and Rapid7 on Chrysalis (XOR); the final
  NIST IR 8547 (AES after the quantum transition); GitGuardian's 2026 report and the October 2026
  LiteLLM release compromise (a key never revoked); Notepad++ CVE-2025-15556 (an integrity check never
  made); and EchoLeak CVE-2025-32711, the OWASP 2026 list, and ForcedLeak (prompt injection and
  exfiltration).

Also: learning objectives 8 and 9, the key term CyberChef recipe, the chapter summary, the index,
references 20 to 42 (with the reference intro updated), and Lab Assignment pointers to Section 16.14
from Chapters 2 and 14. Section 2.21 now records that NIST IR 8547 became final on October 27, 2026
(it had said initial public draft), with the federal deadlines of Executive Order 14412 and OMB
M-26-15 and the report's position on AES; Chapter 2 reference 65 cites it. Eight names that only look
like acronyms (CIVN, DarkMe, GenAI, M365, N300, PyPI, WinGUp, XLab) were added to the literal list in
acronyms.json.

An independent fact-check of the draft found 25 issues, all fixed before publishing. The main ones:
the root cause contradicted the case's own story (now two weak links, with the company as the
encryptor), the hash row recommended SHA-256 for password storage (now only inside a slow, salted
scheme, per Section 2.9), the debrief said a wrong IV gives noise (it garbles only the first block),
the page claims overstated (Evidence 5 shows its answer by design; Evidence 4 and 5 links carry no
input), and gchq.github.io/CyberChef serves a later development build than the 11.5.0 release the
workshop pages host. The two practice pages in the tex2pdf repository were corrected to match.

Sources: every news item was read on October 27, 2026 at its primary source (NVD records through the
NVD API, the vendor and researcher posts, the CISA alert, the GitGuardian report, the NIST IR 8547
PDF, the OWASP resource page) and, for the OWASP 2026 ranking, the Cloud Security Alliance note,
since the official PDF is gated. All 23 new reference URLs resolve (three refuse scripted requests
and were read through a browser fetch). The practice pages were tested end to end after the edits:
both accept all five answers, with no script errors.

Checks: check_acronyms.py 0 failures across the book; the worked solutions were rerun and their
stored output matches byte for byte; a CI-mirror jupyter-book build is clean apart from the two
pre-existing asm-lexer notices in Chapter 15; the new section was screenshotted; word counts
regenerated.

### Still left for you

- The LiteLLM incident is days old; the project promised to publish its process changes, so that
  paragraph may need an update once they and any later analysis appear.
- The Part 2 slide deck and facilitator guide still tell the earlier version of the case (the
  attacker encrypting the file, one root cause); align them with Section 16.14 before November 11.
- Before each run of the workshop, open every link once, as Running the Workshop advises.

## 2026-10-27 (second entry): one week of October 2026 news, and the landmark bugs, across five chapters

The reader asked that seven topics from a news roundup be included in the book, expanded with
illustrations, examples, and news, and verified: PHP2Shell, a backdoored Python package with 23
million weekly downloads, a GitLab bug dating back to 2014, rogue AI agents inside bank accounts, the
eMudhra certificate authority keys made from numbers under 256, a Japanese cyber national emergency, and
other critical bugs such as Y2K, Heartbleed, and Log4Shell. Each topic was researched at its primary
sources, and three of the roundup's descriptions turned out to be imprecise; the book follows the
sources, not the roundup.

- Section 2.4 gains a case on eMudhra: eight intermediate CA keys on P-384 were integers below 256
  (Mozilla Bugzilla 2083449), the PKI response from revocation to blocklists to root removal, about
  30,800 certificates under the removed root, and a code cell that recovers a small key and screens for
  them. The roundup's "HTTPS keys" were the CA's own intermediate keys, not customers' keys.
- New Section 9.39, Landmark Bugs, from the Morris Worm to the Year 2038: a table from the Morris worm
  to the CrowdStrike update, a figure of how long bugs stayed hidden (Shellshock 25 years, GitLab 12,
  Log4Shell 8), and a code cell on Y2K two-digit years and the 2038 overflow. Heartbleed, Log4Shell,
  and WannaCry point to their existing treatments.
- New Section 10.14 on PHP2Shell (CVE-2026-109618 and CVE-2026-109619, in KEV since October 26) and
  GitLab CVE-2026-110264, whose path runs through the org-ruby gem added in May 2014 and an unescaped
  `Regexp.new`; a figure of both attack paths and a code cell on regular expression injection.
  PHP2Shell is two CVEs; a third, narrower one (CVE-2026-115560) followed on October 23.
- New Section 14.29 on Japan's national response in October 2026, with a timeline figure. No emergency
  was declared: an LDP official said the situation could be called an emergency in cyberspace.
- Section 17.8 gains the LiteLLM 1.107.0 case (the 23 million weekly downloads are Socket's figure)
  with a timeline figure and a code cell on `.pth` startup hooks and hash pinning; Section 17.12 gains
  the AI agents in bank accounts case with a figure contrasting shared passwords and delegated tokens.
  The agents were mostly following their users' instructions through shared credentials, not rogue.

Also: a key term, an index entry, a summary sentence, and references in each of the five chapters,
new literal names and four expansions in acronyms.json, and the figure script
scripts/figures/news_2026_10.py.

Sources: every number and date was read at its primary source on October 27, 2026 (NVD API, CISA KEV
feed, Mozilla Bugzilla REST API, vendor and researcher posts, the Japanese government PDF, the org-ruby
gem source, and GitLab's repository API). An independent fact-check then raised 40 issues, none of them
fabrications; all were fixed before publishing, among them the Chapter 14 table's lifecycle labels, the
middle layer of the eMudhra chain, and the claim that banks could not tell agents from customers.

Checks: check_acronyms.py 0 failures across the book; the four code cells were rerun and their stored
output matches; a CI-mirror jupyter-book build is clean apart from the two pre-existing asm-lexer
notices in Chapter 15; the new sections were screenshotted; word counts regenerated.

### Still left for you

- Several of these stories are days old (LiteLLM's process changes, eMudhra's root cause, the third
  PHP CVE, Japan's emergency measures); expect to update them as final reports appear.

## 2026-10-28: Part 1 buttons open an empty CyberChef (Section 16.14)

Before the first workshop session, the reader asked that the Part 1 challenge page stop handing out
answers through its Open in CyberChef links. The page's buttons now open an empty CyberChef, each card
names the operations to drag into the recipe and shows any key, IV, or size (the AES key and IV are now
on the card), and the instructions explain the steps. Section 16.14 was updated in two places to say so;
the Part 2 page is unchanged. The parameterized solution links stay out of the page and the deck.

## 2026-10-28: hands-on threat hunting with the logs you already have (Section 12.21)

The reader asked to fold in a set of grep-first threat hunts and to expand and verify everything. Chapter 12
already had conceptual threat hunting (12.11) and log sources (12.13), so this is the practical, command-line
complement: a new Section 12.21 with seven hunts over logs nearly every Linux host already writes, each with a
verified command, real sample output, a false-positive and evasion note, and a MITRE ATT&CK technique ID, plus
four exercises and an answer key.

The seven hunts: rank failed SSH logins by source (T1110.001); find a success after many failures from the same
address, the breach moment (T1078); scanner user agents in web logs (T1595.002); base64 blobs decoded out of
URLs (T1027); cron jobs that run from /tmp or pipe the web into a shell (T1053.003); every sudo to root and who
opened an interactive shell (T1548.003); and inverting the normal egress ports (T1571). All framed as detection
on systems you own, with the honest caveat that each is a cheap first pass, not a finished control.

Everything was verified on a real lab in the container: synthetic auth, web, cron and connection logs were
generated and every pipeline run, so the sample output is real. Source-verified facts: sqlmap's default
User-Agent is sqlmap/<version>#<type> (https://sqlmap.org) and masscan's banner probe carries masscan, both from
their source; OpenSSH 9.8 (2024-07-01) split the daemon into sshd and sshd-session, so the hunts match the
message text rather than the process tag; auth logs are /var/log/auth.log on Debian and /var/log/secure on Red
Hat; and all seven ATT&CK IDs were checked against attack.mitre.org.

An independent fact-check re-ran every command from scratch and verified every source, and caught three real
errors that were fixed. Nikto does not identify itself by default: current Nikto draws its agent from a
user-agent database whose first entry is an ordinary Chrome string, so a default Nikto scan masquerades as a
browser and slips past a name grep. The section now says so and uses Nikto as the cautionary case for why
user-agent hunting is incomplete. The ss sample output dropped its State column, because ss suppresses it when a
state filter is given; the awk peer-port indexing by $NF was already correct. And the answer to exercise 1 now
names the 300-failure address, matching its own reasoning. Two smaller fixes: the sqlmap format now shows the
build-type suffix, and the journald command notes the unit is sshd on Red Hat.

Learning objective 9, a Brute-force attack key term, index terms, and references 5 to 8 (sqlmap, Nikto, masscan,
and the OpenSSH 9.8 notes) were added.

Checks: check_acronyms.py 0 failures (SMTP and cgi-bin handled); the MyST math scan shows no new math tokens in
Chapter 12; jupyter-book build is clean with no warnings; the new section and the two corrected blocks were
screenshotted; word counts regenerated.

## 2026-10-29: Part 2 buttons open an empty CyberChef (Section 16.14)

The Part 2 case page now matches Part 1: Open in CyberChef opens an empty CyberChef on every
card, and each card's recipe line names the operations, so no click reveals an evidence-tag.
The paragraph in Section 16.14 that described the old Part 2 buttons now says both pages work
the same way. All five evidence items were solved on the CyberChef 11.5.0 copy with only the
operations the cards name, and all five answers pass the live page's Check button.

## 2026-12-22: computer security course materials, Chapters 1, 2, and 11

The author asked to bring the materials of a complete computer security course into the book, inside the existing
chapters and in session order. Examinations are covered by topic only; no examination question is reproduced.

Chapter 1 gained attack classes (active, passive, inside, outside) and policy, mechanism, and assurance. Chapter 2
gained counting keys and storage encryption levels. Chapter 11 gained authorization models, a bank role-based access
control case, an ATM case, biometrics at scale, and identity federation. Each chapter also gained practice questions
with worked answers and a guided lab with answers.

Checks: every lab command was run as an ordinary user and the printed outputs were compared with the answers; the new
facts were checked against RFC 4949, NIST SP 800-111, and the original case-study papers. number_figures.py,
check_empty_blocks.py, check_dollars.py, check_math.py, and check_acronyms.py are clean.

## 2026-12-22: computer security course materials, Chapters 3 and 12

Chapter 3 gained application-layer floods (HTTP, Slowloris, slow POST, Session Initiation Protocol, HTTP/2 Rapid Reset),
backscatter and network telescopes, sizing calculations with code, and responding to a denial-of-service attack. Chapter
12 gained the base-rate fallacy, distributed and hybrid intrusion detection, and the IDMEF and IDXP formats. Both gained
practice questions with worked answers and a guided lab with answers. Examinations are covered by topic only.

Checks: every lab command was run and compared with its answer; amplification factors match CISA alert TA14-017A; RFC
4765 status and date and the DIDS authors were checked against the sources; all scripts/check_*.py are clean.

## 2026-12-22: computer security course materials, Chapters 4 and 15

Chapter 4 gained spam and malspam with a filtering model. Chapter 15 gained worm growth arithmetic with code, a payload
table, and a comparison of endpoint protection platforms, sandboxes, and endpoint detection and response. Chapter 4
gained practice questions, and Chapter 15 gained practice questions and two guided labs, all with answers. Examinations
are covered by topic only.

Checks: every lab command was run and compared with its answer; the worm figures match Moore and colleagues (2003), and
the macro figure matches Proofpoint (2022); all scripts/check_*.py are clean.

## 2026-12-22: computer security course materials, Chapters 9 and 10 (software security)

Chapter 9 gained nonmalicious programming flaws, spatial and temporal memory safety with compiled C programs and
AddressSanitizer output, and safe use of the shell, environment, and temporary files. Chapter 10 gained input handling at a
trust boundary and context-aware output encoding. Both gained practice questions and a guided lab with answers.
Examinations are covered by topic only.

Checks: every code cell and every lab command was run; the C programs were compiled with gcc and their real output is
stored; the CVSS arithmetic was recomputed; all scripts/check_*.py are clean.

## 2026-12-22: reverse engineering topics merged into Chapters 15 and 12

The author asked to cover the topics of a course in software reverse engineering inside the existing chapters, with no
new chapters and without printing examination questions. A first version had printed the midterm and final as a
separate Chapter 21 (commit c398435); it was removed the same day (commit c77dd41).

Each examination topic was checked against the book, and the gaps were filled where they belong, with new examples
that share no data with the examinations: 15.20 (a YARA recipe with a file-type gate and wide strings), 15.27 (code
that runs before main), 15.31 (from observation to finding), 15.32 (from displacement to vtable slot), 15.34 (stable
and volatile indicators, fast flux, jitter arithmetic, and a tested Snort 3 rule), 15.36 (the verdict ledger, the
context window budget, and the disclosure sentence), 15.37 (address to file offset, image base under ASLR, and
recording a patch), 15.40 (linear sweep and recursive descent), and 12.7 (Snort 3 syntax). Seven key terms and one
learning objective were added to Chapter 15.

Two errors in the book were fixed. YARA recipe 3 in Section 15.20 called math.entropy without importing the math
module, so it did not compile. The Snort rule in Section 12.7 uses Snort 2 modifiers, which Snort 3 rejects; the text
now says so and gives the Snort 3 form.

Checks: the rules were extracted from the chapters as printed and run. The Snort 3 rule in 15.34 alerts on two of five
sessions in a synthetic capture, the rule in 12.7 loads, and all five YARA recipes compile, with recipe 5 matching one
of three test files. The listings come from small programs compiled for this purpose (GCC and MinGW), and the bytes at
the computed file offset match the disassembly. The repository checks are clean and jupyter-book builds with no
warnings.

## 2026-12-22: computer security course materials, Chapters 11 and 19 (operating systems and people)

Chapter 11 gained server security planning, Unix permission bits with the special bits and the umask, and application
security on a host, plus practice questions and a second guided lab with answers. Chapter 19 gained the four stages of
employment security with an account audit in code, e-mail and Internet use policies, and practice questions. Examinations
are covered by topic only. Permission strings that had lost dashes in the source quiz were restored.

Checks: every lab command was run as an ordinary user; the New York monitoring law was checked against the statute; all
scripts/check_*.py are clean.

## 2026-12-22: Advanced Systems Security topics merged into existing chapters

The author asked for fuller coverage of Advanced Systems Security in the existing chapters, without new chapters and
without copying any course question or answer key. Every topic was first checked against the
current text; topics that were already covered well were left alone. New material went into subsections of existing
sections, with new scenarios and new numbers. An automatic comparison of the new text with the course files (runs of
eight or more shared words) finds one match, a standard OpenSCAP command line.

What was added:

- Chapter 3, Section 3.5: converged communications (SIP, RTP, SRTP, toll fraud, STIR, iSCSI, FCoE).
- Chapter 5, Sections 5.4, 5.9, 5.10: data lifecycle and media sanitization (SP 800-88 Rev. 2), one system through the
  RMF (FIPS 199, high-water mark, baselines, inheritance, ATO), and the math of layered controls.
- Chapter 8, Sections 8.3 and 8.11: refused, dropped, and slow ports with scan-time math; credentialed scans.
- Chapter 11, Sections 11.8, 11.9, 11.10, 11.15, 11.17, 11.18: access control outcomes and MAC bypass, RADIUS and
  TACACS+ with BlastRADIUS, DDoS time to divert, identity proofing and assurance levels, biometric error math, proving a
  baseline (OpenSCAP, sshd -T, nftables, ACLs, file integrity), allowlisting, osquery, lost phones, SDN
  planes, NFV, clusters and availability math, and change control in detail.
- Chapter 12, Sections 12.9, 12.11, 12.13, 12.16: monitoring kinds, sampling and mirror port loss, DNS hunting, SIEM
  sizing, syslog priority, and continuous monitoring (SP 800-137).
- Chapter 17, Sections 17.9, 17.14, 17.15: service and deployment models, IMDSv2, running virtual machines safely, data
  warehouse access control, and Linux namespaces.
- Chapter 18, Section 18.2: CLOUD Act, GDPR Article 48, e-Evidence Regulation, cloud contracts, EU Data Act, and
  records of processing.
- Chapter 19, Section 19.10: writing an audit finding.
- Appendix I: TACACS+ over TLS 1.3 (RFC 9887) and VRRP version 3 (RFC 9568, which has no authentication) replace two
  stale rows. Appendix J, Table J.5 now names the sections to start with.

Verification: configuration output is from real runs in a lab container (OpenSCAP 1.3.9 with ComplianceAsCode 0.1.79,
OpenSSH 9.6p1, nftables, PostgreSQL 16.15, osquery 5.19.0, unshare). The RADIUS code reproduces both values of the worked
example in RFC 2865, section 7.1. Control counts were taken from the NIST OSCAL baselines, Release 5.2.0. NIST and RFC
statements were checked in the documents themselves, CVE and KEV facts in the CVE and CISA records.

Nine figures were added, with sources in scripts/figures/v2/net_defense_topics.py and security_topics.py. Adding tables moved the budget
table of Chapter 19 from 19.8 to 19.9, and its plain-text mentions were updated.

### Still left for you

- RADIUS over TLS was waiting in the RFC Editor's queue; update the reference in Chapter 11 when the RFC number appears.
- The EU ban on cloud switching charges starts January 12, 2027; Chapter 18 already gives that date.

## 2026-12-22: computer security course materials, Chapter 10 (web and browser security)

Chapter 10 gained HTTP method semantics and verb tampering, Basic and Digest authentication, six attacks on a session
token, attacks on the browser and its user, the same-origin policy with its exceptions and CORS, and a strict Content
Security Policy, with seven figures from the course slides. It also gained practice questions and four guided labs with
answers. Examinations are covered by topic only.

Checks: the Digest code reproduces the test vector of RFC 7616; the CORS demonstration runs two local servers and stores
their real output; every lab command was run; all scripts/check_*.py are clean.

## 2026-12-22: computer security course materials, Chapter 10 (database security)

Chapter 10 gained keys and constraints, database roles with views and stored procedures, SQL injection in numeric fields,
inside procedures, and out of storage, the difference attack on averages, and database encryption, with four figures from
the course slides, practice questions, and two guided labs with answers. Examinations are covered by topic only. The
sample identification numbers in the lab were replaced with numbers that can never be issued.

Checks: the role, procedure, and dynamic SQL examples were run on PostgreSQL 16 and the printed answers are its real
output; every lab command was run; all scripts/check_*.py are clean.

## 2026-12-22: computer security course materials, Chapter 10 (secure development)

Chapter 10 gained security in every step of development with a cost model in code, four tasks that catch different flaws,
and four secure development models, with three figures from the course slides, practice questions, and two guided labs with
answers. Examinations are covered by topic only.

Checks: every lab command was run; the numbers for BSIMM16 (128 activities, 111 organizations, February 2026) were checked
against the publisher; all scripts/check_*.py are clean.

## 2026-12-23: reverse engineering course materials, assignments, labs, and Sessions 1 to 3

Topics from the course assignments, the in-class lab exercises, and the first three lecture sessions were compared with
the book term by term, and the missing ones were merged into Chapter 15 with new examples. No assignment, lab, or
examination question is copied. Added: 15.3 (fingerprints, strings in two encodings, stack strings), 15.4 (strace and
ltrace, one run proves little), 15.10 (the PE header chain with a script, how an import resolves, exports and version
data), 15.21 (network modes, VirtualBox settings, isolation tests, INetSim settings, snapshot budget), 15.25 (baseline
comparison), 15.27 (Linux persistence, signs of injected code), and 15.37 (measured effect of packing on strings).

Checks: every listing comes from small harmless programs compiled for this purpose. The header script was extracted from
the page and run. VirtualBox option names were checked against the VBoxManage manual page and INetSim setting names
against the inetsim.conf manual page. Section 15.27 pointed to 15.4 for the PE format; it now points to 15.10.

Sessions 4 to 9 followed the same day. Added to Chapter 15: 15.8 (evidence that separates similar types), 15.22 (mov and
lea, division by a constant, jump tables, structure padding), 15.23 (reading Windows API names and constants, services,
DLL execution, COM, Windows persistence, WOW64 redirection), 15.26 (.NET, Java, and Python triage with real files), 15.33
(hooking and how to check for it), and 15.35 (three kinds of breakpoint, watchpoints, stepping, and what runs before the
entry point). Three wrong cross-references in 15.23 and 15.33 were corrected. The listings come from GCC, MinGW, the .NET
SDK, javac, Python 3.13, and gdb, run on small harmless programs.

Sessions 9 to 15 and the quiz topics came third. Added to Chapter 15: 15.5 (packing indicators with innocent causes, and
three kinds of packer), 15.10 (official PE field names with one address worked through, and shellcode emulators), 15.14
(five firmware and bootkit cases, and why kernel rootkits became less common), 15.15 (Android manifests, Go and Rust
files), 15.17 (Conficker), 15.18 (the Zeus source leak), 15.20 (the parts of a YARA rule), 15.22 (64-bit code), 15.23
(page permissions and call groups), 15.24 (recognizing encodings and ciphers), 15.30 (environment checks, for
recognition and reporting only), 15.32 (an object in memory and its constructor), 15.34 (what TLS still shows, and
domain generation), 15.35 (hardware breakpoints and read watchpoints), and 15.36 (rule-based tools beside language
models). Section 12.7 gained the Snort 3 position limits, tested on three small captures. Sources 100 to 107 were added
to the chapter's list. No exam, quiz, or lab question was copied. scripts/acronyms.json gained five names.

A second pass compared every teaching slide of the 13 decks with the book, topic by topic, and filled the last gaps: six
terms of the field (15.39), a command-line primer (15.37), bringing samples into the lab (15.21), looking at a running
process (15.4), Ghidra settings (15.3), array, loop, and tail-call shapes (15.22), registry value types and the loader
lock (15.23), changed Base64 alphabets (15.24), .NET tokens and the Agent Tesla case (15.26), older environment checks
(15.30), exceptions, strings, vectors, and class diagrams in C++ (15.32), capture reading and rule placement (15.34),
library breakpoints and the memory map (15.35), the AI Cyber Challenge results (15.36), Control Flow Guard (9.2), and
Windows credential protection (9.36). Sources 108 to 113 were added to Chapter 15.

## 2026-12-23: the sections of every chapter in logical order

The sections inside each chapter were put in teaching order: basics before details, an attack before its defense, and
case studies, reports, and practice material last. No section was removed and no chapter was added. The order changed in
every chapter except Chapter 8, and 342 of 464 sections have a new number. scripts/section_map_2026-12-23.csv lists the old and the new number of
each one. Page anchors are built from titles, so old links to a heading still work.

All references in the chapters, appendices, Introduction, companion notebooks, and figure sources were converted, and the
figures and tables were renumbered. Chapter openings, summaries, and sentences such as "the next section" were corrected
where the order they described had changed. The reading guide in scripts/gen_wordcounts.py was rewritten for the new
layout of Chapters 2, 15, and 17. Thirteen abbreviations are now spelled out at their new first use. In Chapter 15, the two
YARA exercises moved from the lab section to the YARA section (15.43).

Checks: the build has no warnings, all 10,710 internal links resolve, and every heading of the previous version is
present.

## 2026-12-23: computer security course materials, Chapter 5 (managing risk)

Section 5.3 gained the security management cycle and four depths of risk assessment, with a worked screening in code.
Section 5.11 gained the security plan and the work that keeps controls alive, with two small programs (a plan checker and a
baseline audit). The chapter also gained practice questions and a guided lab with answers, and Chapter 19 gained four practice
questions on controls for people. Three figures come from the course slides. Examinations are covered by topic only. No section
was added or renumbered: from now on this material goes inside the existing sections, in the logical order set on December 23.

Checks: every lab command was run and the answers match its output; the four approaches were checked against the contents of
ISO/IEC TR 13335-3:1998; all scripts/check_*.py are clean.

## 2026-12-23: computer security course materials, Chapter 17 (cloud and connected devices)

Section 17.12 gained the five characteristics of a cloud and two ways to lose cloud data, with a small signed-request model in
code. Its subsections were put in teaching order: what a cloud is, how it is built, what goes wrong, how to defend it.
Section 17.14 gained the parts of a device and its system, the message hub with a working model of topics and rules, four common
weak spots, the rules for makers as of December 2026, and protection at home and at work. The chapter also gained practice
questions and two guided labs with answers. Four figures come from the course slides. Two instructions that stood twice in the
guided labs of Chapter 10 were removed. Examinations are covered by topic only.

Checks: every lab command was run and the answers match its output; the Toyota, Ring, and Cloud Security Alliance figures and the
dates of the laws were checked on the web on December 23, 2026; all scripts/check_*.py are clean.

## 2026-12-23: computer security course materials, Chapters 17 and 20 (elections and cyber warfare)

Section 17.16 gained the three ways machines help people vote and software independence, before the argument for paper that
builds on them. Chapter 20 gained a table that separates cyber warfare from espionage, crime, and hacktivism, with the United
Nations norms of 2015. Chapter 17 gained a guided lab on tallies, sealed files, sampling, key sizes, and signed announcements,
with answers. Review questions were added to the practice sets of Chapters 1, 2, 5, 11, 12, and 17, and one to Chapter 20.
Examinations are covered by topic only.

Checks: every lab command was run, including the second scenario; the chance that a random sample misses the defect was
computed; the share of paper ballots was checked against the 2024 survey of the Election Assistance Commission.

## 2026-12-23: computer security course materials, worked exercises in ten chapters

The weekly exercises of the course were added as Worked Exercises before the practice questions they prepare, in Chapters 1, 2,
3, 4, 5, 9, 10, 11, 12, 15, and 17: cases, tables to complete, ten calculations with solutions, and discussion questions with
points to consider. Twenty-two short questions were added to the practice sets. Questions close to an examination were left out.

Checks: every calculation was computed again; two answers were corrected (strncpy adds no null byte for long input, and fuzz
testing belongs to verification while the final review belongs to release).

## 2026-12-23: computer security course materials, report assignments in ten chapters

The graded assignments of the course were added as Report Assignments, each with its program or commands, real output, and the
report questions with answers: Chapters 2, 3, 4, 5, 9, 10, 11, 12, 15, and 17. In Chapters 10 and 11 they stand with the practice
material of the same topic. Personal tokens, screenshots, submission steps, and grading rules were left out.

Checks: every program and command was run on December 23, 2026, the same-origin experiment in a real Chromium browser; the current
version of SAMM (2.2.0) and its license were read on the project page.

## 2026-12-23: computer security course materials, final review

The lab questions now ask the reader to record a result, not to paste it. One question in Chapter 12 that was close to an exam
question has been rewritten. Section 11.21 now points to the Bell-LaPadula model of Section 1.12. In Appendix J, Table J.3
lists the sections to start with for each week of the introductory course.

Checks: all references from the new course material to other sections (91) point to the right section after the reordering of
the chapters. Each of the 33 exam topics has a section that explains it.

## 2026-12-23: thirteen older review questions rewritten

Thirteen older questions in Chapters 1, 2, 4, 12, and 15 had nearly the wording of exam questions. Each one now tests the same idea
with a new situation. The letters of the correct options are unchanged, so the answer keys stay valid. Three written answers were adapted.

Changed: Chapter 1 Q1; Chapter 2 Q3, Q8, Q11; Chapter 4 Q2, Q3, Q5, and one knowledge check; Chapter 12 Q2, Q6, and one knowledge
check; Chapter 15 Q6 and one knowledge check.

## 2026-12-23: Advanced Network Security course material merged into the chapters

The author asked to bring the MAC 246 material into the book in course order: the topics of the midterm and final examinations, the
graded lab assignments, the 23 session labs, the quizzes, and the lecture slides. No new chapters, no examination questions, and every piece in its logical
place. The work was first done on the version of December 22 and was then rebuilt on the version of December 23, after the material of three other
courses had arrived and the sections had been reordered. Pieces that the book had gained in the meantime were left out: counting
keys, the base-rate fallacy, second-order SQL injection, RADIUS and TACACS+, credentialed scans, and the table of access control models.

What was added:

- **25 subsections**, each inside the section that covers its topic. 1.6: a fourth control category. 2.16: protecting email. 3.12: attacks on Wi-Fi and WPA3. 4.4, 4.8, 4.12:
  watering holes, physical security as a race, access to a machine, DMARC alignment. 5.13, 5.14: a worked business impact analysis, vendor agreements. 8.6, 8.11, 8.15: sizing a scan, true and
  false findings, the CVSS formula. 10.7: the cost of blind injection. 11.6, 11.8, 11.12, 11.17, 11.18, 11.20, 11.23, 11.28, 11.29: shapes of a screened subnet, router protections, IPsec, EAP methods,
  login levels, decision and enforcement, the parts of zero trust, file servers, the manageable network plan. 12.7: audit records. 13.2: what a hash proves. 14.26: measuring one incident.
- **207 practice questions** with answers in 16 chapters, and **47 guided labs** with answers in 14 chapters. Both follow the existing practice material, just before the references.
- **3 figures** (`scripts/figures/course_merge_2026_12.py`), evidence files in `assets/labs/guided/`, glossary terms, shared acronyms, learning objectives, and references.
- Appendix J: Table J.4 now names the sections to start with, and the new Section J.4 lists every guided lab in the book.

Order of the sections:

- **Zero trust moved from 11.11 to 11.23**, because it builds on VPNs, network access control, identity, and authorization. Sections 11.12 to 11.23 moved up by
  one. `scripts/section_map_2026-12-23b.csv` lists old and new numbers. Anchors are built from titles, so old links still work.
- Subsections that stood in the wrong section moved without a new number: access control lists from 3.13 to 3.18, Shodan from the news item of Chapter 7 to 7.10,
  IPv6 scanning from 8.14 to 8.4, mapping tools from 8.14 to 8.5, and from 9.25 privilege escalation to 9.33, post-exploitation to 9.40, and design patterns to 9.42.

Errors fixed on the way: Section 8.14 had the IPv6 multicast addresses for all nodes and all routers swapped. In the course material, a certificate chain lacked critical
extensions that Python 3.13 requires, a firewall exercise put rules for forwarded traffic in the INPUT chain, and the phishing lab used look-alike names that anyone could register (now under .example).
Chapter 1 Q6 was close to a midterm question and now tests the same idea with a new situation; its answer letter is unchanged.

Checks: every command and script of the labs was run, and the code in the book is identical to the code that was run. Arithmetic was recomputed. A line-by-line comparison shows that no line of the
previous version was lost. No question matches the wording of the 74 examination questions in all versions. The build has no warnings, and the internal links, formulas, figures, tables, and acronyms are clean.

### Still left for you

- The answers are public. Change the data or numbers before you reuse a lab, an assignment, or a quiz question for a grade.

## 2026-12-23: Advanced Systems Security, second pass: 17 additions, and subsections put in their logical order

The author asked for a second check of the Advanced Systems Security topics: that every topic of the course is covered, that nothing was lost in the
merges since December 22, and that the sections inside each chapter follow a logical order. All topics merged on December 22 are still present.

What was added, always inside the section that covers the topic:

- 2.17: the states of a key and cryptoperiods. 2.26: what the rules ask of cryptography, and what users must know.
- 5.9: how an assessor examines, interviews, and tests, with the sample size computed.
- 10.18: the function check and the object check in code.
- 11.10: one packet through a flow table, overlays, and a failover pair that was configured and timed. 11.18: token introspection. 11.20: rule-based
  control, separation of duties, and role mining. 11.22: trust between domains, and the extranet. 11.24: the life of a managed device. 11.29: the life of an
  asset, the configuration management plan, the change request, and where the days go in patching. 11.30: fail open and fail closed.
- 12.7: a central log server. 12.12: four questions answered with flow records.
- 15.31: the race between encryption and isolation. 17.12: the permission to change permissions.
- Three figures (`flows`, `trust`, and `patchdays` in `scripts/figures/v2/net_defense_topics.py`), 13 references, glossary terms, and learning objectives.
- Appendix J: Table J.5 names the new places to start.

Order (no section was added, removed, or given a new number):

- Chapter 1: the drawing of the seven rings moved from 1.10 to 1.6. Chapter 2: strength in bits comes before key management systems, and each demonstration
  follows the text that names it.
- Chapter 3: Wireless Networking Fundamentals moved from 3.11 to 3.9, before the generations of Wi-Fi. The encapsulation drawing moved from 3.18 to 3.3.
  Section 3.10 is now named ARP, DHCP, and DNS: Convenience and Its Abuse, and the old link still works.
- Chapter 7: the exposure lab moved from 7.12 to 7.10. Chapter 8: the pentester's toolkit from 8.14 to 8.5. Chapter 9: inside the Metasploit Framework from
  9.29 to 9.31. Chapter 10: CSRF and SSRF from the injection section, 10.6, to 10.14.
- Chapters 12, 15, and 17: code cells moved to the text that introduces them, and the lattice and language model subsection from 17.8 to 17.4.
- About 30 pointers that named their own section, or a section on the wrong side, were corrected in 12 chapters.

Checks: every new program was run. The tool output comes from Open vSwitch 3.3.9, keepalived 2.2.8, rsyslog 8.2312, nfdump 1.7.3, and apt on Ubuntu 24.04.
Facts were checked against the cited standards and vendor pages. A line-by-line comparison shows that only reworded lines differ from the previous version. No sentence of the new text
comes from the course's own questions; only two lines of tool syntax are the same. The build has no warnings, and the figures, tables, formulas, acronyms, and dollar signs are clean.

## 2026-12-24: Advanced Systems Security, third pass: the lab programs and handouts, compared with the book

The first two passes compared the book with the slides, exercises, quizzes, and lab documents of the course. This pass read the material that they did
not cover: the lab programs and notebooks, the session handouts, the classroom labs, a lecture transcript, and the older versions of the tests. Most
topics were already in the book. Twelve additions, always inside the section that covers the topic:

- 2.9: choosing the cost of a password hash from a measurement and the login peak. 2.17: rotating the outer key, the inner key, and destroying a key last.
- 5.6: the break-even point of an uncertain estimate. 5.11: what each control is worth, in place, planned, or taken away.
- 8.10: how Nmap decided what a service is, looked up or asked.
- 11.19: people who cannot use a biometric reader. 11.22: an access review, from two lists to a fix. 11.24: proving the effect of a firewall and not its
  presence. 11.29: the states of a change ticket.
- 12.2: a spike that hides itself from the mean. 12.10: a score for a new process. 12.11: rules based on volume, presence, and order.
- Two figures (`review` and `spike` in `scripts/figures/v2/net_defense_topics.py`), one reference, glossary terms, and learning objectives.

Order and structure:

- Chapter 18: Records of Processing moved from the end of the cloud subsection to its place after the rights of data subjects and before breach notification.
- Eight headings in Chapters 2, 4, 8, 11, 12, 14, and 19 had no opening sentence and now have one.
- Appendix J: Table J.5 names the new places to start, and Table J.4 points to 3.9 for wireless security, which moved there on December 23.

Checks: every new program was run. The tool output comes from Nmap 7.94, nftables, and OpenSSH 9.6 on Ubuntu 24.04. The settings for password hashing, the
baselines of the named controls, and the rule on biometrics were checked against OWASP, NIST SP 800-53B, and NIST SP 800-63B-4. The build has no warnings.

## 2026-12-24: Advanced Systems Security, fourth pass: every topic traced to the section that explains it

This pass took each topic of the course one by one and looked for the section of the book that explains it. Most were found. Fifteen additions, always
inside the section that covers the topic:

- 2.9: what `openssl enc` stores in a file and what it leaves out.
- 5.13: how parity brings a block back and why it cannot name a wrong one; the time between restored and working. 5.14: the numbers in a service level
  agreement. The key term for RTO said maximum tolerable downtime, which is a different measure. It is corrected here and in Appendix B.
- 8.15: exposure counted in machine-days, with the wait for detection. 9.37: how long a ticket lives, and what a disabled account can still do.
- 10.8: the same injection mistake in LDAP filters and XPath.
- 11.10: how many rules microsegmentation needs; moved sessions and spare capacity when a node leaves. 11.20: the names object-based and subject-based.
- 12.11: a door log compared with a console log. 12.12: how good a sampled number is. 12.21: coverage by data, and detectors that fail together.
- 17.12: leaks between guests without an escape, and noisy neighbors. 19.13: one maturity number and what it hides.
- Two figures (`parity` and `ticket` in `scripts/figures/v2/net_defense_topics.py`), three tables, twelve references, glossary terms.

Checks: every new program was run. The tool output comes from OpenSSL 3.0.13, MIT Kerberos 1.20.1, OpenLDAP 2.6.10, and xmllint on Ubuntu 24.04. The
renewals of the ticket over seven days were run with a moved clock. Facts were checked against the cited standards and vendor pages.
