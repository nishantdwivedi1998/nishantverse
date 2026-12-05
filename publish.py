"""Publish only public website files to a new deed.page site. Never print tokens."""
import json, os, tarfile, io, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).parent
SLUG = "nishantverse-24d71d27"
PRIVATE = Path("/home/box/.config/nishant-website/hosting.json")
SHARED_TOKEN = Path("/home/box/.config/deed-page/token")
PREVIOUS_TOKEN_SOURCES = [
    Path("/home/box/.config/prerna-diwali/hosting.json"),
    SHARED_TOKEN,
]

INCLUDE_SUFFIXES = {".html", ".css", ".js", ".svg", ".txt", ".xml", ".ico", ".woff2", ".png", ".jpg", ".webp", ".json"}
EXCLUDE_NAMES = {"build.py", "publish.py", "deployment-public.json", "content_images.json", "README.md"}
EXCLUDE_DIRS = {"content", "source-images", "__pycache__"}  # editing sources, not part of the website


def public_files():
    files = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if rel.parts[0] in EXCLUDE_DIRS:
            continue
        if path.name in EXCLUDE_NAMES or path.suffix == ".py":
            continue
        if path.suffix.lower() in INCLUDE_SUFFIXES or path.name in {"robots.txt", "sitemap.txt"}:
            files.append(path)
    if not any(p.name == "index.html" for p in files):
        raise SystemExit("index.html missing")
    return sorted(files, key=lambda p: str(p.relative_to(ROOT)))


def load_existing_token():
    env = os.environ.get("DEEDPAGE_TOKEN", "").strip()
    if env:
        return env
    for src in PREVIOUS_TOKEN_SOURCES:
        if not src.is_file():
            continue
        if src.name == "token":
            value = src.read_text(encoding="utf-8").strip()
            if value:
                return value
            continue
        try:
            data = json.loads(src.read_text(encoding="utf-8"))
        except Exception:
            continue
        value = str(data.get("token") or "").strip()
        if value:
            return value
    return ""


def save_token(token: str):
    if not token:
        return
    SHARED_TOKEN.parent.mkdir(parents=True, exist_ok=True)
    os.chmod(SHARED_TOKEN.parent, 0o700)
    fd = os.open(SHARED_TOKEN, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(token)


def public_view(result: dict) -> dict:
    out = {k: result.get(k) for k in ["ok", "url", "slug", "version", "permanent", "expires_at", "bytes", "files", "plan"]}
    badge = result.get("badge") or {}
    out["badge_shown"] = badge.get("shown")
    out["listed"] = (result.get("listing") or {}).get("listed")
    return out


def main():
    files = public_files()
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tar:
        for file in files:
            tar.add(file, arcname=str(file.relative_to(ROOT)), recursive=False)
    body = buf.getvalue()
    if len(body) >= 4_000_000:
        raise SystemExit(f"Archive too large: {len(body)} bytes")

    token = load_existing_token()
    headers = {"Content-Type": "application/gzip", "X-Client": "Grok Bot"}
    if token:
        headers["Authorization"] = "Bearer " + token

    request = urllib.request.Request(
        "https://deed.page/v1/sites?slug=" + SLUG,
        data=body,
        method="PUT",
        headers=headers,
    )
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            result = json.load(response)
            status = response.status
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        # never print raw body if it could include a token; keep it short and redacted
        redacted = detail.replace(token, "[token]") if token else detail
        for key in ("deed_tok_", "Bearer "):
            if key in redacted and len(redacted) > 400:
                redacted = redacted[:400] + "…"
        raise SystemExit(f"Publish failed: HTTP {exc.code}: {redacted}") from None

    if not result.get("ok"):
        raise SystemExit("Publish response was not ok")
    expected = f"https://{SLUG}.deed.page/"
    if result.get("url") != expected:
        raise SystemExit(f"Unexpected URL in response: {result.get('url')!r}")

    new_token = str(result.get("token") or token or "").strip()
    save_token(new_token)

    PRIVATE.parent.mkdir(parents=True, exist_ok=True)
    os.chmod(PRIVATE.parent, 0o700)
    stored = dict(result)
    if new_token:
        stored["token"] = new_token
    fd = os.open(PRIVATE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(stored, f)
    os.chmod(PRIVATE, 0o600)

    public = public_view(result)
    public["archive_bytes"] = len(body)
    public["packed_files"] = [str(p.relative_to(ROOT)) for p in files]
    public["http_status"] = status
    (ROOT / "deployment-public.json").write_text(json.dumps(public, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(public, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
