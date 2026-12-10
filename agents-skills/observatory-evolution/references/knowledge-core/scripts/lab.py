"""On-demand experiments for small, explicitly profiled CSV sources."""

import argparse
from contextlib import closing
import csv
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, localcontext
from fractions import Fraction
from graphlib import TopologicalSorter
from hashlib import sha256
from http.client import HTTPException
from io import StringIO
import json
import os
from pathlib import Path
import sqlite3
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


MAX_BODY = 16 * 1024 * 1024
SCHEMA = """
CREATE TABLE IF NOT EXISTS captures (hash TEXT PRIMARY KEY, body BLOB NOT NULL);
CREATE TABLE IF NOT EXISTS sources (name TEXT PRIMARY KEY, contract TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS observations (
    id INTEGER PRIMARY KEY, source TEXT NOT NULL REFERENCES sources(name),
    observed_at TEXT NOT NULL, capture TEXT REFERENCES captures(hash),
    accepted INTEGER NOT NULL, etag TEXT, modified TEXT, receipt TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS observations_head ON observations (source, accepted, id);
"""


def table(body):
    reader = csv.reader(StringIO(body.decode("utf-8-sig"), newline=""), strict=True)
    fields = next(reader, [])
    if not fields or len(set(fields)) != len(fields) or any(not field.strip() for field in fields):
        raise ValueError("CSV requires a nonempty header with unique named columns")
    rows = [dict(zip(fields, values, strict=True)) for values in reader if values]
    return fields, rows


def capture_rows(body, key, partition):
    fields, rows = table(body)
    if key not in fields or (partition and partition not in fields):
        raise ValueError("key or partition column missing from CSV")
    by_id = {}
    for row in rows:
        row_id = row[key]
        if not row_id.strip() or row_id in by_id:
            raise ValueError("missing or duplicate record key")
        by_id[row_id] = row
    return fields, by_id


def diff(previous, current, partition, binary):
    before_fields, before = previous
    after_fields, after = current
    added = after.keys() - before.keys()
    removed = before.keys() - after.keys()
    modified = {rid for rid in before.keys() & after.keys() if before[rid] != after[rid]}
    changed_fields = {
        field for rid in modified for field in before[rid].keys() | after[rid].keys()
        if before[rid].get(field) != after[rid].get(field)
    }
    if added or removed:
        changed_fields.update(set(before_fields) | set(after_fields))
    partitions = {
        rows[rid][partition] for rows in (before, after)
        for rid in (added | removed | modified) & rows.keys()
    } if partition else set()
    return {
        "binary": binary,
        "schema": {
            "added": sorted(set(after_fields) - set(before_fields)),
            "removed": sorted(set(before_fields) - set(after_fields)),
            "reordered": set(before_fields) == set(after_fields) and before_fields != after_fields,
        },
        "added": sorted(added), "modified": sorted(modified), "removed": sorted(removed),
        "fields": sorted(changed_fields), "partitions": sorted(partitions),
        "counts": {"previous": len(before), "candidate": len(after)},
    }


def bounded_read(stream):
    body = stream.read(MAX_BODY + 1)
    if len(body) > MAX_BODY:
        raise ValueError("capture exceeds 16 MiB laboratory limit")
    return body


def fetch_file(path):
    with path.open("rb") as stream:
        before = os.fstat(stream.fileno())
        body = bounded_read(stream)
        after = os.fstat(stream.fileno())
        if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns) or len(body) != after.st_size:
            raise ValueError("file changed during capture")
    return body, None, None


class DirectConnection(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Validators are scoped to the URL of the accepted representation.
        return None


def fetch_http(url, etag, modified):
    headers = {"Accept-Encoding": "identity", "User-Agent": "ObservatorySkillsLab/0.1"}
    if etag:
        headers["If-None-Match"] = etag
    if modified:
        headers["If-Modified-Since"] = modified
    try:
        with build_opener(DirectConnection()).open(Request(url, headers=headers), timeout=8) as response:
            if response.status != 200 or response.headers.get("Content-Encoding", "identity").lower() != "identity":
                raise ValueError("expected a complete, uncompressed HTTP 200 representation")
            expected = response.headers.get("Content-Length")
            if expected is None and not response.chunked:
                raise ValueError("response needs Content-Length or chunked framing")
            body = bounded_read(response)
            if expected is not None and int(expected) != len(body):
                raise ValueError("response length differs from Content-Length")
            return body, response.headers.get("ETag"), response.headers.get("Last-Modified")
    except HTTPError as error:
        with error:
            if error.code == 304 and (etag or modified):
                return None, etag, modified
            raise ValueError(f"HTTP {error.code}") from error


def checked_body(db, digest):
    entry = db.execute("SELECT body FROM captures WHERE hash = ?", (digest,)).fetchone()
    if entry is None or sha256(entry[0]).hexdigest() != digest:
        raise ValueError("capture is missing or its digest does not match")
    return entry[0]


def removal_review(db, source, active, candidate):
    entry = db.execute(
        "SELECT id, receipt FROM observations WHERE source = ? AND capture = ? AND accepted = 0 ORDER BY id DESC LIMIT 1",
        (source, candidate),
    ).fetchone()
    if entry is not None:
        review = json.loads(entry[1])
        if review["active"] == active and review.get("changes", {}).get("removed"):
            return entry[0]
    return None


def observe(args):
    if args.file is not None:
        location = str(args.file.resolve())
        kind = "file"
    else:
        address = urlsplit(args.url)
        if address.scheme not in ("http", "https") or not address.hostname or address.username is not None:
            raise ValueError("use an HTTP(S) URL without embedded credentials")
        location = args.url
        kind = "url"
    contract = json.dumps([kind, location, args.key, args.partition])
    with closing(sqlite3.connect(args.store, timeout=30)) as db:
        db.execute("PRAGMA foreign_keys = ON")
        db.executescript(SCHEMA)
        # Serialize the accepted baseline, its validators and the resulting receipt.
        with db:
            db.execute("BEGIN IMMEDIATE")
            db.execute("INSERT OR IGNORE INTO sources VALUES (?, ?)", (args.source, contract))
            existing = db.execute("SELECT contract FROM sources WHERE name = ?", (args.source,)).fetchone()[0]
            if existing != contract:
                raise ValueError("source identity belongs to a different location or CSV contract")
            head = db.execute(
                "SELECT capture, etag, modified FROM observations WHERE source = ? AND accepted = 1 ORDER BY id DESC LIMIT 1",
                (args.source,),
            ).fetchone()
            active, old_etag, old_modified = head or (None, None, None)
            if args.force_full:
                old_etag = old_modified = None
            receipt = {"source": args.source, "reader": f"{kind}-csv@0.1", "active": active, "previous": active,
                       "capture": None, "bytes": 0, "status": "unavailable", "action": "investigar"}
            accepted = False
            etag = modified = None
            try:
                if args.file is not None:
                    body, etag, modified = fetch_file(Path(location))
                else:
                    body, etag, modified = fetch_http(args.url, old_etag, old_modified)
            except (OSError, ValueError, HTTPException) as error:
                receipt["reason"] = str(error)
            else:
                if body is None:
                    try:
                        checked_body(db, active)
                    except ValueError as error:
                        receipt.update(status="integrity_error", active=None, previous=active, reason=str(error))
                    else:
                        receipt.update(status="not_modified", action="no_actuar", capture=active)
                else:
                    digest = sha256(body).hexdigest()
                    db.execute("INSERT OR IGNORE INTO captures VALUES (?, ?)", (digest, body))
                    receipt.update(capture=digest, bytes=len(body))
                    try:
                        current = capture_rows(body, args.key, args.partition)
                    except (ValueError, csv.Error) as error:
                        receipt.update(status="invalid", reason=str(error))
                    else:
                        accepted = assess(db, args, receipt, current, active, digest)
            now = datetime.now(timezone.utc).isoformat()
            receipt["observed_at"] = now
            cursor = db.execute(
                "INSERT INTO observations (source, observed_at, capture, accepted, etag, modified, receipt) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (args.source, now, receipt["capture"], accepted, etag, modified, json.dumps(receipt)),
            )
            receipt["observation"] = cursor.lastrowid
    return receipt


def assess(db, args, receipt, current, active, digest):
    try:
        previous = capture_rows(checked_body(db, active), args.key, args.partition) if active else ([], {})
    except (ValueError, csv.Error) as error:
        receipt.update(status="integrity_error", active=None, previous=active, reason=str(error))
        return False
    changes = diff(previous, current, args.partition, digest != active)
    receipt["changes"] = changes
    schema = changes["schema"]
    review = removal_review(db, args.source, active, digest) if args.confirm_removals and changes["removed"] else None
    if active and (schema["added"] or schema["removed"]):
        receipt.update(status="review", reason="schema changed")
    elif args.confirm_removals and (args.confirm_removals != digest or (digest != active and review is None)):
        receipt.update(status="review", reason="confirmation requires the reviewed capture and its original baseline")
    elif changes["removed"] and not args.confirm_removals:
        receipt.update(status="review", reason="coverage loss requires reconciliation")
    else:
        changed = not active or any(changes[k] for k in ("added", "removed", "modified"))
        receipt.update(status="accepted", active=digest, action="actualizar" if changed else "no_actuar")
        if review is not None:
            receipt["removal_review"] = review
        return True
    return False


def groups(args):
    with closing(sqlite3.connect(args.store.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        body = checked_body(db, args.capture)
        if args.command != "replay":
            for digest in {args.capture, getattr(args, "explored", args.capture)}:
                if db.execute("SELECT 1 FROM observations WHERE capture = ? AND accepted = 1 LIMIT 1", (digest,)).fetchone() is None:
                    raise ValueError("discovery or confirmation requires accepted captures")
                if digest != args.capture:
                    checked_body(db, digest)
        fields, rows = table(body)
    if args.group not in fields or args.value not in fields:
        raise ValueError("group or value column missing from capture")
    totals = {}
    selected = set(getattr(args, "only", None) or [])
    for row in rows:
        name = row[args.group]
        if selected and name not in selected:
            continue
        number = Decimal(row[args.value])
        if not number.is_finite() or len(number.as_tuple().digits) > 64 or abs(number.as_tuple().exponent) > 64:
            raise ValueError("value must be a finite decimal with up to 64 coefficient digits and exponent in [-64, 64]")
        count, total = totals.get(name, (0, Fraction(0)))
        totals[name] = (count + 1, total + Fraction(number))
    return totals


def decimal_text(value, precision=256):
    with localcontext() as context:
        context.prec = precision
        decimal = Decimal(value.numerator) / Decimal(value.denominator)
        return format(decimal.normalize(), "f")


def replay(args):
    totals = groups(args)
    names = sorted(set(totals) | set(args.only or []))
    return {"capture": args.capture, "groups": {
        name: {"count": totals[name][0], "sum": decimal_text(totals[name][1])} if name in totals else None
        for name in names
    }}


def impact(args):
    dependencies = json.loads(args.graph.read_text(encoding="utf-8"))
    if not isinstance(dependencies, dict) or any(not isinstance(edges, dict) for edges in dependencies.values()):
        raise ValueError("graph must map node names to dependency definitions")
    if args.root not in dependencies or any(set(edges) - dependencies.keys() for edges in dependencies.values()):
        raise ValueError("graph contains unknown nodes")
    for edges in dependencies.values():
        if any(fields is not None and (not isinstance(fields, list) or not all(isinstance(f, str) for f in fields))
               for fields in edges.values()):
            raise ValueError("dependency fields must be a list of field names or null")
    order = list(TopologicalSorter(dependencies).static_order())
    affected = {args.root}
    changed = set(args.field or [])
    for node in order:
        for parent, fields in dependencies[node].items():
            if parent in affected and (parent != args.root or not changed or fields is None or changed.intersection(fields)):
                affected.add(node)
                break
    return {"root": args.root, "dependents": [node for node in order if node in affected and node != args.root]}


def compare(args):
    means = {name: total / count for name, (count, total) in groups(args).items()}
    if len(means) < 2:
        raise ValueError("at least two groups are required")
    if args.command == "discover":
        ordered = sorted(means, key=lambda name: (means[name], name))
        low, high = ordered[0], ordered[-1]
        status = {"status": "exploratorio"}
    else:
        if args.explored == args.capture:
            raise ValueError("confirmation requires a distinct capture")
        if args.higher == args.lower or not {args.higher, args.lower} <= means.keys():
            raise ValueError("confirmation requires two distinct groups present in the capture")
        minimum = Decimal(args.min_gap)
        if not minimum.is_finite() or minimum <= 0:
            raise ValueError("min-gap must be a finite positive threshold")
        high, low = args.higher, args.lower
        status = {"explored": args.explored, "meets_threshold": means[high] - means[low] >= minimum}
    return status | {"capture": args.capture, "higher": high, "lower": low,
                     "gap": decimal_text(means[high] - means[low], precision=40)}


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    command = commands.add_parser("observe", help="acquire, archive and compare a profiled CSV")
    command.add_argument("--store", type=Path, required=True)
    command.add_argument("--source", required=True)
    locations = command.add_mutually_exclusive_group(required=True)
    locations.add_argument("--file", type=Path)
    locations.add_argument("--url")
    command.add_argument("--key", required=True)
    command.add_argument("--partition")
    command.add_argument("--confirm-removals", metavar="REVIEWED_CAPTURE_SHA")
    command.add_argument("--force-full", action="store_true")
    command.set_defaults(run=observe)

    for name in ("replay", "discover", "confirm"):
        command = commands.add_parser(name)
        command.add_argument("--store", type=Path, required=True)
        for option in ("--capture", "--group", "--value"):
            command.add_argument(option, required=True)
        if name == "replay":
            command.add_argument("--only", action="append")
            command.set_defaults(run=replay)
        else:
            command.set_defaults(run=compare)
            if name == "confirm":
                for option in ("--explored", "--higher", "--lower"):
                    command.add_argument(option, required=True)
                command.add_argument("--min-gap", required=True)

    command = commands.add_parser("impact", help="plan potential impact on a declared dependency graph")
    command.add_argument("--graph", type=Path, required=True)
    command.add_argument("--root", required=True)
    command.add_argument("--field", action="append")
    command.set_defaults(run=impact)
    return cli


def main():
    args = parser().parse_args()
    try:
        result = args.run(args)
    except (ValueError, OSError, sqlite3.Error, csv.Error, InvalidOperation) as error:
        print(json.dumps({"error": str(error)}))
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
