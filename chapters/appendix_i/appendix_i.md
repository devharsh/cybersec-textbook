# Appendix I: Protocol Security Reference

This appendix collects every network protocol named in the book into a single reference. For each protocol it
gives the full form, the defining RFC or standard and the year of that document, the default port or ports,
the protocol's usage, the attacks it is commonly subject to, and the defenses that mitigate them.

A few conventions apply throughout. The RFC or standard listed is the primary defining document; many
protocols have been revised, updated, or obsoleted over time, and the original year is noted where it differs
materially from the current document. Ports are the IANA-registered defaults; real deployments may differ.
Some entries are not IETF protocols at all (for example IEEE, OASIS, ISO, Wi-Fi Alliance, or vendor standards),
and the responsible body is named in place of an RFC. Layer-2 and layer-3 protocols, which have no transport
port, are marked accordingly. Cross-references point to the chapters where each protocol is discussed in
context.

The attack and defense columns name mechanisms that are not themselves rows in these tables. They are
expanded once in {ref}`Table I.1 <tbl-appi-acronyms>` so that every column of every table below can be read without leaving the page.

```{table} Table I.1: Acronyms used in the attack and defense columns
:name: tbl-appi-acronyms

| Acronym | Stands for |
|---|---|
| AH | Authentication Header, the IPsec header that authenticates without encrypting |
| ATA | AT Attachment, the disk interface that Serial ATA succeeded |
| BEP | BitTorrent Enhancement Proposal, the BitTorrent specification series |
| BGP | Border Gateway Protocol, which also has its own row below |
| BGPsec | Border Gateway Protocol Security, the path-signing extension to BGP |
| BPDU | Bridge Protocol Data Unit, the spanning-tree control frame that BPDU guard filters |
| CHAP | Challenge-Handshake Authentication Protocol; MS-CHAPv2 is Microsoft's version 2 |
| CIFS | Common Internet File System, the old name for SMB version 1 |
| CoAP | Constrained Application Protocol |
| CSWSH | Cross-site WebSocket hijacking |
| DoT | DNS over TLS |
| DTP | Dynamic Trunking Protocol, the Cisco protocol that negotiates VLAN trunks |
| EAP | Extensible Authentication Protocol, which also has its own row below |
| EAPOL | EAP over LAN, the layer-2 encapsulation 802.1X uses |
| ESP | Encapsulating Security Payload, the IPsec header that encrypts |
| GRE | Generic Routing Encapsulation |
| HPACK | Header Compression for HTTP/2, the format defined in RFC 7541 |
| HSTS | HTTP Strict Transport Security |
| IKE | Internet Key Exchange, the IPsec key negotiation protocol |
| IMAP | Internet Message Access Protocol, which also has its own row below |
| IMAPS | IMAP over TLS |
| INIT | The association-setup chunk of the Stream Control Transmission Protocol; a message name |
| ISN | Initial sequence number, the value TCP randomizes to resist sequence prediction |
| KRACK | Key Reinstallation Attack, the 2017 attack on the WPA2 four-way handshake |
| LDAPS | LDAP over TLS |
| MACsec | Media Access Control Security, link-layer encryption defined in IEEE 802.1AE |
| mDNS | Multicast DNS |
| MITM | Man-in-the-middle |
| MS-xxx | A Microsoft protocol document number, as in MS-SMB2 and MS-CHAPv2 |
| MTA | Mail transfer agent; MTA-STS is its Strict Transport Security policy |
| NBT | NetBIOS over TCP/IP; NBT-NS is its name service |
| NFS | Network File System, which also has its own row below |
| NTP | Network Time Protocol, which also has its own row below |
| NSEC | Next Secure record, the DNSSEC proof that a name does not exist; NSEC3 is its hashed form |
| NTS | Network Time Security, the authentication layer for the Network Time Protocol |
| OPC | Open Platform Communications, the industrial family whose OPC UA row appears below |
| PAP | Password Authentication Protocol, which sends the password in the clear |
| PKCE | Proof Key for Code Exchange, the OAuth 2.0 extension that binds a code to its requester |
| PKINIT | Public Key Cryptography for Initial Authentication in Kerberos |
| PMKID | Pairwise Master Key Identifier, the field that made offline Wi-Fi cracking practical |
| POP3 | Post Office Protocol version 3, which also has its own row below |
| POP3S | POP3 over TLS |
| PSK | Pre-shared key |
| PXE | Preboot Execution Environment, network boot |
| RADSEC | Remote Authentication Dial-In User Service (RADIUS) over TLS, defined in RFC 6614 |
| RFB | Remote Framebuffer, the protocol that virtual network computing (VNC) speaks |
| ROA | Route Origin Authorization, the signed statement RPKI validates |
| RPKI | Resource Public Key Infrastructure |
| RST | Reset, the TCP flag that aborts a connection |
| RTP | Real-time Transport Protocol |
| SAE | Simultaneous Authentication of Equals, the WPA3 handshake |
| SAML | Security Assertion Markup Language |
| SASL | Simple Authentication and Security Layer |
| SCSI | Small Computer System Interface |
| SMTP | Simple Mail Transfer Protocol, which also has its own row below |
| SMTPS | SMTP over TLS |
| SNMP | Simple Network Management Protocol, which also has its own row below |
| SRTP | Secure Real-time Transport Protocol |
| SSDP | Simple Service Discovery Protocol, which also has its own row below |
| STARTTLS | The command that upgrades an already-open cleartext connection to TLS |
| UPnP | Universal Plug and Play |
| VoIP | Voice over IP |
| WebRTC | Web Real-Time Communication |
| WPS | Wi-Fi Protected Setup |
| XMPP | Extensible Messaging and Presence Protocol |
```

A trailing version marker is not a separate protocol: ICMPv6, DHCPv6, SNMPv1, NTPv4, NFSv4 and SMBv1
are versions of the base protocols, each of which is expanded in its own row below.

## I.1 Internet and Transport Layer

This table covers the protocols that carry packets across and between networks: IP with its ICMP and IGMP companions, ARP for local address mapping, and the TCP, UDP, and SCTP transports. For each one, the columns of {ref}`Table I.2 <tbl-appi-internet>` give the full name, the defining RFC and year, the port or layer, its usage, the common attacks against it, and the key defenses.

```{table} Table I.2: Internet and transport layer protocols
:name: tbl-appi-internet

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| IP (Internet Protocol) | RFC 791 IPv4 (1981); RFC 8200 IPv6 (2017) | none (layer 3) | Host addressing and packet routing | Address spoofing, fragmentation abuse, option abuse | Ingress/egress filtering (BCP 38), reverse-path checks, IPsec |
| ICMP (Internet Control Message Protocol) | RFC 792 (1981); ICMPv6 RFC 4443 (2006) | none | Diagnostics and error signaling (ping, traceroute) | Ping/Smurf floods, ICMP tunneling, redirect spoofing | Rate-limit, filter unneeded types, drop ICMP redirects |
| ARP (Address Resolution Protocol) | RFC 826 (1982) | none (layer 2) | Maps IPv4 addresses to MAC addresses on a LAN | ARP spoofing/cache poisoning leading to MITM | Dynamic ARP Inspection, DHCP snooping, static entries |
| TCP (Transmission Control Protocol) | RFC 9293 (2022; orig 793, 1981) | n/a (transport) | Reliable, ordered, connection-oriented byte streams | SYN flood, sequence prediction, RST injection/hijacking | SYN cookies, randomized ISNs, TLS, stateful firewalls |
| UDP (User Datagram Protocol) | RFC 768 (1980) | n/a (transport) | Connectionless, low-overhead datagrams | Amplification/reflection DDoS, source spoofing | Source-address validation (BCP 38), response-rate limiting |
| SCTP (Stream Control Transmission Protocol) | RFC 9260 (2022; orig 4960) | n/a (transport) | Multi-stream transport (telecom signaling, SIGTRAN) | Association hijacking, INIT flooding | INIT cookies, firewalling, segmentation |
| IGMP (Internet Group Management Protocol) | RFC 3376 v3 (2002) | none | IPv4 multicast group membership | Spoofed membership reports, flooding | IGMP snooping, filtering at the edge |
```

Discussed mainly in Chapter 3 (networking) and Chapter 11 (network defense).

## I.2 Naming and Address Assignment

Name resolution and automatic addressing are covered here, from DNS and its signed and encrypted variants to DHCP and the local fallback protocols LLMNR, mDNS, and NetBIOS. Read each row of {ref}`Table I.3 <tbl-appi-naming>` from left to right to find the standard and ports, what the protocol does, how it is attacked, and how to defend it.

```{table} Table I.3: Naming and address assignment protocols
:name: tbl-appi-naming

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| DNS (Domain Name System) | RFC 1034/1035 (1987) | 53 UDP/TCP | Resolves names to IP addresses | Cache poisoning, spoofing, tunneling, NXDOMAIN flood, DDoS | DNSSEC, DoH/DoT, response-rate limiting, sinkholing |
| DNSSEC (DNS Security Extensions) | RFC 4033/4034/4035 (2005) | 53 | Authenticates DNS records with signatures | Zone walking (NSEC), key mismanagement | NSEC3, key rollover, validating resolvers |
| DoT (DNS over TLS) | RFC 7858 (2016) | 853 TCP | Encrypts DNS queries | Traffic analysis, blocking | TLS, query padding |
| DoH (DNS over HTTPS) | RFC 8484 (2018) | 443 | Encrypts DNS inside HTTPS | Bypass of enterprise DNS controls | Enterprise resolver policy, allowlisting |
| DHCP (Dynamic Host Configuration Protocol) | RFC 2131 (1997); DHCPv6 RFC 8415 (2018) | 67/68 UDP (547/546 v6) | Automatic IP configuration | Rogue DHCP servers, starvation, spoofing | DHCP snooping, port security |
| LLMNR (Link-Local Multicast Name Resolution) | RFC 4795 (2007) | 5355 UDP | Local name resolution fallback | Poisoning and credential theft (Responder) | Disable LLMNR, enforce SMB signing |
| mDNS (Multicast DNS) | RFC 6762 (2013) | 5353 UDP | Zero-configuration local naming | Spoofing, information disclosure | Disable on untrusted networks, segmentation |
| NetBIOS (NetBIOS over TCP/IP) | RFC 1001/1002 (1987) | 137/138 UDP, 139 TCP | Legacy Windows naming and sessions | NBT-NS poisoning, host enumeration | Disable NBT-NS, block ports, SMB signing |
```

Discussed mainly in Chapters 3, 7, and 11.

## I.3 Web, Transport Security, and Identity

The rows below cover web traffic and the security and identity layers around it: HTTP in its three versions, QUIC, TLS and its predecessor SSL, DTLS, HTTPS, WebSocket, and the identity protocols OAuth 2.0, SAML 2.0, and OpenID Connect. The columns of {ref}`Table I.4 <tbl-appi-web>` move from the defining standard and ports to usage, common attacks, and key defenses.

```{table} Table I.4: Web, transport security, and identity protocols
:name: tbl-appi-web

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| HTTP (Hypertext Transfer Protocol) | RFC 9110 semantics, 9112 HTTP/1.1 (2022; orig 1945, 1996) | 80 TCP | Web request/response | Sniffing, MITM, injection, request smuggling | HTTPS/TLS, input validation, HSTS |
| HTTP/2 | RFC 9113 (2022) | 443 | Multiplexed binary HTTP | Rapid Reset DDoS (CVE-2023-44487), HPACK abuse | Patching, stream limits, TLS |
| HTTP/3 | RFC 9114 (2022) | 443 UDP | HTTP carried over QUIC | QUIC flooding, amplification | Address validation, rate limiting |
| QUIC | RFC 9000 (2021) | 443 UDP | Encrypted UDP transport with built-in TLS 1.3 | Amplification, connection flooding | Retry/address validation, limits |
| TLS (Transport Layer Security) | RFC 9846 v1.3 (2026, obsoleting RFC 8446 of 2018); v1.2 RFC 5246 (2008) | application (e.g., 443) | Encrypts and authenticates sessions | Downgrade, BEAST/POODLE (legacy), forged certs | TLS 1.3, HSTS, certificate pinning, strong ciphers |
| SSL (Secure Sockets Layer) | Netscape; deprecated by RFC 7568 (2015) | 443 | Legacy session encryption (predecessor of TLS) | POODLE; all versions are broken | Disable entirely; use TLS 1.2 or 1.3 |
| DTLS (Datagram Transport Layer Security) | RFC 9147 v1.3 (2022); v1.2 RFC 6347 (2012) | application/UDP | TLS for datagram transports (VPN, WebRTC, CoAP) | Amplification, downgrade | DTLS 1.3, cookies |
| HTTPS (HTTP over TLS) | RFC 9110; RFC 2818 (2000) | 443 | Secure web browsing | SSL stripping, mixed content | HSTS, redirect to TLS, secure cookies |
| WebSocket | RFC 6455 (2011) | 80/443 | Full-duplex channel over HTTP | Cross-site WebSocket hijacking (CSWSH), injection | Origin validation, wss (TLS), auth tokens |
| OAuth 2.0 | RFC 6749 (2012) | application (443) | Delegated authorization | Token theft, redirect/CSRF, phishing | PKCE, exact redirect URIs, short-lived tokens |
| SAML 2.0 | OASIS (2005) | application (443) | Federated single sign-on via XML assertions | Assertion forgery, XML signature wrapping | Validate signatures, audience and time restrictions |
| OpenID Connect | OpenID Foundation (2014) | application (443) | Identity layer on top of OAuth 2.0 | Token replay, identity-provider mix-up | Nonce, validate issuer/audience, PKCE |
```

Discussed mainly in Chapters 2, 3, 10, and 17.

## I.4 Email

{ref}`Table I.5 <tbl-appi-email>` covers the three email protocols: SMTP, which sends and relays messages, and POP3 and IMAP, which let clients download mail or access a mailbox on the server. Its columns give each protocol's standard, its plain and TLS-protected ports, its usage, the attacks it faces, and the defenses that counter them.

```{table} Table I.5: Email protocols
:name: tbl-appi-email

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| SMTP (Simple Mail Transfer Protocol) | RFC 5321 (2008; orig 821, 1982) | 25, 587 (submission), 465 (SMTPS) | Sends and relays email | Spoofing, open relay, spam, sniffing | SPF, DKIM, DMARC, STARTTLS, MTA-STS |
| POP3 (Post Office Protocol v3) | RFC 1939 (1996) | 110, 995 (POP3S) | Downloads mail to a client | Cleartext credentials, sniffing | TLS (995), strong authentication |
| IMAP (Internet Message Access Protocol) | RFC 3501 rev1 (2003); RFC 9051 rev2 (2021) | 143, 993 (IMAPS) | Server-side mailbox access | Cleartext credentials, sniffing | TLS (993), OAuth-based auth |
```

Discussed mainly in Chapters 3 and 4.

## I.5 File Transfer, Remote Access, and Sharing

Here {ref}`Table I.6 <tbl-appi-file>` gathers protocols for moving files, reaching remote machines, and sharing resources: FTP, FTPS, SFTP, and TFTP, the SSH and Telnet remote shells, the RDP and VNC remote desktops, and the SMB and NFS file-sharing protocols. Use the attacks and defenses columns to compare legacy cleartext protocols with their secured replacements.

```{table} Table I.6: File transfer, remote access, and sharing protocols
:name: tbl-appi-file

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| FTP (File Transfer Protocol) | RFC 959 (1985) | 21 (control), 20 (data) | File transfer | Cleartext credentials, bounce attack, sniffing | Replace with FTPS/SFTP, disable, restrict |
| FTPS (FTP over TLS) | RFC 4217 (2005) | 21 / 990 | FTP secured with TLS | Misconfiguration, NAT/firewall issues | Explicit TLS, restricted data ports |
| SFTP (SSH File Transfer Protocol) | IETF draft over SSH (RFC 4251 family) | 22 | File transfer tunneled over SSH | Weak keys or credentials | Key-based auth, SSH hardening |
| TFTP (Trivial File Transfer Protocol) | RFC 1350 (1992) | 69 UDP | Simple transfers (PXE boot, device configs) | No authentication, file disclosure/overwrite | Restrict, segment, disable where unused |
| SSH (Secure Shell) | RFC 4251-4254 (2006) | 22 | Secure remote shell and tunneling | Brute force, weak keys, first-connect MITM | Key auth, MFA, fail2ban, verify host keys |
| Telnet | RFC 854 (1983) | 23 | Legacy remote shell | Cleartext, sniffing, session hijacking | Replace with SSH, disable |
| RDP (Remote Desktop Protocol) | Microsoft MS-RDPBCGR | 3389 | Windows remote desktop | BlueKeep (CVE-2019-0708), brute force, MITM | Network Level Authentication, patch, VPN/gateway, MFA |
| VNC / RFB (Remote Framebuffer) | RFC 6143 (2011) | 5900 | Cross-platform remote desktop | Weak or cleartext auth, exposure | Tunnel over SSH/VPN, strong auth |
| SMB (Server Message Block) | Microsoft MS-SMB2 (SMB1 = CIFS) | 445 (139 legacy) | Windows file and printer sharing | EternalBlue (MS17-010), relay, null sessions | Patch, disable SMBv1, signing, block 445 at the edge (Section 11.26) |
| NFS (Network File System) | RFC 7530 v4 (2015); RFC 1813 v3 (1995) | 2049 | Unix/Linux file sharing | Weak host-based trust, exposure | Kerberos (NFSv4), export restrictions, firewalling |
```

Discussed mainly in Chapters 3, 9, 11, and 13.

## I.6 Management, Authentication, Time, and Logging

{ref}`Table I.7 <tbl-appi-management>` collects the protocols that manage devices, authenticate users, synchronize time, and transport logs: SNMP, LDAP, Kerberos, RADIUS, TACACS+, NTP, syslog, and 802.1X with EAP. Each row pairs the protocol's standard, ports, and usage with its common attacks and key defenses.

```{table} Table I.7: Management, authentication, time, and logging protocols
:name: tbl-appi-management

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| SNMP (Simple Network Management Protocol) | RFC 1157 v1 (1990); RFC 3411-3418 v3 (2002) | 161, 162 (traps) UDP | Monitoring and managing network devices | Default community strings, info leak, amplification | SNMPv3 (authentication and privacy), ACLs, change defaults |
| LDAP / LDAPS (Lightweight Directory Access Protocol) | RFC 4511 (2006) | 389, 636 (LDAPS) | Directory lookups and authentication | Anonymous bind, LDAP injection, sniffing | LDAPS/StartTLS, restricted binds, input validation |
| Kerberos | RFC 4120 v5 (2005) | 88 | Ticket-based network authentication | Kerberoasting, AS-REP roasting, golden/silver tickets | Strong service-account passwords, AES, PKINIT, monitoring |
| RADIUS (Remote Authentication Dial-In User Service) | RFC 2865 (2000) | 1812/1813 UDP (legacy 1645/1646); 2083 TCP with TLS | AAA for network access | Shared-secret/MD5 weaknesses (Blast-RADIUS), sniffing | Required Message-Authenticator, RADSEC (TLS), strong secrets, IPsec |
| TACACS+ (Terminal Access Controller Access-Control System Plus) | RFC 8907 (2020); RFC 9887 over TLS 1.3 (2025) | 49 TCP; 300 TCP with TLS | AAA for device administration | Weak body obfuscation, MITM | TLS 1.3 transport (RFC 9887), strong key, management network |
| NTP (Network Time Protocol) | RFC 5905 v4 (2010) | 123 UDP | Time synchronization | Amplification DDoS (monlist), spoofing | NTPv4 hardening, NTS (RFC 8915), restrict queries |
| syslog | RFC 5424 (2009) | 514 UDP (6514 TLS) | Event and log transport | Forged/spoofed logs, cleartext exposure | TLS (RFC 5425), source authentication, segmentation |
| 802.1X / EAP (port access control; Extensible Authentication Protocol) | IEEE 802.1X-2020; EAP RFC 3748 (2004) | EAPOL (layer 2) | Port-based network access control | Rogue supplicant, EAP downgrade, bypass | EAP-TLS, MACsec, certificate-based auth |
```

Discussed mainly in Chapters 9, 11, and 12.

## I.7 VPN and Tunneling

The VPN and tunneling protocols in {ref}`Table I.8 <tbl-appi-vpn>` range from IPsec, OpenVPN, and WireGuard to L2TP, GRE, and PPP, along with the legacy PPTP. The columns show each protocol's standard, its ports or IP protocol number, its usage, common attacks, and the defenses or replacements the table recommends.

```{table} Table I.8: VPN and tunneling protocols
:name: tbl-appi-vpn

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| IPsec (ESP/AH/IKEv2) | ESP RFC 4303 (2005); IKEv2 RFC 7296 (2014) | IKE 500/4500 UDP; ESP IP proto 50 | Encrypted IP tunnels and VPNs | Aggressive-mode PSK cracking, downgrade | IKEv2, strong DH groups, certificate auth |
| L2TP (Layer 2 Tunneling Protocol) | RFC 2661 (1999); v3 RFC 3931 (2005) | 1701 UDP | Layer-2 tunneling, usually with IPsec | No confidentiality on its own | Always pair with IPsec |
| PPTP (Point-to-Point Tunneling Protocol) | RFC 2637 (1999) | 1723 TCP + GRE | Legacy VPN | MS-CHAPv2 broken, traffic decryptable | Deprecate; use IPsec or WireGuard |
| GRE (Generic Routing Encapsulation) | RFC 2784 (2000) | IP proto 47 | Generic tunneling of arbitrary protocols | No encryption, spoofing | Encrypt with IPsec, apply ACLs |
| PPP (Point-to-Point Protocol) | RFC 1661 (1994) | n/a | Point-to-point link framing and auth | Weak legacy auth (PAP cleartext) | Use CHAP/EAP over secure transports |
| OpenVPN | Open-source project (2001) | 1194 UDP/TCP | TLS-based VPN | Weak configs, certificate issues | Strong TLS, certificates, tls-auth/tls-crypt |
| WireGuard | In-kernel since Linux 5.6 (2020) | 51820 UDP (configurable) | Modern, fast, minimal VPN | Endpoint exposure, key mismanagement | Key rotation, firewalling, least exposure |
```

Discussed mainly in Chapter 11.

## I.8 Routing, Switching, and Redundancy

{ref}`Table I.9 <tbl-appi-routing>` covers protocols that route traffic between and within networks and keep switched LANs and default gateways working: BGP, OSPF, RIP, Spanning Tree, VLAN tagging, and VRRP. For each, it lists the standard, port or layer, usage, typical attacks such as hijacking and spoofing, and the key defenses.

```{table} Table I.9: Routing, switching, and redundancy protocols
:name: tbl-appi-routing

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| BGP (Border Gateway Protocol) | RFC 4271 BGP-4 (2006) | 179 TCP | Inter-domain Internet routing | Prefix/route hijacking, route leaks | RPKI/ROA, prefix filters, max-prefix limits, BGPsec |
| OSPF (Open Shortest Path First) | RFC 2328 v2 (1998) | IP proto 89 | Intra-domain link-state routing | Spoofed link-state advertisements | HMAC authentication, passive interfaces |
| RIP (Routing Information Protocol) | RFC 2453 v2 (1998) | 520 UDP | Legacy distance-vector routing | Route spoofing/poisoning | Authentication, prefer OSPF, disable |
| STP (Spanning Tree Protocol) | IEEE 802.1D | n/a (layer-2 BPDUs) | Loop prevention in switched LANs | BPDU spoofing, root-bridge takeover | BPDU guard, root guard |
| VLAN / 802.1Q | IEEE 802.1Q | n/a (layer-2 tag) | Network segmentation | VLAN hopping (double-tagging, switch spoofing) | Disable DTP, change native VLAN, VLAN pruning |
| VRRP (Virtual Router Redundancy Protocol) | RFC 9568 v3 (2024; replaces RFC 5798) | IP proto 112 | Default-gateway redundancy | Spoofed active-router takeover (version 3 has no authentication) | Drop protocol 112 at access ports, control-plane filtering |
```

Discussed mainly in Chapters 3 and 11.

## I.9 Wireless

The four Wi-Fi security protocols in {ref}`Table I.10 <tbl-appi-wireless>` run from the original WEP through WPA and WPA2 to WPA3, plus the WPS pairing feature. The port column reads n/a for all of them, and the attacks and defenses columns show why WEP and WPS should not be used.

```{table} Table I.10: Wireless security protocols
:name: tbl-appi-wireless

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| WEP (Wired Equivalent Privacy) | IEEE 802.11 (1997) | n/a (layer 2) | Original Wi-Fi encryption | Completely broken (RC4/IV reuse) | Never use; move to WPA2/WPA3 |
| WPA / WPA2 (Wi-Fi Protected Access) | IEEE 802.11i (2004) | n/a | Wi-Fi link security | KRACK, PMKID/handshake cracking, weak PSK | WPA3, strong passphrase, 802.1X enterprise |
| WPA3 | Wi-Fi Alliance (2018) | n/a | Current Wi-Fi security (SAE handshake) | Dragonblood (early implementations) | Patch, WPA3-only mode, strong configuration |
| WPS (Wi-Fi Protected Setup) | Wi-Fi Alliance (2006) | n/a | Simplified device pairing | PIN brute force (Reaver), Pixie Dust | Disable WPS |
```

Discussed mainly in Chapters 3, 7, and 11.

## I.10 Multimedia, Messaging, IoT, and Discovery

{ref}`Table I.11 <tbl-appi-multimedia>` gathers a varied group: voice and video protocols such as SIP, RTP, and RTSP, device discovery through UPnP and SSDP, IoT and enterprise messaging through MQTT, CoAP, and AMQP, and chat and peer-to-peer protocols including XMPP, IRC, and BitTorrent. The columns give each protocol's standard, ports, usage, common attacks, and key defenses.

```{table} Table I.11: Multimedia, messaging, IoT, and discovery protocols
:name: tbl-appi-multimedia

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| SIP (Session Initiation Protocol) | RFC 3261 (2002) | 5060 UDP/TCP, 5061 TLS | VoIP and multimedia call signaling | Toll fraud, eavesdropping, registration hijack | TLS, SRTP, strong authentication |
| RTP / SRTP (Real-time Transport Protocol / Secure RTP) | RFC 3550 (2003) / RFC 3711 (2004) | dynamic UDP | Real-time audio and video transport | Eavesdropping, media injection | SRTP encryption and authentication |
| RTSP (Real-Time Streaming Protocol) | RFC 2326 (1998); v2 RFC 7826 (2016) | 554 | Streaming and IP-camera control | Exposure, missing/weak authentication | Authentication, segmentation, VPN |
| UPnP / SSDP (Universal Plug and Play / Simple Service Discovery Protocol) | UPnP/OCF; SSDP (expired IETF draft) | 1900 UDP | Automatic device discovery | SSDP reflection/amplification DDoS, exposure | Disable on WAN, segment IoT |
| MQTT (Message Queuing Telemetry Transport) | OASIS / ISO-IEC 20922 (2016) | 1883 (8883 TLS) | Lightweight IoT publish/subscribe | Cleartext, no auth, topic abuse | TLS, authentication, topic ACLs |
| CoAP (Constrained Application Protocol) | RFC 7252 (2014) | 5683 UDP (5684 DTLS) | REST-like messaging for constrained IoT | Amplification, spoofing | DTLS, rate limiting |
| AMQP (Advanced Message Queuing Protocol) | OASIS / ISO-IEC 19464 (2014) | 5672 (5671 TLS) | Enterprise message queuing | Cleartext, weak auth | TLS, SASL authentication |
| XMPP (Extensible Messaging and Presence Protocol) | RFC 6120 (2011) | 5222, 5269 | Messaging and presence | Spoofing, sniffing | TLS, SASL |
| IRC (Internet Relay Chat) | RFC 1459 (1993) | 6667 (6697 TLS) | Group chat (and historic botnet command and control, C2) | C2 abuse, cleartext | TLS, monitoring, egress control |
| BitTorrent | BEP specifications (no RFC) | 6881-6889 TCP | Peer-to-peer file sharing | Malware distribution, IP exposure | Policy controls, monitoring |
```

Discussed mainly in Chapters 3, 7, 15, and 17.

## I.11 Industrial Control Systems and Operational Technology

The industrial protocols in {ref}`Table I.12 <tbl-appi-ics>`, Modbus, DNP3, S7comm, PROFINET, BACnet, and OPC UA, connect PLCs, SCADA systems, and building automation. Their rows list the governing specification, ports, usage, common attacks, and key defenses, and segmentation appears as a defense for most of them.

```{table} Table I.12: Industrial control system protocols
:name: tbl-appi-ics

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| Modbus | Modbus Organization specification (1979) | 502 TCP | Reading/writing PLC and SCADA registers | No authentication or encryption, replay, command injection | Network segmentation, gateways, deep-packet monitoring |
| DNP3 (Distributed Network Protocol 3) | IEEE 1815-2012 | 20000 TCP/UDP | SCADA telemetry for utilities | Spoofing, replay | DNP3 Secure Authentication, segmentation |
| S7comm | Siemens (proprietary) | 102 TCP | Siemens S7 PLC communication | Replay, command injection (Stuxnet class) | Segmentation, strict access control |
| PROFINET | IEC 61158 / 61784 | 34962-34964 (and layer 2) | Real-time industrial Ethernet automation | Spoofing, denial of service | Segmentation, monitoring |
| BACnet | ASHRAE 135 / ISO 16484-5 | 47808 UDP | Building automation and control | Spoofing, exposure | Segmentation, BACnet/SC (secure connect) |
| OPC UA (OPC Unified Architecture) | IEC 62541 | 4840 TCP | Secure, vendor-neutral industrial interop | Misconfiguration, weak certificates | Security modes, certificate management, hardening |
```

Discussed mainly in Chapter 20 (and Chapter 17 for IoT).

## I.12 Storage Interfaces

These are storage access protocols rather than general-purpose IETF network protocols, but they appear in the
book (Chapter 17) and carry their own exposure. {ref}`Table I.13 <tbl-appi-storage>` lists them in the same six columns.

```{table} Table I.13: Storage interface protocols
:name: tbl-appi-storage

| Protocol (full form) | RFC / standard (year) | Port(s) | Usage | Common attacks | Key defenses |
|------------|---------|-----|------------|------------|------------|
| iSCSI (Internet Small Computer Systems Interface) | RFC 7143 (2014; orig 3720, 2004) | 3260 TCP | Block storage over IP networks | Cleartext data, weak CHAP, network exposure | CHAP with IPsec, isolated storage VLAN |
| NVMe / NVMe-oF (Non-Volatile Memory Express over Fabrics) | NVM Express specification | 4420 (NVMe/TCP) | High-performance flash storage and fabrics | Fabric exposure, weak access control | Isolated fabric, DH-HMAC-CHAP, TLS |
| SATA / SAS (Serial ATA / Serial Attached SCSI) | SATA-IO / INCITS T10 | n/a (local bus) | Local drive attachment | Physical access, no transport security | Full-disk encryption, physical security |
```

## I.13 How to Use This Reference

For defenders, the recurring pattern across this table is unmistakable: protocols designed before security was
a first-class concern (Telnet, FTP, SNMPv1, WEP, the ICS protocols, and the plaintext mail protocols) send
credentials and data in the clear and trust whatever they receive, while their modern replacements (SSH,
SFTP/FTPS, SNMPv3, WPA3, DNS over TLS, and the TLS-protected mail ports) add encryption and authentication.
The single most effective control list, applied across nearly every row above, is to encrypt the channel
(TLS, SSH, IPsec, or DTLS), authenticate both ends, segment management and operational protocols away from
general traffic, filter or disable services that are not needed, and keep implementations patched. Where a
protocol cannot be secured in place (Telnet, SMBv1, PPTP, WEP), the correct defense is replacement, not
mitigation.
