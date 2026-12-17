import os
import sys
import time
import random
import getpass
import requests
import urllib3

FORUM_URL = "https://forums.jtechforums.org"
INTERVAL = 30
TIMEZONE = "Asia/Jerusalem"
SECOND_FACTOR_METHOD = "1"
REQUEST_TIMEOUT = 20
JITTER_SECONDS = 5
RELOGIN_AFTER_FAILURES = 3
VERIFY_TLS = os.getenv("FORUM_VERIFY_TLS", "0") == "1"

if not VERIFY_TLS:
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def get_credentials() -> tuple[str, str]:
    env_user = os.getenv("FORUM_USERNAME")
    env_pass = os.getenv("FORUM_PASSWORD")

    username = env_user if env_user else input("Username: ").strip()
    password = env_pass if env_pass else getpass.getpass("Password: ")

    if not username or not password:
        raise ValueError("Username/password are required")

    return username, password


def build_session() -> requests.Session:
    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept-Encoding": "gzip, deflate",
            "Accept": "application/json",
        }
    )
    return session


def get_csrf_token(session: requests.Session) -> str:
    print("🔑 Getting CSRF token...")
    response = session.get(
        f"{FORUM_URL}/session/csrf",
        verify=VERIFY_TLS,
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()

    data = response.json()
    token = data.get("csrf")
    if not token:
        raise RuntimeError("CSRF token missing in response")

    print("✅ Got CSRF token")
    return token


def login(session: requests.Session, username: str, password: str, csrf_token: str) -> None:
    print("🔐 Logging in...")
    session.headers.update({"X-CSRF-Token": csrf_token})

    response = session.post(
        f"{FORUM_URL}/session",
        data={
            "login": username,
            "password": password,
            "second_factor_method": SECOND_FACTOR_METHOD,
            "timezone": TIMEZONE,
        },
        verify=VERIFY_TLS,
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()

    payload = response.json()
    if "error" in payload:
        raise RuntimeError(f"Login failed: {payload['error']}")

    user_name = payload.get("user", {}).get("username", username)
    print(f"✅ Logged in as {user_name}!")


def keep_alive(session: requests.Session, relogin) -> None:
    print("👻 Session keeper active. Press CTRL+C to stop.")
    failures = 0

    while True:
        try:
            session.get(
                FORUM_URL,
                verify=VERIFY_TLS,
                timeout=REQUEST_TIMEOUT,
            ).raise_for_status()
            failures = 0
            print(f"[{time.strftime('%H:%M:%S')}] Ping sent ✓")
        except requests.RequestException as exc:
            # a dropped connection or a busy server shouldn't end the session:
            # try again next round, and sign in again if it keeps failing
            failures += 1
            print(f"[{time.strftime('%H:%M:%S')}] Ping failed ({failures} in a row): {exc}")
            if failures % RELOGIN_AFTER_FAILURES == 0:
                try:
                    relogin()
                except (requests.RequestException, RuntimeError, ValueError) as login_exc:
                    print(f"   Signing in again didn't work yet: {login_exc}")

        sleep_for = max(1, INTERVAL + random.randint(-JITTER_SECONDS, JITTER_SECONDS))
        time.sleep(sleep_for)


def use_safe_output() -> None:
    # On Windows, output sent to a file or a pipe uses the system code page,
    # which can't encode the emoji in the messages and would crash the
    # program. Write UTF-8 there instead.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure") and not stream.isatty():
            stream.reconfigure(encoding="utf-8", errors="replace")


def main() -> None:
    if not VERIFY_TLS:
        print("⚠️ TLS certificate validation is OFF (compatibility mode).")
        print("   To enable strict TLS, set environment variable: FORUM_VERIFY_TLS=1")

    username, password = get_credentials()
    session = build_session()
    def sign_in() -> None:
        login(session, username, password, get_csrf_token(session))

    sign_in()
    keep_alive(session, sign_in)


if __name__ == "__main__":
    use_safe_output()
    try:
        main()
    except KeyboardInterrupt:
        print("\n🛑 Session keeper stopped")
    except Exception as exc:
        print(f"❌ Error: {exc}")
        sys.exit(1)
