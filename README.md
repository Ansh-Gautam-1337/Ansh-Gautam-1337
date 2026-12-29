<!--
  ┌──────────────────────────────────────────────────────────────┐
  │  You opened the raw source. Most visitors just scroll.       │
  │  That instinct is exactly why we should talk.                │
  │                                                              │
  │  There are 3 flags hidden in this profile.                   │
  │                                                              │
  │  FLAG 1/3 :: flag{s0urc3_r34d3rs_g3t_th3_g00d_stuff}         │
  │                                                              │
  │  Two more. Start with what's classified.                     │
  └──────────────────────────────────────────────────────────────┘
-->

<div align="center">

<img src="./assets/terminal.svg" width="100%" alt="booting ghost protocol..." />

<a href="https://www.linkedin.com/in/ansh-gautam10110/">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=20&duration=3200&pause=900&color=00FF41&center=true&vCenter=true&width=720&height=44&lines=Initializing+ghost+protocol...;Offensive+Security+%E2%80%A2+VAPT+%E2%80%A2+WAPT+%E2%80%A2+IoT;Every+function+speaks.+Every+flaw+whispers.;I+find+the+door+you+forgot+you+left+open.;Identity%3A+%5BREDACTED%5D" alt="Every function speaks. Every flaw whispers." />
</a>

<br/>

<img src="https://img.shields.io/badge/STATUS-GHOSTED-00ff41?style=for-the-badge&labelColor=0a0f0d" alt="status: ghosted" />
<img src="https://img.shields.io/badge/OPSEC-PARANOID-ff3355?style=for-the-badge&labelColor=0a0f0d" alt="opsec: paranoid" />
<img src="https://img.shields.io/badge/LOCATION-127.0.0.1-00d9ff?style=for-the-badge&labelColor=0a0f0d" alt="location: 127.0.0.1" />
<img src="https://img.shields.io/badge/TRUST-ZERO-ffb000?style=for-the-badge&labelColor=0a0f0d" alt="trust: zero" />
<img src="https://komarev.com/ghpvc/?username=ansh-gautam-1337&label=INTRUSIONS%20DETECTED&color=00ff41&style=for-the-badge" alt="intrusions detected" />

<!--UPLINK:START-->
<p align="center"><code>⟨ last seen 2026-12-29 07:17 UTC · exit node 203.0.113.211 (Singapore, SG) · 7 hops · honeypot detected · rerouting ⟩</code></p>
<!--UPLINK:END-->

</div>

<br/>

## `0x01` › whoami

```yaml
# ── dossier.yml ─────────────────────────────── clearance: TOP SECRET ──
name       : Ansh Gautam
codename   : ghost
handle     : ansh-gautam-1337
uid        : 1337
role       : Security Researcher // Penetration Tester (VAPT · WAPT)
location   : 127.0.0.1            # there's no place like home
real_ip    : ███.███.███.███      # nice try
timezone   : UTC±??               # good luck
languages  : [ python, c, bash, english, sarcasm ]
philosophy : "Every function speaks. Every flaw whispers a warning."
motto      : "The exploit you can't see. The consequence you can't undo."
```

> **Fun fact:** I view tech through a different lens, where every function speaks and every flaw whispers a warning.

## `0x02` › attack surface

<sub>Everything you can ask me about, presented the only honest way: as an exposed service.</sub>

```text
┌──(ghost㉿ansh)-[~]
└─$ sudo nmap -sS -sU -sV -O --reason ansh-gautam-1337

Starting Nmap 7.95 ( https://nmap.org ) at 2026-12-24 03:13 UTC
Nmap scan report for ansh-gautam-1337 (127.0.0.1)
Host is up, received user-set (0.00013s latency).
Not shown: 65523 filtered tcp ports (no-response)

PORT      STATE  SERVICE        VERSION
22/tcp    open   ssh/linux      Bash · Linux internals · hardening · privesc
25/tcp    open   smtp/soc-eng   Social engineering · pretexting · phishing simulation
53/udp    open   dns            Recon · zone transfers · subdomain takeover · DNSSEC
80/tcp    open   http/wapt      Web app pentesting · OWASP Top 10 · Burp Suite
443/tcp   open   https/vapt     Vulnerability assessment · exploitation · reporting
1883/tcp  open   mqtt/iot       IoT · Arduino · firmware · hardware attack surface
2375/tcp  open   docker/cloud   Docker · AWS · Azure · GCP · Nginx
3306/tcp  open   mysql/db       MySQL · MariaDB · MongoDB · Firebase · SQLi
5000/tcp  open   ml/ai          PyTorch · TensorFlow · scikit-learn · OpenCV · Pandas
8080/tcp  open   http/wp        WordPress development · hardening · plugin audits
8443/tcp  open   llm/prompt     Prompt engineering · prompt injection · AI red teaming
9050/tcp  open   tor/opsec      Operational security · anonymity · compartmentalization
31337/tcp open   elite          [ filtered by owner ]

OS details: Linux 6.x (hardened), Homo sapiens (unpatchable)
Service Info: Host: ghost; Mood: curious; Caffeine: critical

Nmap done: 1 IP address (1 host up) scanned in 13.37 seconds
```

## `0x03` › running processes

```text
┌──(ghost㉿ansh)-[~]
└─$ ps aux --sort=-%cpu | grep ghost
USER       PID  %CPU  %MEM  STAT  COMMAND
ghost     1337  98.7  31.4  R     ./hunt   --scope=web-apps --owasp-top-10 --business-logic
ghost     2049  76.2  18.0  R     ./recon  --dns --subdomains --osint --passive
ghost     4444  64.5  22.6  S     ./pwn    --iot --firmware --mqtt --uart
ghost     5000  59.3  27.1  S     ./inject --target=llm --prompt-injection --jailbreaks
ghost     8080  41.0  12.8  S     ./wp     --build --harden --then-break-it
ghost    31337  33.3   9.9  S     ./stream --channel=youtube/@cyphershield
ghost    65534   0.0   0.1  Z     [sleep] <defunct>
```

## `0x04` › arsenal

| `~/arsenal/` | loaded modules |
|:--|:--|
| `offense/` | <img src="https://skillicons.dev/icons?i=kali,linux,bash,py,c&theme=dark" height="42" alt="kali linux bash python c" /> <br/> <img src="https://img.shields.io/badge/Burp_Suite-0a0f0d?style=flat-square&logo=burpsuite&logoColor=ff6633" alt="burp suite" /> <img src="https://img.shields.io/badge/Nmap-0a0f0d?style=flat-square" alt="nmap" /> <img src="https://img.shields.io/badge/Metasploit-0a0f0d?style=flat-square&logo=metasploit&logoColor=2596cd" alt="metasploit" /> <img src="https://img.shields.io/badge/Wireshark-0a0f0d?style=flat-square&logo=wireshark&logoColor=1679a7" alt="wireshark" /> <img src="https://img.shields.io/badge/Tor-0a0f0d?style=flat-square&logo=torproject&logoColor=7d4698" alt="tor" /> <img src="https://img.shields.io/badge/OWASP-0a0f0d?style=flat-square&logo=owasp&logoColor=ffffff" alt="owasp" /> |
| `cloud/` | <img src="https://skillicons.dev/icons?i=aws,azure,gcp,docker,nginx,firebase,git&theme=dark" height="42" alt="aws azure gcp docker nginx firebase git" /> |
| `data/` | <img src="https://skillicons.dev/icons?i=mysql,mongodb&theme=dark" height="42" alt="mysql mongodb" /> <img src="https://www.vectorlogo.zone/logos/mariadb/mariadb-icon.svg" height="42" alt="mariadb" /> <img src="https://www.vectorlogo.zone/logos/apache_hadoop/apache_hadoop-icon.svg" height="42" alt="hadoop" /> |
| `ai/` | <img src="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn,opencv&theme=dark" height="42" alt="pytorch tensorflow scikit-learn opencv" /> <img src="https://raw.githubusercontent.com/devicons/devicon/2ae2a900d2f041da66e950e4d48052658d850630/icons/pandas/pandas-original.svg" height="42" alt="pandas" /> |
| `hardware/` | <img src="https://skillicons.dev/icons?i=arduino,androidstudio&theme=dark" height="42" alt="arduino android" /> |
| `web/` | <img src="https://skillicons.dev/icons?i=html,css,wordpress,ps&theme=dark" height="42" alt="html css wordpress photoshop" /> |

## `0x05` › opsec policy

```diff
# ~/.opsec/policy.conf  :: rules I live by

+ ALLOW   reconnaissance before exploitation
+ ALLOW   least privilege, everywhere, always
+ ALLOW   written authorization before every single engagement
+ ALLOW   reading the source  (yes, including this README)
+ ALLOW   coffee  >  sleep

- DENY    default credentials
- DENY    password reuse
- DENY    clicking the link in that "URGENT: verify your account" email
- DENY    leaving logs behind
- DENY    trusting user input  (that includes yours)
```

## `0x06` › telemetry

<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=ansh-gautam-1337&show_icons=true&rank_icon=percentile&bg_color=0a0f0d&title_color=00ff41&text_color=c9d1d9&icon_color=00ff41&ring_color=00ff41&border_color=1f6f3a&custom_title=%2Fproc%2Fghost%2Fstats" alt="github stats" />
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=ansh-gautam-1337&layout=compact&langs_count=8&bg_color=0a0f0d&title_color=00ff41&text_color=c9d1d9&border_color=1f6f3a&custom_title=Payload%20languages" alt="top languages" />

<img src="https://streak-stats.demolab.com?user=ansh-gautam-1337&background=0a0f0d&border=1f6f3a&stroke=1f6f3a&ring=00ff41&fire=ff3355&currStreakNum=00ff41&sideNums=ffffff&currStreakLabel=00ff41&sideLabels=c9d1d9&dates=5c6b63" alt="uptime streak" />

</div>

## `0x07` › ./worm --target=contribution-graph

<div align="center">
  <img width="100%" src="https://raw.githubusercontent.com/Ansh-Gautam-1337/Ansh-Gautam-1337/output/worm.svg" alt="worm propagating through the contribution graph" />
</div>

## `0x08` › classified

<details>
<summary><b>⚠️ RESTRICTED: clearance required. Click to decrypt.</b></summary>
<br/>

**▸ rules of engagement**

```text
[1] Every engagement is authorized, scoped and in writing. No exceptions.
[2] I break systems so that people with worse intentions can't.
[3] Findings go to the owner first. Always. That's responsible disclosure.
[4] Curiosity is not a crime. Unauthorized access is. Know the difference.
```

**▸ capture the flag: this profile hides 3 flags**

| # | hint |
|:-:|:--|
| `1` | Readers see the page. Hackers see the source. |
| `2` | Locked below with two locks. One is Caesar with a shift of 13. The other was never a lock at all. |
| `3` | The terminal at the top remembers more than it shows. |

```text
c3ludHtvNGYzNjRfMWZfYTBnXzNhcGVsY2cxMGF9
```

Found all three? Send them to me on [LinkedIn](https://www.linkedin.com/in/ansh-gautam10110/). The first solvers get their handle engraved below.

| rank | handle | status |
|:-:|:--|:--|
| `0x01` | *awaiting a worthy opponent* | 🔒 |
| `0x02` | *awaiting a worthy opponent* | 🔒 |
| `0x03` | *awaiting a worthy opponent* | 🔒 |

**▸ encrypted contact**

```bash
echo "Z2F1dGFtYW5zaDkzNTRAZ21haWwuY29t" | base64 -d
```

<sub>If you can't run that, we were never going to work together anyway.</sub>

</details>

## `0x09` › establish connection

<div align="center">

<a href="https://www.linkedin.com/in/ansh-gautam10110/"><img src="https://img.shields.io/badge/LinkedIn-SECURE_CHANNEL-00ff41?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iIzAwZmY0MSIgZD0iTTQuOTggMy41YTIuNSAyLjUgMCAxIDEgMCA1IDIuNSAyLjUgMCAwIDEgMC01ek0zIDkuNzVoNHYxMUgzek05LjUgOS43NWgzLjh2MS42aC4wNWMuNTMtMSAxLjgzLTIuMDUgMy43Ny0yLjA1IDQuMDMgMCA0Ljc4IDIuNjUgNC43OCA2LjF2NS4zNWgtNHYtNC43NGMwLTEuMTMtLjAyLTIuNTktMS41OC0yLjU5LTEuNTggMC0xLjgyIDEuMjQtMS44MiAyLjV2NC44M2gtNHoiLz48L3N2Zz4%3D&labelColor=0a0f0d" alt="LinkedIn" /></a>
<a href="https://instagram.com/anshgautam60"><img src="https://img.shields.io/badge/Instagram-SURVEILLANCE_FEED-ff3355?style=for-the-badge&logo=instagram&logoColor=ff3355&labelColor=0a0f0d" alt="Instagram" /></a>
<a href="https://www.youtube.com/@cyphershield8344"><img src="https://img.shields.io/badge/YouTube-CYPHERSHIELD_BROADCASTS-ffb000?style=for-the-badge&logo=youtube&logoColor=ffb000&labelColor=0a0f0d" alt="YouTube: CypherShield" /></a>

<br/><br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=14&duration=2400&pause=1200&color=5C6B63&center=true&vCenter=true&width=520&height=30&lines=%5B+session+terminated+%5D;%5B+logs+shredded+%C2%B7+traces+wiped+%5D;%5B+you+were+never+here.+%5D" alt="[ you were never here. ]" />

</div>

<!-- EOF. Close the tab. Clear your history. Or just hit follow. -->
