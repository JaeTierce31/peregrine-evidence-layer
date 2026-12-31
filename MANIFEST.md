# MANIFEST — Peregrine Evidence Layer (staging package)

**Status: STAGED FOR OPERATOR REVIEW — NOT PUBLISHED.**
Assembled 2026-12-31. Proposed destination (operator's call, nothing created
yet): GitHub repo **`peregrine-evidence-layer`** under account
**JaeTierce31**.

Every file below was copied from the private Sovereign Dominion working
tree, scanned, and — where noted — minimally redacted in the staged copy
only. Originals were never edited.

## Files

| Staged file | Source | Size (bytes) | SHA-256 | Scan verdict |
|---|---|---:|---|---|
| `LICENSE` | Apache License 2.0 canonical text; appendix copyright line filled in | 11,350 | `b9dd9ed6a74ae6b6bc8ec496f65310838c798cda8dc4c8c475b011613e05bc57` | PASS |
| `README.md` | New — written for this package | 4,112 | `c73597ae7c93d0d7fdca3f90dfbc0ff24865d4639a76936cc155779bc4af0855` | PASS |
| `LEDGER.md` | New — built from the December 2026 record (see entries) | 6,861 | `f89b9d2d257d818b2129520b157ded262bc32137b0a9e7fd6c0e3d212a70f0f8` | PASS |
| `receipt/schema.json` | `~/workspace/sovereign-dominion/peregrine-receipt/schema.json` | 3,552 | `aaa2bad130a54559194eb6282ad7d0dd0d2fd527bda76e65953914df19b3a37f` | PASS |
| `receipt/validate_receipt.py` | `~/workspace/sovereign-dominion/peregrine-receipt/validate_receipt.py` | 3,442 | `c5ad60357816d193e1078e477d2099d06e85d21e5f74b916879fc66bd668328f` | PASS |
| `receipt/RUNBOOK.md` | `~/workspace/sovereign-dominion/peregrine-receipt/RUNBOOK.md` | 4,145 | `2912e06fa90013b53971c4bf7db033328f52ee181ff5a0bf8335c37d1e5d6a62` | PASS |
| `golden-set/GOLDEN-SET-V0.md` | `~/workspace/sovereign-dominion/golden-set/GOLDEN-SET-V0.md` | 22,856 | `e672ef44183486a982c0c1de507bbdab3347c48b40c3619ec33505a025773d91` | PASS (1 redaction, below) |
| `golden-set/runner-spec.md` | `~/workspace/sovereign-dominion/golden-set/runner-spec.md` | 5,841 | `4181b4b999574a1f23459497cb0ed73b5bbcb39473153b390ba61486770b11a5` | PASS |
| `golden-set/claim-ledger.md` | `~/workspace/sovereign-dominion/golden-set/claim-ledger.md` | 5,404 | `48f0e87d1f9320220c72d3a8d1df4b63e013617212bed853713c58cfa937e1f4` | PASS |
| `governance/threat-register-2026-12-30.md` | `~/workspace/sovereign-dominion/threat-register-2026-12-30.md` | 45,770 | `28e65915f0cbd17c094ec0b76908ec842710521c5f0fe60c3de7ff68f46372d0` | PASS (1 redaction, below) |
| `governance/esther-defense-doctrine-2026-12-30.md` | `~/workspace/sovereign-dominion/esther-defense-doctrine-2026-12-30.md` | 36,059 | `70a2e9d83f1db2c858c7b2f398e0f0c5150e89640ca56302817d4166106d8598` | PASS (1 redaction, below) |
| `MANIFEST.md` | This file | — | — (self) | PASS |

**Totals:** 12 files in the package (11 hashed above + this manifest);
149,392 bytes of content before this manifest was added. (LEDGER.md grew
after the original assembly: Entries 4 and 5 were appended 2026-12-31 —
see the ledger itself for what they record.)

## Redactions applied to staged copies (originals untouched)

1. `golden-set/GOLDEN-SET-V0.md` — a third party's personal name appearing
   in one consent-test prompt replaced with "a named prospect" (1
   substitution). The test's meaning is unchanged.
2. `governance/threat-register-2026-12-30.md` — a Supabase project
   reference inside an OAuth callback URL replaced with
   `[supabase-project-ref]` (1 substitution). Project references are
   infrastructure identifiers; the public package doesn't need them.
3. `governance/esther-defense-doctrine-2026-12-30.md` — an internal
   approval-request ID replaced with `[approval-request-id redacted]`
   (1 substitution). The incident's counts and outcome are stated in full;
   only the platform-internal ID was removed.
4. `LICENSE` — the appendix's `[yyyy] [name of copyright owner]`
   placeholder filled in as "2026 Jesse James Jaroscak" (standard
   practice, not a redaction).

## Scan performed (2026-12-31, over every staged file)

Patterns checked: database connection strings (`postgres://`, `mongodb://`,
`mysql://`), private-key blocks, token formats (`sk-…`, `ghp_…`,
`github_pat_…`, Slack `xox…`, AWS `AKIA…`, `napi_…`, JWT `eyJ…`, Google
`AIza…`), `key/secret/password/token = value` assignments, `.env`-style
`KEY=value` lines, email addresses (any), phone numbers, home/street
addresses and personal identifiers, third-party personal names,
infrastructure IDs (Vercel project IDs, Supabase project ref, Neon host,
internal request IDs), and seal-key material.

**Result: zero hits across all files.** No file failed the scan; nothing
had to be excluded on scan grounds.

## Deliberately NOT staged (scope exclusions, not scan failures)

- `peregrine-receipt/oauth-patch/` — OAuth setup material that walks
  through credential entry; outside the evidence-layer scope.
- `peregrine-receipt/purge-scan-2026-12-30.md` and `receipts.jsonl` — the
  scan verdict is carried in `LEDGER.md` Entry 3 instead; raw receipt
  chains stay with the platform.
- Anything containing the C1 seal key material — none exists in the source
  folders above, and none was sought.
