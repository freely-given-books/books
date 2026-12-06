"""A books release's downloads, covers and pages into the R2 bucket the files Worker serves.

    python upload.py RELEASE_DIR [--prune] [--dry-run]          # CI: R2's S3 API (boto3)
    python upload.py RELEASE_DIR --via-worker URL [--dry-run]   # the editor: the Worker
    python upload.py RELEASE_DIR --prune-only [--dry-run]       # CI: prune, no uploads
    python upload.py RELEASE_DIR --check URL                    # anyone: read back, compare

RELEASE_DIR holds the release's catalog.json and its .pdf, .epub, .png, .webp
and .html files (dist/release/<tag>/, or gh release download TAG -p catalog.json
-p '*.pdf' -p '*.epub' -p '*.png' -p '*.webp' -p '*.html'; the covers are the
site's images, linked here by their names). Each download goes up under its
release name (the-book-v3.pdf), once: a name never changes its bytes, so one
already in the bucket is left alone. The reader, compare and parallel pages
(.html) are rebuilt with the tools, so they go up by their bytes'
sha256 (web/<sha256>/the-book-v3-compare.html), where the site's build fetches
them. Each print book also gets its print-ready zip (interior and cover, as a
printer takes them: the-book-v3-print-ready.zip), made here, with fixed dates
so the same files make the same zip. Every object carries its sha256 in its
metadata (x-amz-meta-sha256; the Worker shows it as x-sha256).

The bucket keeps each edition's current version and the one before it
(the editor, 2026-11-23). --prune deletes older ones; without it they are
only listed. A book no longer in the catalog is never touched. --prune-only
prunes without sending anything, and needs only catalog.json in RELEASE_DIR.
Pages under web/ are not pruned.

Two ways in:

- The S3 API (the default; .github/workflows/r2-files.yml): R2_ACCOUNT_ID,
  R2_BUCKET, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY from the environment (the
  books repository's secrets and variables). Needs boto3. Lists, sends, prunes.
- The Worker (--via-worker URL, the editor's machine after ./release): Python's
  own urllib, no R2 keys. For each file a HEAD, then, when it is not there, a
  create-only PUT (8 at a time, retried with backoff) with the token in
  FGB_FILES_TOKEN. The Worker never overwrites or deletes: a name already there
  with other bytes is a 409, reported, and the run fails. No pruning this way.

--check URL fetches every file the catalog lists (and the print-ready zips are
not in it, so not those) through the Worker, hashes it, and lists each one
missing or with other bytes than the catalog says; exit 1 if there are any.
Read-only, no token.

The token, set up once by the owner: make a long random value (for example
`python -c "import secrets; print(secrets.token_urlsafe(32))"`), store it in the
Worker with `npx wrangler@4.20.0 secret put UPLOAD_TOKEN` (in cloudflare/files/),
and give the same value to the editor's machine as FGB_FILES_TOKEN (in the
shell's environment, not in the repository). Until it is set the Worker refuses
every PUT (401).
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

TYPES = {".pdf": "application/pdf", ".epub": "application/epub+zip", ".zip": "application/zip",
         ".png": "image/png", ".webp": "image/webp", ".html": "text/html; charset=utf-8"}
# the covers go up too (front PNGs, the wrap's WebPs): the site links them here; and the
# pages (HTML), which the site's build fetches by their sha256
FILES = (".pdf", ".epub", ".png", ".webp", ".html")
CACHE = "public, max-age=31536000, immutable"
COVER = re.compile(r"^(.+?-v\d+(?:\.\d+)?)-cover(.*)\.pdf$")
VERSION = r"v(\d+)(?:\.(\d+))?"
THREADS = 8
TRIES = 5
AGENT = "fgb-upload/1"


def downloads(cat):
    """{edition key: [release names]} of what goes to the bucket, the zips
    included; an edition key is (folder, modern?)."""
    out = {}
    for e in cat["books"]:
        names = [f["name"] for f in e["files"] if Path(f["name"]).suffix in FILES]
        for n in list(names):
            m = COVER.match(n)
            if m and f"{m.group(1)}{m.group(2)}.pdf" in names:
                names.append(f"{m.group(1)}{m.group(2)}-print-ready.zip")
        key = (e["folder"], e.get("edition") == "modern")
        out.setdefault(key, []).extend(names)
    return out


def shas(cat):
    """{release name: sha256} as the catalog has them (not the zips)."""
    return {f["name"]: f["sha256"] for e in cat["books"] for f in e["files"]}


def key_of(name, sha):
    """The bucket key of a release file: its name, or a page's web/<sha256>/<name>."""
    return f"web/{sha}/{name}" if name.endswith(".html") else name


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def print_ready(rel, name):
    """Make the-book-v3-print-ready.zip from the-book-v3.pdf and
    the-book-v3-cover.pdf in rel: stored, not compressed, with fixed dates,
    so the same files make the same zip."""
    stem = name[:-len("-print-ready.zip")]
    m = re.match(rf"^(.+?-{VERSION})(.*)$", stem)
    cover = f"{m.group(1)}-cover{m.group(4)}.pdf"
    path = rel / name
    with zipfile.ZipFile(path, "w", zipfile.ZIP_STORED) as z:
        for f in (f"{stem}.pdf", cover):
            info = zipfile.ZipInfo(f, date_time=(1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            z.writestr(info, (rel / f).read_bytes())
    return path


def version_of(name, folder, modern):
    """(major, minor) of a release name of that edition, or None."""
    if ("-modern" in name) != modern:
        return None
    m = re.match(rf"^{re.escape(folder)}-{VERSION}[-.]", name)
    return (int(m.group(1)), int(m.group(2) or 0)) if m else None


def to_prune(keys, editions):
    """The bucket keys older than each edition's version before the current."""
    old = []
    keys = {k for k in keys if not k.startswith("archive/")}  # archive.py's: never pruned
    for (folder, modern), names in editions.items():
        current = {version_of(n, folder, modern) for n in names} - {None}
        mine = {k: version_of(k, folder, modern) for k in keys}
        mine = {k: v for k, v in mine.items() if v}
        if not current:
            continue
        # the version before: all of it (v16 and its point versions v16.1 ...: a point
        # version's print is v16's)
        low = min(v[0] for v in current)
        before = max((v[0] for v in mine.values() if v[0] < low), default=None)
        old += [k for k, v in mine.items() if v not in current and v[0] != before]
    return sorted(old)


# --- R2's S3 API (CI) ---

def client():
    import boto3
    return boto3.client(
        "s3", region_name="auto",
        endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com",
        aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
        aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"])


def bucket_keys(s3, bucket):
    keys = set()
    for page in s3.get_paginator("list_objects_v2").paginate(Bucket=bucket):
        keys |= {o["Key"] for o in page.get("Contents", [])}
    return keys


def via_s3(a, cat, editions):
    s3, bucket = client(), os.environ["R2_BUCKET"]
    have = bucket_keys(s3, bucket)
    sent = kept = 0
    if not a.prune_only:
        sums = shas(cat)
        for name in sorted({n for names in editions.values() for n in names}):
            key = key_of(name, sums.get(name))
            if key in have:
                kept += 1
                continue
            path = a.release / name
            if name.endswith("-print-ready.zip") and not a.dry_run:
                path = print_ready(a.release, name)
            print(f"up: {key}")
            if not a.dry_run:
                s3.upload_file(str(path), bucket, key, ExtraArgs={
                    "ContentType": TYPES[path.suffix], "CacheControl": CACHE,
                    "Metadata": {"sha256": sums.get(name) or sha256_file(path)}})
            sent += 1
    prune = a.prune or a.prune_only
    old = to_prune(have, editions)
    for k in old:
        print(f"{'delete' if prune else 'older than the previous version'}: {k}")
        if prune and not a.dry_run:
            s3.delete_object(Bucket=bucket, Key=k)
    print(f"release {cat['release']}: {sent} sent, {kept} already there, "
          f"{len(old)} older {'deleted' if prune and not a.dry_run else 'kept'}")
    return 0


# --- the Worker (the editor's machine) ---

def request(url, method="GET", data=None, headers=None, tries=TRIES):
    """(status, headers, urllib response or None): a 4xx is an answer, not an error;
    a network error, a 429 or a 5xx is tried again, waiting 1, 2, 4 ... seconds.
    data is a callable that opens the body afresh for each try."""
    for n in range(tries):
        body = data() if data else None
        req = urllib.request.Request(url, data=body, method=method,
                                     headers={"user-agent": AGENT, **(headers or {})})
        try:
            r = urllib.request.urlopen(req, timeout=120)
            return r.status, r.headers, r
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                return e.code, e.headers, e
            err = f"HTTP {e.code}"
        except (urllib.error.URLError, OSError) as e:
            err = str(e)
        finally:
            if body is not None and hasattr(body, "close"):
                body.close()
        if n + 1 < tries:
            time.sleep(2 ** n)
    raise RuntimeError(f"{method} {url}: {err} after {tries} tries")


def via_worker(a, cat, editions):
    if a.prune:
        sys.exit("--prune needs the S3 API: pruning stays in CI (r2-files.yml)")
    url = a.via_worker.rstrip("/")
    token = os.environ.get("FGB_FILES_TOKEN", "")
    if not token and not a.dry_run:
        sys.exit("FGB_FILES_TOKEN is not set (the Worker's UPLOAD_TOKEN; see upload.py's help)")
    sums = shas(cat)
    names = sorted({n for names in editions.values() for n in names})

    def one(name):
        key = key_of(name, sums.get(name))
        status, h, r = request(f"{url}/{key}", "HEAD")
        if status == 200:
            theirs = h.get("x-sha256")
            if theirs and name in sums and theirs != sums[name]:
                return "differs", key
            return "kept", key
        if status != 404:
            return "failed", f"{key}: HEAD {status}"
        if a.dry_run:
            return "up", key
        path = a.release / name
        if name.endswith("-print-ready.zip"):
            path = print_ready(a.release, name)
        sha = sums.get(name) or sha256_file(path)
        status, _, r = request(f"{url}/{key}", "PUT", data=lambda: open(path, "rb"), headers={
            "authorization": f"Bearer {token}", "x-sha256": sha,
            "content-type": TYPES[path.suffix], "content-length": str(path.stat().st_size)})
        if status in (200, 201):
            return ("up" if status == 201 else "kept"), key
        why = r.read().decode("utf-8", "replace")[:200] if r else ""
        return ("differs" if status == 409 else "failed"), f"{key}: PUT {status} {why}".rstrip()

    count = {"up": 0, "kept": 0, "differs": 0, "failed": 0}
    with ThreadPoolExecutor(THREADS) as pool:
        for what, said in pool.map(one, names):
            count[what] += 1
            if what == "up":
                print(f"{'would send' if a.dry_run else 'up'}: {said}")
            elif what == "differs":
                print(f"IN THE BUCKET WITH OTHER BYTES (left alone): {said}")
            elif what == "failed":
                print(f"FAILED: {said}")
    print(f"release {cat['release']}: {count['up']} {'to send' if a.dry_run else 'sent'}, "
          f"{count['kept']} already there, {count['differs']} there with other bytes, "
          f"{count['failed']} failed")
    return 1 if count["differs"] or count["failed"] else 0


def check(a, cat):
    """Read every catalog file back through the Worker and compare its sha256."""
    url = a.check.rstrip("/")
    files = sorted({(f["name"], f["sha256"]) for e in cat["books"] for f in e["files"]
                    if Path(f["name"]).suffix in FILES})

    def one(item):
        name, sha = item
        key = key_of(name, sha)
        status, _, r = request(f"{url}/{key}")
        if status != 200:
            return name, f"missing (HTTP {status})"
        h = hashlib.sha256()
        with r:
            for block in iter(lambda: r.read(1 << 20), b""):
                h.update(block)
        got = h.hexdigest()
        return name, None if got == sha else f"other bytes (sha256 {got[:12]}…, catalog {sha[:12]}…)"

    bad = []
    with ThreadPoolExecutor(THREADS) as pool:
        for name, why in pool.map(one, files):
            if why:
                bad.append((name, why))
                print(f"{name}: {why}")
    print(f"release {cat['release']}: {len(files)} files checked, {len(bad)} missing or different")
    return 1 if bad else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("release", type=Path)
    ap.add_argument("--prune", action="store_true", help="delete versions older than the previous")
    ap.add_argument("--prune-only", action="store_true",
                    help="prune and send nothing (needs only catalog.json)")
    ap.add_argument("--via-worker", metavar="URL",
                    help="send through the files Worker (token in FGB_FILES_TOKEN), not the S3 API")
    ap.add_argument("--check", metavar="URL",
                    help="read every catalog file back through the Worker and compare its sha256")
    ap.add_argument("--dry-run", action="store_true", help="say what would change, change nothing")
    a = ap.parse_args(argv)
    if sum(map(bool, (a.via_worker, a.check, a.prune_only))) > 1:
        ap.error("--via-worker, --check and --prune-only go one at a time")
    cat = json.loads((a.release / "catalog.json").read_text(encoding="utf-8"))
    if a.check:
        return check(a, cat)
    editions = downloads(cat)
    if a.via_worker:
        return via_worker(a, cat, editions)
    return via_s3(a, cat, editions)


if __name__ == "__main__":
    sys.exit(main())
