"""Check the pinned Google account hosts offline. Use --write after reviewing a new list."""
from pathlib import Path
import re
import sys

directory = Path(__file__).resolve().parents[1] / "google-signin"
hosts = (directory / "account-hosts.txt").read_text().splitlines()
if (hosts != sorted(set(hosts)) or
        not {"accounts.google.com:443", "accounts.google.ee:443", "accounts.google.co.uk:443", "accounts.google.com.au:443"} <= set(hosts)
        or any(not re.fullmatch(r"accounts\.google\.(?:[a-z]{2,3}\.)?[a-z]{2,3}:443", h) for h in hosts)):
    sys.exit("Invalid or incomplete Google Accounts host list")
path = directory / "google-signin.yaml"
text = path.read_text()
begin = text.index("        allow:\n") + len("        allow:\n")
end = text.index("          - www.gstatic.com:443", begin)
expected = "".join(f"          - {h}\n" for h in hosts)
if sys.argv[1:] == ["--write"]:
    path.write_text(text[:begin] + expected + text[end:])
elif text[begin:end] != expected:
    sys.exit("Google sign-in policy differs from account-hosts.txt")
print(f"{len(hosts)} exact Google Accounts hosts")
