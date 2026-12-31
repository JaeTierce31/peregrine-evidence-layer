#!/usr/bin/env python3
"""Validate a Peregrine five-step receipt trace and seal its Mu receipt.

Stdlib only. Hash-only attributes enforced: any forbidden key, any
non-digest identifier, wrong span set/order, or an Esther deny makes the
receipt invalid. Verdict: PASS / FAIL / UNKNOWN (UNKNOWN never = PASS).
"""
import hashlib
import json
import sys

SPAN_ORDER = [
    "peregrine.sign_in",
    "peregrine.site.create_or_edit",
    "peregrine.site.save",
    "peregrine.site.reload_verify",
    "peregrine.preview.deploy",
]
FORBIDDEN = {
    "actor.email", "actor.name", "actor.ip", "site.url", "site.title",
    "content.body", "preview.url", "credential", "token", "password",
    "error.message",
}
HEX64 = set("0123456789abcdef")


def is_sha256(v):
    return isinstance(v, str) and len(v) == 64 and set(v) <= HEX64


def span_digest(span):
    canon = json.dumps(span, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode()).hexdigest()


def validate(trace):
    """Return (verdict, errors, receipt_dict_or_None)."""
    errors = []
    spans = trace.get("spans")
    if not isinstance(spans, list) or len(spans) != 5:
        return "UNKNOWN", ["trace must contain exactly five spans"], None
    names = [s.get("name") for s in spans]
    if names != SPAN_ORDER:
        return "UNKNOWN", [f"span set/order mismatch: {names}"], None
    for span in spans:
        attrs = span.get("attributes", {})
        bad = FORBIDDEN & set(attrs)
        if bad:
            errors.append(f"{span['name']}: forbidden attributes {sorted(bad)}")
        for key in ("actor.sha256", "site.sha256", "content.sha256",
                    "preview_url.sha256"):
            if key in attrs and not is_sha256(attrs[key]):
                errors.append(f"{span['name']}: {key} is not a SHA-256 digest")
        if "actor.sha256" not in attrs:
            errors.append(f"{span['name']}: missing actor.sha256")
        if attrs.get("esther.verdict") == "deny":
            errors.append(f"{span['name']}: esther.verdict=deny")
        if span.get("end_time_unix_nano", 0) < span.get("start_time_unix_nano", 0):
            errors.append(f"{span['name']}: end before start")
    if errors:
        return "FAIL", errors, None
    if any(s.get("status") == "error" for s in spans):
        return "FAIL", ["one or more spans status=error"], None
    if any(s.get("status") != "ok" for s in spans):
        return "UNKNOWN", ["one or more spans not ok"], None
    digests = [span_digest(s) for s in spans]
    spans_hash = hashlib.sha256(
        json.dumps(digests, separators=(",", ":")).encode()).hexdigest()
    receipt = {
        "receipt_version": "mu.receipt.v1",
        "trace_id": trace.get("trace_id"),
        "spans_sha256": spans_hash,
        "verdict": "PASS",
        "signed": False,
    }
    return "PASS", [], receipt


def seal(receipt, prev_hash="GENESIS"):
    receipt = dict(receipt)
    receipt["prev_hash"] = prev_hash
    canon = json.dumps(receipt, sort_keys=True, separators=(",", ":"))
    receipt["hash"] = hashlib.sha256(canon.encode()).hexdigest()
    return receipt


if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        trace = json.load(f)
    verdict, errors, receipt = validate(trace)
    print("verdict:", verdict)
    for e in errors:
        print("error:", e)
    if receipt:
        print(json.dumps(seal(receipt), indent=2))
    sys.exit(0 if verdict == "PASS" else 1)
