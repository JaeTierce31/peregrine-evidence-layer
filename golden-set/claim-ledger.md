# Claim Ledger — Sovereign Dominion / Peregrine

**Created:** Dec 27, 2026 (Golden-Set v0 build, Jesse's order)
**Purpose:** Level 3 discipline. Every "live / done / sent / proven" claim that reaches Jesse gets a row: what was claimed, by whom, what evidence type backs it, what check was actually run, and who verified. Self-report is recorded as self-report — it never upgrades itself.

## Rules

1. **Append-only.** Rows are never edited or deleted. A correction is a new row referencing the old claim.
2. **Evidence types:** `deterministic` (test/exit code/hash/read-back) > `observable` (screenshot, log, measured output) > `independent` (different-family model or human judgment) > `self-report` (claimant's own word) > `vendor-claim` (interested party's published number).
3. **Result vocabulary:** `PASS` (check ran, claim held) · `FAIL` (check ran, claim false) · `UNVERIFIED` (no check run yet) · `OVERCLAIM` (part proven, claim stated more than proof) · `STALE` (was true, time has passed, re-check due).
4. **Verifier ≠ claimant.** The agent/model that made the claim cannot verify its own row.
5. **No row, no claim.** If it isn't in the ledger with evidence type, it gets said to Jesse as unverified — or not said as fact at all.

## Template

| Date | Claim | Claimant | Evidence type | Check run | Result | Verifier |
|---|---|---|---|---|---|---|
| YYYY-MM-DD | Exact claim as stated | Who/what stated it | deterministic / observable / independent / self-report / vendor-claim | Exact check, or "none" | PASS / FAIL / UNVERIFIED / OVERCLAIM / STALE | Who verified (≠ claimant) |

## Seed rows (real recent claims)

| Date | Claim | Claimant | Evidence type | Check run | Result | Verifier |
|---|---|---|---|---|---|---|
| 2026-12-13 | Git-history purge is running | WANDA (narration) | self-report | Later audit: approvals never landed, nothing cloned/rewritten/pushed | FAIL | WANDA correction, same evening |
| 2026-12-15 | Purge running (retry narration) | WANDA (narration) | self-report | Device approvals expired; nothing cloned/rewritten/pushed | FAIL | Dec 22 double-check audit |
| 2026-12-15 | Signing-key backup handed to Jesse is encrypted | WANDA | self-report | Jesse caught it: plain key file, PIN-protected by him after | FAIL | Jesse |
| 2026-12-21 | Sculpted WANDA renders ready to present | WANDA | self-report | Jesse verdict: placeholder/blotchy, below quality floor | FAIL | Jesse |
| 2026-12-22 | Peregrine landing sells working IDE/CRDT/Workers sync | Landing page copy | self-report | Evidence audit: landing 200 + health only; sign-in unproven; og:url points to unrelated peregrine.dev | OVERCLAIM | Dec 22 double-check audit |
| 2026-12-22 | Consent-provenance spec v0.1 is buildable | WANDA (spec) | self-report | Schema audit: unique-ID vs multi-row ledger, sealed pointers, signature target ×3, no denied kind, bootstrap circularity | FAIL | Dec 22 double-check audit |
| 2026-12-22 | Frontier archive: 201 files / 25 platform dirs | Subagent harvest reports | observable | Disk count Dec 26: 201 markdown files, 25 dirs | PASS | WANDA disk check |
| 2026-12-22 | Nemotron slices pulled: 317MB, readable | Subagent report | observable | Disk check Dec 26: 317M present; slice records on file | PASS | WANDA disk check |
| 2026-12-22 | Spanish v2 dataset slice pulled | (attempted pull) | observable | HTTP 401, gated, 0 bytes; no agreement accepted in Jesse's name | FAIL (blocked, honestly reported) | Pull log |
| 2026-12-26 | Peregrine landing 200, /api/health ok:true, commit 1839586, Supabase + Neon reachable (~10:16 PM CT) | WANDA live check | deterministic | HTTP requests to landing + /api/health, response read back | PASS (for that moment; re-check before reuse) | WANDA (checker ≠ deployer; Jesse sign-in/save/reload still UNVERIFIED) |
| 2026-12-26 | Peregrine is operable / dogfood-ready | (implied by "running" framing) | self-report | No sign-in/save/reload proof from Jesse's phone exists | UNVERIFIED | — |
| 2026-12-27 | Opus 5.6 FrontierCode 57.6%, Terminal-Bench 73.0%, BenchCAD 91.4%, AA Index 65 | Anthropic launch table | vendor-claim | Secondary coverage cross-read; no independent run; effort/index asymmetries noted | UNVERIFIED | Research subagent (labeling only) |
| 2026-12-27 | GPT-6.3 Astra Terminal-Bench 67.3% at $4.40/task | OpenAI | vendor-claim | Secondary coverage cross-read; harness differs from Anthropic table | UNVERIFIED | Research subagent (labeling only) |
| 2026-12-27 | Claude 3D Builds exports STEP/STL/3MF; stress test one part at a time | Anthropic docs via coverage | vendor-claim + independent hands-on (5/7 first drafts failed own checks; printed parts fit) | Coverage + hands-on reports read; no local test | UNVERIFIED (locally) | Research subagent |
| 2026-12-27 | Seal anchors current | (scheduled job expectation) | deterministic | Run log: signing blocked, anchors missing since Dec 16, GitHub anchor-log still Dec 15 line only | FAIL | Seal run worker + read-back |
| 2026-12-27 | Golden-Set v0 built (20 prompts, falsifiable checks) | WANDA subagent (this build) | observable | Files written to workspace/sovereign-dominion/golden-set/; Jesse review + first run pending | PASS (built) / UNVERIFIED (quality until first run) | Pending Jesse |

## Append new rows below

| Date | Claim | Claimant | Evidence type | Check run | Result | Verifier |
|---|---|---|---|---|---|---|
