# Forum Session Keeper (Python)

Small Python utility that logs into a Discourse-style forum and keeps a valid authenticated session alive using periodic requests.

## Why this project

This project demonstrates how a short automation script can maintain login state by reusing cookies, CSRF token flow, and timed keep-alive requests.

## Features

- Session-based login flow
- CSRF token retrieval before authentication
- Stable request headers for compatibility
- Keep-alive loop with random jitter
- Optional strict TLS verification
- No hardcoded credentials required

## Requirements

- Python 3.10+
- `requests`
- `urllib3`

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Set environment variables (recommended):

```bash
set FORUM_USERNAME=your_username
set FORUM_PASSWORD=your_password
set FORUM_VERIFY_TLS=0
```

Then run:

```bash
python main.py
```

## Security Notes

- Use this script only on systems and accounts you own or are explicitly authorized to test.
- Default TLS mode is compatibility-first (`FORUM_VERIFY_TLS=0`) to match environments with certificate issues.
- For stronger security, set `FORUM_VERIFY_TLS=1`.

## Disclaimer

This repository is for education, automation, and authorized testing only. Do not use it for abuse, disruption, or unauthorized access.

## License

MIT (see LICENSE file)
