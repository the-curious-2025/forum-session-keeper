# Forum Session Keeper (Python)

[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success.svg)](#)

A compact Python tool that logs in to a Discourse-style forum and keeps an authenticated session alive with periodic keep-alive requests.

## Overview

This project demonstrates how a small script can maintain login state by reusing:

- session cookies
- CSRF token flow
- timed keep-alive requests

## Features

- CSRF token retrieval before authentication
- Session-based login flow
- Stable request headers for compatibility
- Keep-alive loop with random jitter
- Rides out network errors, and signs in again after three failed pings in a row
- Optional strict TLS verification
- Credentials via environment variables or prompt (no hardcoded secrets)

## Requirements

- Python 3.10+
- `requests`
- `urllib3`

## Quick Start

```bash
pip install -r requirements.txt
```

Windows (PowerShell):

```powershell
$env:FORUM_USERNAME="your_username"
$env:FORUM_PASSWORD="your_password"
$env:FORUM_VERIFY_TLS="0"
python main.py
```

Windows (CMD):

```bat
set FORUM_USERNAME=your_username
set FORUM_PASSWORD=your_password
set FORUM_VERIFY_TLS=0
python main.py
```

## Configuration

- `FORUM_USERNAME`: account username
- `FORUM_PASSWORD`: account password
- `FORUM_VERIFY_TLS`: `0` (compatibility mode) or `1` (strict TLS)

## Security Notes

- Use only on systems/accounts you own or are explicitly authorized to test.
- Default TLS mode is compatibility-first (`FORUM_VERIFY_TLS=0`) for environments with certificate-chain issues.
- For stronger transport security, use `FORUM_VERIFY_TLS=1`.

## Disclaimer

This repository is for education, automation, and authorized testing only. Do not use it for abuse, disruption, or unauthorized access.

## License

MIT — see [LICENSE](LICENSE).
