"""The books releases' files, archived in the R2 bucket by their sha256, before
GitHub's copies are deleted (IMPLEMENTATION-PLAN PR 6, Decision 4).

    python archive.py archive TAG DIR [--dry-run]   # DIR: gh release download TAG (all of it)
    python archive.py verify [TAG ...]              # every archived file there, right size
    python archive.py restore TAG DIR               # a release's files back, checked

Layout in the bucket (the files Worker serves none of it: a key with a "/" that is
not web/<sha256>/<name>.html is a 404 there, and upload.py's prune skips archive/):

    archive/sha256/<hash>            the bytes of one file, once however many
                                     releases hold it (content-addressed)
    archive/<tag>/SHA256SUMS         the release's own SHA256SUMS, as published
    archive/<tag>/manifest.json      every asset of the release, the record files
                                     included: {name: {sha256, bytes, in_sums}}

`archive` checks every asset in DIR against the release's SHA256SUMS and stops,
sending nothing, if one differs or a listed file is not the hash it says. Assets
SHA256SUMS does not list (SHA256SUMS itself; in some releases site.json) are
hashed here and recorded with in_sums false; a file SHA256SUMS lists that is not
on the release is recorded under listed_not_on_release. Each object goes up with
its SHA-256 checksum, which R2 checks, and is skipped when the key is already
there with the same size (with another size, the checked bytes replace it). The manifest goes up last, so a release with a
manifest has all its files.

`verify` lists the bucket and checks that every hash of every manifest (all of
them, or the TAGs, each of which must have one) is under archive/sha256/ with
the manifest's size; it prints a table per release and the deduplicated total,
and exits 1 on any miss.

`restore` downloads a release's files from the archive into DIR under their
release names and checks each one's sha256; `gh release upload TAG DIR/*
--clobber` then puts them back on GitHub, if ever needed.

Environment as upload.py: R2_ACCOUNT_ID, R2_BUCKET, R2_ACCESS_KEY_ID,
R2_SECRET_ACCESS_KEY. Needs boto3 (1.35.x: later ones send checksums R2 refuses).
"""

import argparse
import base64
import datetime
import hashlib
import json
import os
import sys
from pathlib import Path

PREFIX = "archive/"
BLOBS = PREFIX + "sha256/"
SUMS = "SHA256SUMS"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def parse_sums(text):
    """{name: {sha256, ...}} from sha256sum's output ("hash  name" or "hash *name")."""
    out = {}
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        parts = line.split(None, 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            raise ValueError(f"{SUMS} line {n} is not 'sha256  name': {line!r}")
        name = parts[1].strip().lstrip("*")
        out.setdefault(name, set()).add(parts[0].lower())
    return out


def build_manifest(tag, folder):
    """(manifest, problems) for the release downloaded into folder."""
    folder = Path(folder)
    sums_path = folder / SUMS
    if not sums_path.is_file():
        return None, [f"{tag}: no {SUMS} on the release"]
    sums = parse_sums(sums_path.read_text(encoding="utf-8"))
    files, problems = {}, []
    for p in sorted(folder.iterdir()):
        if not p.is_file():
            continue
        sha = sha256_file(p)
        listed = sums.get(p.name)
        if listed and sha not in listed:
            problems.append(f"{tag}: {p.name} is {sha}, {SUMS} says {', '.join(sorted(listed))}")
        files[p.name] = {"sha256": sha, "bytes": p.stat().st_size, "in_sums": bool(listed)}
    manifest = {
        "release": tag,
        "archived": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "files": files,
        "listed_not_on_release": sorted(set(sums) - set(files)),
    }
    return manifest, problems


def client():
    import boto3
    return boto3.client(
        "s3", region_name="auto",
        endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com",
        aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
        aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"])


def listing(s3, bucket, prefix):
    """{key: size} under prefix."""
    out = {}
    for page in s3.get_paginator("list_objects_v2").paginate(Bucket=bucket, Prefix=prefix):
        out.update({o["Key"]: o["Size"] for o in page.get("Contents", [])})
    return out


def b64sha(hexdigest):
    return base64.b64encode(bytes.fromhex(hexdigest)).decode()


def put(s3, bucket, key, body, sha, ctype):
    s3.put_object(Bucket=bucket, Key=key, Body=body, ContentType=ctype,
                  ChecksumSHA256=b64sha(sha), Metadata={"sha256": sha})


def archive(s3, bucket, tag, folder, dry_run=False):
    folder = Path(folder)
    manifest, problems = build_manifest(tag, folder)
    for p in problems:
        print(f"MISMATCH {p}")
    if problems or manifest is None:
        print(f"{tag}: not archived")
        return 1
    have = listing(s3, bucket, BLOBS)
    sent = kept = 0
    for name, f in manifest["files"].items():
        key = BLOBS + f["sha256"]
        if have.get(key) == f["bytes"]:
            kept += 1
            continue
        if key in have:  # a broken copy: the checked bytes replace it
            print(f"{tag}: {key} had {have[key]} bytes, {name} has {f['bytes']}: sent again")
        if not dry_run:
            with open(folder / name, "rb") as body:
                put(s3, bucket, key, body, f["sha256"], "application/octet-stream")
        have[key] = f["bytes"]
        sent += 1
    if manifest["listed_not_on_release"]:
        print(f"{tag}: listed in {SUMS}, not on the release: "
              + ", ".join(manifest["listed_not_on_release"]))
    if not dry_run:
        sums = (folder / SUMS).read_bytes()
        put(s3, bucket, f"{PREFIX}{tag}/{SUMS}", sums, hashlib.sha256(sums).hexdigest(),
            "text/plain; charset=utf-8")
        body = (json.dumps(manifest, indent=1, sort_keys=True) + "\n").encode()
        put(s3, bucket, f"{PREFIX}{tag}/manifest.json", body, hashlib.sha256(body).hexdigest(),
            "application/json")
    total = sum(f["bytes"] for f in manifest["files"].values())
    print(f"{tag}: {len(manifest['files'])} files, {total} bytes, {sent} sent, "
          f"{kept} already archived{' (dry run)' if dry_run else ''}")
    return 0


def manifests(s3, bucket, tags=None):
    """{tag: manifest or None}: the TAGs given, else every archived release."""
    keys = listing(s3, bucket, PREFIX)
    if not tags:
        tags = sorted(k[len(PREFIX):-len("/manifest.json")] for k in keys
                      if k.endswith("/manifest.json") and not k.startswith(BLOBS))
    out = {}
    for tag in tags:
        key = f"{PREFIX}{tag}/manifest.json"
        out[tag] = (json.loads(s3.get_object(Bucket=bucket, Key=key)["Body"].read())
                    if key in keys else None)
    return out, keys


def verify(s3, bucket, tags=None):
    found, keys = manifests(s3, bucket, tags)
    bad, distinct = 0, {}
    print(f"{'release':<14} {'files':>6} {'bytes':>13} {'missing':>8}  ok")
    raw = 0
    for tag, m in found.items():
        if m is None:
            print(f"{tag:<14} {'-':>6} {'-':>13} {'-':>8}  NO MANIFEST")
            bad += 1
            continue
        missing = []
        for name, f in sorted(m["files"].items()):
            size = keys.get(BLOBS + f["sha256"])
            if size != f["bytes"]:
                why = "absent" if size is None else f"{size} bytes, not {f['bytes']}"
                missing.append(f"{name} ({f['sha256']}: {why})")
            distinct[f["sha256"]] = f["bytes"]
        sums = m["files"].get(SUMS)
        if not sums or keys.get(f"{PREFIX}{tag}/{SUMS}") != sums["bytes"]:
            missing.append(f"{PREFIX}{tag}/{SUMS}")
        total = sum(f["bytes"] for f in m["files"].values())
        raw += total
        print(f"{tag:<14} {len(m['files']):>6} {total:>13,} {len(missing):>8}  "
              f"{'OK' if not missing else 'MISSING'}")
        for x in missing:
            print(f"    missing: {x}")
        bad += bool(missing)
    stored = sum(distinct.values())
    print(f"{len(found)} releases, {raw:,} bytes as released; stored once by hash: "
          f"{len(distinct)} files, {stored:,} bytes")
    print("archive verified" if not bad else f"{bad} release(s) incomplete")
    return 1 if bad else 0


def restore(s3, bucket, tag, folder):
    found, _ = manifests(s3, bucket, [tag])
    m = found[tag]
    if m is None:
        print(f"{tag}: not archived")
        return 1
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    bad = 0
    for name, f in sorted(m["files"].items()):
        path = folder / name
        s3.download_file(bucket, BLOBS + f["sha256"], str(path))
        if sha256_file(path) != f["sha256"]:
            print(f"{name}: wrong bytes")
            bad += 1
    print(f"{tag}: {len(m['files'])} files restored into {folder}, {bad} wrong")
    return 1 if bad else 0


def main(argv=None, s3=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a1 = sub.add_parser("archive")
    a1.add_argument("tag")
    a1.add_argument("dir", type=Path)
    a1.add_argument("--dry-run", action="store_true")
    a2 = sub.add_parser("verify")
    a2.add_argument("tags", nargs="*")
    a3 = sub.add_parser("restore")
    a3.add_argument("tag")
    a3.add_argument("dir", type=Path)
    a = ap.parse_args(argv)
    s3 = s3 or client()
    bucket = os.environ["R2_BUCKET"]
    if a.cmd == "archive":
        return archive(s3, bucket, a.tag, a.dir, a.dry_run)
    if a.cmd == "verify":
        return verify(s3, bucket, a.tags)
    return restore(s3, bucket, a.tag, a.dir)


if __name__ == "__main__":
    sys.exit(main())
