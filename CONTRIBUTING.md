# Contributing to Security Toolkit

Thank you for your interest in contributing! This guide explains how to get
started and what standards we follow.

---

## Getting Started

```bash
git clone https://github.com/yourusername/security-toolkit.git
cd security-toolkit
python toolkit.py --help      # verify it works
python -m unittest discover tests/ -v   # run the test suite
```

No pip installs required — the toolkit is pure Python standard library.

---

## Project Structure

```
security_toolkit/
├── toolkit.py              ← CLI entry point — add new subcommands here
├── modules/
│   ├── port_scanner.py     ← Add scan features here
│   ├── hash_generator.py   ← Add algorithms here
│   ├── password_checker.py ← Add checks/wordlists here
│   └── whois_lookup.py     ← Add TLDs / parsing here
└── tests/
    ├── test_port_scanner.py
    ├── test_hash_generator.py
    ├── test_password_checker.py
    └── test_whois_lookup.py
```

---

## How to Add a New Feature

### Adding a new hash algorithm

1. Import the algorithm in `modules/hash_generator.py`
2. Add it to the `ALGORITHMS` dict
3. Add a security note to `SECURITY_NOTES`
4. Add it to the argparse `choices` list in `toolkit.py`
5. Write tests in `tests/test_hash_generator.py`

### Adding a new password check

1. Add the regex/logic to `PasswordChecker._checks()` in `modules/password_checker.py`
2. Register the label in the `items` list inside `PasswordChecker.analyse()`
3. Add a recommendation string in the `recs` block
4. Write a test in `tests/test_password_checker.py`

### Adding a new CLI tool (module)

1. Create `modules/your_tool.py` with a class following the same pattern
2. Add a subparser in `toolkit.py`'s `build_parser()` function
3. Dispatch to it in `main()`
4. Create `tests/test_your_tool.py`

---

## Code Style

- Follow PEP 8
- Use type hints where they improve clarity
- Keep module classes self-contained (no cross-module imports)
- Colour constants belong at the top of each module (`C_GREEN`, `C_RESET`, …)
- Every public method should have a one-line docstring
- No external dependencies — standard library only

---

## Testing

All tests use Python's built-in `unittest` — no pytest required.

```bash
# Run all tests
python -m unittest discover tests/ -v

# Run one test file
python -m unittest tests.test_hash_generator -v

# Run a single test
python -m unittest tests.test_password_checker.TestPasswordChecker.test_strong_score_above_80
```

Every PR must:
- Pass all existing tests
- Include tests for any new behaviour
- Not reduce total test count

---

## Pull Request Process

1. Fork the repository
2. Create a branch: `git checkout -b feature/my-new-feature`
3. Make your changes and add tests
4. Run `python -m unittest discover tests/ -v` — all must pass
5. Commit with a clear message: `git commit -m "feat: add UDP scan support"`
6. Push and open a PR against `main`

### Commit message format

```
type: short description (max 72 chars)

Optional longer explanation.
```

Types: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`

---

## Reporting Issues

Please include:
- Python version (`python --version`)
- Operating system
- Full command you ran
- Full error output

---

## Security Issues

Do **not** open a public issue for security vulnerabilities.  
Email the maintainer directly or use GitHub's private vulnerability reporting.

---

## Code of Conduct

Be respectful, constructive, and inclusive. This project is for educational
purposes — contributions that enable clearly malicious use will be declined.
