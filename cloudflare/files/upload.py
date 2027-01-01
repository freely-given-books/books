"""A books release's downloads, covers and pages into the R2 bucket the files Worker serves.

    python upload.py RELEASE_DIR [--prune] [--dry-run]          # CI: R2's S3 API (boto3)
    python upload.py RELEASE_DIR --via-worker URL [--dry-run]   # the editor: the Worker
    python upload.py RELEASE_DIR --prune-only [--dry-run]       # CI: prune, no uploads
    python upload.py RELEASE_DIR --check URL                    # anyone: read back, compare

RELEASE_DIR is named for the release's tag (dist/release/2026.12.05/).

RELEASE_DIR holds the release's catalog.json, SHA256SUMS and its .pdf, .epub,
.png, .webp and .html files (dist/release/<tag>/, or gh release download TAG -D
TAG -p catalog.json -p SHA256SUMS -p '*.pdf' -p '*.epub' -p '*.png' -p '*.webp'
-p '*.html'; the covers are the
site's images, linked here by their names). Each download goes up under its
release name (the-book-v3.pdf), once: a name never changes its bytes, so one
already in the bucket is left alone. The reader, compare and parallel pages
(.html) are rebuilt with the tools, so they go up by their bytes'
sha256 (web/<sha256>/the-book-v3-compare.html), where the site's build fetches
them. Each print book also gets its print-ready zip (interior and cover, as a
printer takes them: the-book-v3-print-ready.zip), made here, with fixed dates
so the same files make the same zip. Every object carries its sha256 in its
metadata (x-amz-meta-sha256; the Worker shows it as x-sha256).

Last, once everything else went up, the release's list: its SHA256SUMS, as
on the GitHub release, under releases/<tag>/SHA256SUMS (create-only, like the
rest). The Worker serves /r/<tag>/<name> from it: a name, then its sha256, then
the bytes (the outside sync takes site.json's download = <Worker>/r/<tag>/).
--no-list leaves it out, --list-only sends only it (./release sends it after
--check has read every file back). Without SHA256SUMS in RELEASE_DIR it is
not sent, and the run says so.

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
Then it fetches every name in SHA256SUMS the Worker serves by name (not the
record files) through /r/<tag>/ and compares it the same way; if the list is
not in R2 yet, it says so and skips that. --r-only does only the /r/ pass.
Read-only, no token.

The token, set up once by the owner: make a long random value (for example
`python -c "import secrets; print(secrets.token_urlsafe(32))"`), store it in the
Worker with `npx wrangler@4.20.0 secret put UPLOAD_TOKEN` (in cloudflare/files/),
and give the same value to the editor's machine as FGB_FILES_TOKEN (in the
shell's environment, not in the repository). Until it is set the Worker refuses
every PUT (401).
"""

import argparse
import base64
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
# the release's list, and the names /r/<tag>/ serves from it (worker.js's PLAIN and PAGE)
SUMS = "SHA256SUMS"
TAG = re.compile(r"^\d{4}\.\d{2}\.\d{2}(\.\d+)?$")
SERVED = re.compile(r"^[a-z0-9][a-z0-9._-]*\.(pdf|epub|zip|png|webp|html)$")


def pairs(names):
    """{interior PDF: its cover PDF} of one edition's release names. The interior is
    the-book-v3<tail>.pdf for the cover the-book-v3-cover<tail>.pdf, or, where the PDF has a
    name of its own (hus-on-simony-v1-on-simony.pdf, ...-v1-institutes-vol-1.pdf), the one
    interior of that version that ends in <tail>."""
    out = {}
    inside = [n for n in names if n.endswith(".pdf") and not COVER.match(n)]
    for n in names:
        m = COVER.match(n)
        if not m:
            continue
        base, tail = m.groups()
        own = [i for i in inside if i == f"{base}{tail}.pdf"] or \
              [i for i in inside if i.startswith(f"{base}-") and i.endswith(f"{tail}.pdf")]
        if len(own) == 1:
            out[own[0]] = n
        else:
            print(f"no print-ready zip for {n}: {len(own)} interiors fit it")
    return out


def downloads(cat):
    """{edition key: [release names]} of what goes to the bucket, the zips
    included; an edition key is (folder, modern?)."""
    out = {}
    for e in cat["books"]:
        names = [f["name"] for f in e["files"] if Path(f["name"]).suffix in FILES]
        names += [f"{inside[:-4]}-print-ready.zip" for inside in pairs(names)]
        key = (e["folder"], e.get("edition") == "modern")
        out.setdefault(key, []).extend(names)
    return out


def shas(cat):
    """{release name: sha256} as the catalog has them (not the zips)."""
    return {f["name"]: f["sha256"] for e in cat["books"] for f in e["files"]}


def key_of(name, sha):
    """The bucket key of a release file: its name, or a page's web/<sha256>/<name>."""
    return f"web/{sha}/{name}" if name.endswith(".html") else name


def list_key(tag):
    return f"releases/{tag}/{SUMS}"


def tag_of(a, cat):
    """The release's tag: RELEASE_DIR's name, which must be the catalog's release."""
    tag = a.release.resolve().name
    if not TAG.match(tag) or tag != cat["release"]:
        sys.exit(f"{a.release}: the folder must be named for the release's tag "
                 f"({cat['release']}), which names its list")
    return tag


def read_sums(path):
    """{name: sha256} of a SHA256SUMS; a name there twice: the last line wins, as the
    outside sync and the Worker read it."""
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^([0-9a-f]{64}) [ *](\S+)\s*$", line)
        if m:
            out[m.group(2)] = m.group(1)
    return out


def sums_path(a):
    """RELEASE_DIR's SHA256SUMS, or None (said) when there is none."""
    path = a.release / SUMS
    if path.is_file():
        return path
    print(f"no {SUMS} in {a.release}: the list is not sent, so /r/ does not serve this release")
    return None


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def print_ready(rel, name):
    """Make the-book-v3-print-ready.zip from the-book-v3.pdf and its cover
    (pairs) in rel: stored, not compressed, with fixed dates, so the same
    files make the same zip."""
    stem = name[:-len("-print-ready.zip")]
    cat = json.loads((rel / "catalog.json").read_text(encoding="utf-8"))
    cover = next(p[f"{stem}.pdf"] for p in (pairs([f["name"] for f in e["files"]])
                                            for e in cat["books"]) if f"{stem}.pdf" in p)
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
    # archive.py's and the lists: never pruned
    keys = {k for k in keys if not k.startswith(("archive/", "releases/"))}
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
    tag = None if a.prune_only or a.no_list else tag_of(a, cat)
    have = bucket_keys(s3, bucket)
    sent = kept = 0
    if a.list_only:
        return s3_list(a, s3, bucket, have, tag)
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
    # last: the list (an upload that failed has raised before this)
    return s3_list(a, s3, bucket, have, tag) if tag else 0


def s3_list(a, s3, bucket, have, tag):
    """The release's list up, create-only: one already there is checked, not replaced."""
    path = sums_path(a)
    if not path:
        return 1 if a.list_only else 0
    key, sha = list_key(tag), sha256_file(path)
    if key in have:
        theirs = s3.head_object(Bucket=bucket, Key=key).get("Metadata", {}).get("sha256")
        if theirs != sha:
            print(f"IN THE BUCKET WITH OTHER BYTES (left alone): {key}")
            return 1
        print(f"list already there: {key}")
        return 0
    print(f"{'would send' if a.dry_run else 'up'}: {key}")
    if not a.dry_run:
        s3.put_object(Bucket=bucket, Key=key, Body=path.read_bytes(),
                      ContentType="text/plain; charset=utf-8", CacheControl=CACHE,
                      ChecksumSHA256=base64.b64encode(bytes.fromhex(sha)).decode(),
                      Metadata={"sha256": sha})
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
    tag = None if a.no_list else tag_of(a, cat)
    if a.list_only:
        return worker_list(a, url, token, tag)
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
    if count["differs"] or count["failed"]:
        if tag:
            print(f"the list ({list_key(tag)}) is not sent until every file is up")
        return 1
    # last, once everything else is up: the list
    return worker_list(a, url, token, tag) if tag else 0


def worker_list(a, url, token, tag):
    """The release's list up through the Worker: create-only, so a run again with the
    same bytes is a 200, with other bytes a 409."""
    path = sums_path(a)
    if not path:
        return 1 if a.list_only else 0
    key = list_key(tag)
    if a.dry_run:
        print(f"would send: {key}")
        return 0
    status, _, r = request(f"{url}/{key}", "PUT", data=lambda: open(path, "rb"), headers={
        "authorization": f"Bearer {token}", "x-sha256": sha256_file(path),
        "content-type": "text/plain; charset=utf-8", "content-length": str(path.stat().st_size)})
    if status == 201:
        print(f"up: {key}")
        return 0
    if status == 200:
        print(f"list already there: {key}")
        return 0
    why = r.read().decode("utf-8", "replace")[:200] if r else ""
    print(f"{'IN THE BUCKET WITH OTHER BYTES (left alone)' if status == 409 else 'FAILED'}: "
          f"{key}: PUT {status} {why}".rstrip())
    return 1


def fetch_sha(url):
    """(sha256 of what url serves, None, "") or (None, why not, the start of the answer)."""
    status, _, r = request(url)
    if status != 200:
        body = r.read(100).decode("utf-8", "replace") if r else ""
        return None, f"missing (HTTP {status})", body
    h = hashlib.sha256()
    with r:
        for block in iter(lambda: r.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest(), None, ""


def compare(files, url_of, what):
    """Fetch each (name, sha256) and list those missing or with other bytes."""
    def one(item):
        name, sha = item
        got, why, _ = fetch_sha(url_of(name, sha))
        if why:
            return name, why
        return name, None if got == sha else f"other bytes (sha256 {got[:12]}…, {what} {sha[:12]}…)"

    bad = []
    with ThreadPoolExecutor(THREADS) as pool:
        for name, why in pool.map(one, files):
            if why:
                bad.append((name, why))
                print(f"{name}: {why}")
    return bad


def check(a, cat):
    """Read every catalog file back through the Worker and compare its sha256; then
    every listed name through /r/<tag>/."""
    url = a.check.rstrip("/")
    bad = 0
    if not a.r_only:
        files = sorted({(f["name"], f["sha256"]) for e in cat["books"] for f in e["files"]
                        if Path(f["name"]).suffix in FILES})
        found = compare(files, lambda name, sha: f"{url}/{key_of(name, sha)}", "catalog")
        print(f"release {cat['release']}: {len(files)} files checked, {len(found)} missing or different")
        bad += len(found)
    return 1 if check_r(a, cat, url) or bad else 0


def check_r(a, cat, url):
    """Every name in SHA256SUMS that /r/ serves, fetched through /r/<tag>/: 1 if any is
    missing or other bytes. Skipped, said, when the list is not in R2 yet."""
    tag = cat["release"]  # only read here: the catalog's tag, whatever the folder's name
    path = a.release / SUMS
    if not path.is_file():
        print(f"/r/{tag}/: no {SUMS} in {a.release}, not checked")
        return 1 if a.r_only else 0
    files = sorted((n, s) for n, s in read_sums(path).items() if SERVED.match(n))
    if not files:
        print(f"/r/{tag}/: nothing in {SUMS} is served by name")
        return 0
    # the Worker says when it has no list for the tag
    _, why, body = fetch_sha(f"{url}/r/{tag}/{files[0][0]}")
    if why and body.startswith("No such release"):
        print(f"/r/{tag}/: the list is not in R2 yet ({list_key(tag)}), not checked")
        return 1 if a.r_only else 0
    found = compare(files, lambda name, sha: f"{url}/r/{tag}/{name}", SUMS)
    print(f"/r/{tag}/: {len(files)} names checked, {len(found)} missing or different")
    return 1 if found else 0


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
    ap.add_argument("--no-list", action="store_true",
                    help="send the files, not the release's list (SHA256SUMS)")
    ap.add_argument("--list-only", action="store_true",
                    help="send only the release's list (after --check has passed)")
    ap.add_argument("--r-only", action="store_true",
                    help="with --check: only the pass through /r/<tag>/")
    ap.add_argument("--dry-run", action="store_true", help="say what would change, change nothing")
    a = ap.parse_args(argv)
    if sum(map(bool, (a.via_worker, a.check, a.prune_only))) > 1:
        ap.error("--via-worker, --check and --prune-only go one at a time")
    if a.no_list and a.list_only:
        ap.error("--no-list and --list-only go one at a time")
    if (a.no_list or a.list_only) and (a.check or a.prune_only):
        ap.error("--no-list and --list-only go with sending (the S3 API or --via-worker)")
    if a.list_only and a.prune:
        ap.error("--list-only sends only the list: no --prune")
    if a.r_only and not a.check:
        ap.error("--r-only goes with --check")
    cat = json.loads((a.release / "catalog.json").read_text(encoding="utf-8"))
    if a.check:
        return check(a, cat)
    editions = downloads(cat)
    if a.via_worker:
        return via_worker(a, cat, editions)
    return via_s3(a, cat, editions)


if __name__ == "__main__":
    sys.exit(main())
