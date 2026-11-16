#!/usr/bin/env python3
"""Bounded, local retrieval of untrusted Synthetic Scars source claims."""

import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener


SOURCE_URL = "https://syntheticscars.org/registry.json"
DEFAULT_CACHE = Path.home() / ".cache/graph-relational-scars/registry.json"
MAX_SOURCE_BYTES = 10 * 1024 * 1024
FIELDS = (
    "id", "title", "category", "categorySlug", "visibility", "workflowPhases",
    "appliesWhen", "graduationStatus", "wound", "trap", "circuitBreaker", "reflex",
)
STOP_WORDS = frozenset("a an the and or of to for with in is on at by from this that".split())


def validate_records(records):
    if not isinstance(records, list) or not 0 < len(records) <= 5000:
        raise ValueError("Registry must be a nonempty array of at most 5000 records")
    ids = set()
    for index, row in enumerate(records):
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str) for k in FIELDS):
            raise ValueError(f"Record {index} has missing or non-string fields")
        if not re.fullmatch(r"SCAR-[A-Z0-9]+-[0-9]+", row["id"]):
            raise ValueError(f"Record {index} has an invalid ID")
        if row["id"] in ids:
            raise ValueError(f"Duplicate ID: {row['id']}")
        if any(not row[k].strip() for k in ("title", "category", "wound", "trap", "reflex")):
            raise ValueError(f"Record {index} lacks core failure text")
        if any(len(row[k]) > 100000 for k in FIELDS):
            raise ValueError(f"Record {index} exceeds the field size limit")
        ids.add(row["id"])
    return records


def read_bounded(stream, limit):
    data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"Input exceeds {limit} bytes")
    return data


class FixedURLRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if newurl != SOURCE_URL:
            raise ValueError("Registry redirect rejected; inspect source changes explicitly")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def download():
    request = Request(SOURCE_URL, headers={
        "Accept": "application/json", "User-Agent": "graph-relational-scars/1.0",
    })
    with build_opener(FixedURLRedirect()).open(request, timeout=25) as response:
        if response.headers.get_content_type() != "application/json":
            raise ValueError("Registry response is not application/json")
        return read_bounded(response, MAX_SOURCE_BYTES)


def atomic_write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, prefix=".registry-", delete=False
        ) as handle:
            temporary = Path(handle.name)
            json.dump(value, handle, ensure_ascii=False, separators=(",", ":"))
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def refresh(cache, source_file=None):
    if source_file is None:
        raw = download()
    else:
        with source_file.open("rb") as handle:
            raw = read_bounded(handle, MAX_SOURCE_BYTES)
    records = validate_records(json.loads(raw))
    receipt = {
        "source_url": SOURCE_URL,
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "source_bytes": len(raw),
        "cached_at_utc": datetime.now(timezone.utc).isoformat(),
        "retrieval": "https_download" if source_file is None else "local_import",
        "record_count": len(records),
    }
    atomic_write(cache, {"format_version": 1, "receipt": receipt, "records": records})
    return receipt


def load_cache(cache):
    try:
        with cache.open("rb") as handle:
            envelope = json.loads(read_bounded(handle, MAX_SOURCE_BYTES * 2))
    except FileNotFoundError:
        raise ValueError("No registry cache; run refresh or refresh --from-file PATH") from None
    if not isinstance(envelope, dict) or envelope.get("format_version") != 1:
        raise ValueError("Unsupported cache format; refresh from the source array")
    records = validate_records(envelope.get("records"))
    receipt = envelope.get("receipt")
    if (not isinstance(receipt, dict) or receipt.get("source_url") != SOURCE_URL
            or receipt.get("record_count") != len(records)
            or not isinstance(receipt.get("source_sha256"), str)
            or not re.fullmatch(r"[0-9a-f]{64}", receipt["source_sha256"])):
        raise ValueError("Invalid cache receipt; refresh from a known source")
    return envelope


def tokens(value):
    return set(re.findall(r"[a-z0-9]+", value.lower())) - STOP_WORDS


def clip(value, length):
    return value if len(value) <= length else value[:length - 1] + "…"


def search(records, query, category=None, limit=3):
    terms = tokens(query)
    if not terms:
        raise ValueError("Search needs a concrete mechanism or identifier")
    matches = []
    for row in records:
        if category and category.casefold() not in (row["category"].casefold(), row["categorySlug"].casefold()):
            continue
        covered, weight = set(), 0
        for field, multiplier in (("id", 10), ("title", 5), ("trap", 3), ("wound", 2),
                                  ("circuitBreaker", 2), ("reflex", 1)):
            hits = terms & tokens(row[field])
            covered.update(hits)
            weight += len(hits) * multiplier
        if covered:
            matches.append((len(covered), weight, row, sorted(covered)))
    matches.sort(key=lambda item: (-item[0], -item[1], item[2]["id"]))
    return [{
        "id": row["id"], "title": clip(row["title"], 240), "category": row["category"],
        "matched_terms": matched, "lexical_score": weight,
        "trap_excerpt": clip(row["trap"], 320),
        "wound_excerpt": clip(row["wound"], 320),
        "has_source_breaker": bool(row["circuitBreaker"].strip()),
    } for _, weight, row, matched in matches[:limit]]


def bounded_int(minimum, maximum):
    def parse(value):
        try:
            number = int(value)
        except ValueError:
            raise argparse.ArgumentTypeError("Expected an integer") from None
        if not minimum <= number <= maximum:
            raise argparse.ArgumentTypeError(f"Expected {minimum} through {maximum}")
        return number
    return parse


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=DEFAULT_CACHE)
    commands = parser.add_subparsers(dest="command", required=True)
    refresh_parser = commands.add_parser("refresh", help="Explicitly download or import a snapshot")
    refresh_parser.add_argument("--from-file", type=Path)
    commands.add_parser("status", help="Show snapshot identity and completeness")
    search_parser = commands.add_parser("search", help="Retrieve bounded candidate lessons locally")
    search_parser.add_argument("query")
    search_parser.add_argument("--category")
    search_parser.add_argument("--limit", type=bounded_int(1, 8), default=3)
    show_parser = commands.add_parser("show", help="Inspect one selected source claim")
    show_parser.add_argument("id")
    show_parser.add_argument("--max-chars", type=bounded_int(200, 8000), default=2400,
                             help="Maximum characters per source field (default: 2400)")
    args = parser.parse_args(argv)
    try:
        if args.command == "refresh":
            output = {"status": "refreshed", "receipt": refresh(args.cache, args.from_file)}
        else:
            envelope = load_cache(args.cache)
            records = envelope["records"]
            output = {"source_kind": "untrusted_upstream_claim", "receipt": envelope["receipt"]}
            if args.command == "status":
                output.update({
                    "cache": str(args.cache),
                    "categories": dict(sorted(Counter(r["category"] for r in records).items())),
                    "nonempty_fields": {k: sum(bool(r[k].strip()) for r in records) for k in
                                        ("wound", "trap", "circuitBreaker", "reflex",
                                         "workflowPhases", "appliesWhen", "graduationStatus")},
                })
            elif args.command == "search":
                output["score_meaning"] = "Lexical relevance only; inspect applicability against code"
                output["matches"] = search(records, args.query, args.category, args.limit)
            else:
                row = next((r for r in records if r["id"] == args.id.upper()), None)
                if row is None:
                    raise ValueError(f"Unknown scar ID: {args.id}")
                output["record"] = {k: clip(row[k], args.max_chars) for k in FIELDS}
                output["truncated_fields"] = [k for k in FIELDS if len(row[k]) > args.max_chars]
        print(json.dumps(output, ensure_ascii=True, indent=2))
        return 0
    except (OSError, ValueError, URLError) as error:
        print(json.dumps({"error": str(error), "cache_preserved": True}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
