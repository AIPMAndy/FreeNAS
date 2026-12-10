"""Compare every generated public file with actual HTTPS bytes; no claim on failure."""
import hashlib
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen, Request
import time

root = Path("dist")
base = "https://aipmandy.github.io/FreeNAS/"
files = [(p.relative_to(root).as_posix(), p) for p in root.rglob("*") if p.is_file() and p.name != ".nojekyll"]
files.append(("", root / "index.html"))
for relative, source in sorted(files):
    expected = hashlib.sha256(source.read_bytes()).hexdigest()
    for attempt in range(6):
        try:
            with urlopen(Request(base + quote(relative, safe="/"), headers={"Cache-Control": "no-cache", "User-Agent": "FreeNAS-public-gate"}), timeout=20) as res:
                actual = hashlib.sha256(res.read()).hexdigest()
                assert res.status == 200 and actual == expected, (relative, res.status, actual, expected)
            break
        except Exception:
            if attempt == 5:
                raise
            time.sleep(5)
    print("PASS HTTP 200 SHA-256", relative or "/", expected)
