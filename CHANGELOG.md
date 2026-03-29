# Changelog

All notable changes to Security Toolkit will be documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
Versions follow [Semantic Versioning](https://semver.org/).

---

## [1.0.0] — 2026-03-28

### Added
- **Port Scanner** — multi-threaded TCP connect scan with `ThreadPoolExecutor`
  - Service fingerprinting for 23 well-known ports
  - HTTP/S banner grabbing
  - `--common` flag for quick 23-port scan
  - Configurable `--timeout` and `--threads`
  - File export with `-o`

- **Hash Generator** — cryptographic hashing for strings and files
  - Algorithms: MD5, SHA-1, SHA-256, SHA-512, SHA3-256, BLAKE2b
  - Streaming file hashing (handles files of any size)
  - Per-algorithm security advisory (BROKEN / WEAK / SECURE)
  - `--all` flag to compute every algorithm at once
  - File export with `-o`

- **Password Strength Checker** — entropy-based password analysis
  - 10-point check rubric
  - Shannon entropy calculation with charset sizing
  - Brute-force time estimates (online, offline slow, GPU)
  - Common-password blacklist (top 30)
  - Strong-password generator (`--suggest`) via `secrets` module
  - Masked password display
  - File export with `-o`

- **WHOIS Lookup** — raw TCP WHOIS client (no API key needed)
  - IANA referral following for accurate TLD routing
  - Structured field extraction (Registrar, Created, Expires, NS, DNSSEC, Status)
  - DNS resolution alongside WHOIS
  - Supports 30+ TLDs
  - File export with `-o`

- ASCII banner on startup (suppress with `--no-banner`)
- 60 unit tests across all four modules (pure `unittest`)
- GitHub Actions CI matrix (Python 3.8 / 3.10 / 3.12, Ubuntu / macOS / Windows)
- Full README with architecture diagram, setup steps, usage examples, security impact
- MIT License

---

## [Unreleased]

### Planned
- UDP port scanning mode
- SSL/TLS certificate inspector
- DNS enumeration (A, MX, TXT, NS records)
- Subdomain enumeration from wordlist
- CVE lookup for discovered services
- JSON output format (`--json`)
- Verbose / quiet mode flags
- IPv6 support in port scanner
- Extended common-password wordlist (rockyou top-1000)
