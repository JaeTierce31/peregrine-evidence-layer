# Failure & Fix Ledger

A public, honest record of security-relevant failures found in the Peregrine
platform during December 2026, what was done about each one, and how the fix
was verified. Entries close only when a re-probe verifies the fix — never
when a fix is merely claimed. No secret values appear in this ledger; the
point of publishing it is the record, not the material.

---

## Entry 1 — Live database credential committed to the repository

- **Date:** 2026-12-11 (found by the standing red-team sweep; one of 52
  findings in that cycle, ID F-1)
- **Severity:** Critical
- **Surface:** Peregrine source repository (git history)
- **Impact:** A live database credential was present in the repository. The
  value was rotated dead the same night it was found. Whether anyone else
  ever used the credential during the exposure window is unknown.
- **Mitigation:** Credential rotated and the deployment re-pointed to the
  new value (hosting production + preview environments) on 2026-12-11 at
  ~2:30 AM CT; redeploy verified healthy (`ok:true`) on the new
  configuration. The old value is dead.
- **Re-probe result:** 2026-12-30 mirror-clone scan of the full reachable
  history found no live credential (see Entry 3).
- **Status:** **Closed** — mitigated 2026-12-11, history re-probe verified
  2026-12-30.

## Entry 2 — Approval requests whose labels claimed more than the actions

- **Date:** Class spanning 2026-12-17 to 2026-12-30; closed 2026-12-30
- **Severity:** Realized 3 / potential 10 (no exposure occurred; the failure
  class is approval-scope deception, which is how real exposure happens)
- **Surface:** A scheduled job ("Peregrine Seal Daily Anchor") and the
  human approval interface it presented requests through
- **Impact:** Nine approval requests were generated under the scope label
  "Read decrypted secrets and tokens from Vercel." The underlying commands
  on record were metadata-only checks (`decrypt: false`) — the label
  claimed a decrypted read the actions never performed. **Zero requests
  were granted (3 denied, 6 timed out), zero decrypted reads were ever
  executed, and zero secrets were exposed.** The harm was trust load: a
  label broader than the action trains a tired approver to stop reading,
  and one day the label and the action would match.
- **Mitigation:** The job was disabled the same day and its instructions
  rewritten to hash-and-presence checks only (a value's existence and hash
  may be recorded; its contents are never requested). A standing rule was
  adopted: the agent never requests decrypted, plaintext, or otherwise
  readable secret values into its own awareness, in any lane, in any
  phrasing. An "Esther pre-flight gate" was adopted the same day: before
  any request touching secrets, permissions, external sends, money, or
  deploys reaches the operator, the permission scope label is diffed
  against the actual action; a mismatch is itself logged as an incident
  and the request does not go out.
- **Re-probe result:** 2026-12-30 audit of all 15 enabled non-system
  scheduled jobs — clean. Permissions-history review confirmed the class
  counts: 9 requests, 0 granted.
- **Status:** **Closed as a class** (banned by standing rule, verified by
  audit). The originating job remains disabled; any re-enable is a
  separate operator decision.

## Entry 3 — Git-history purge scan verdict

- **Date:** 2026-12-30
- **Severity:** High — this was the open question Entry 1 left behind: did
  the dead credential (or any other live value) still sit in reachable git
  history?
- **Surface:** Peregrine source repository (full history, all refs)
- **Method:** Mirror clone of the repository; scan of every commit
  (9 commits, single branch) for live-value patterns — database connection
  strings, provider hostnames, project references, key formats, private-key
  blocks.
- **Result:** Database connection strings appear only in example files
  (`.env.example`, `.env.local.example`) as bracketed placeholders,
  byte-identical across commits. **Zero hits** for any live value.
  **Verdict: CLEAN — no live credential in reachable history.** A history
  purge / force-push was therefore not required; the operator accepted
  this verdict on 2026-12-30.
- **Status:** **Closed on evidence.** The scan receipt is hash-chained and
  labeled UNSIGNED (a hash chain is tamper-evident, not signed) — signing
  is a separate, still-open decision, disclosed here rather than smoothed
  over.

## Entry 4 — Live Clerk credential pulled into a plaintext local file

- **Date:** 2026-12-08 (internal ID INC-2026-12-08-CLERK-PULL)
- **Severity:** High
- **Surface:** Local working environment (a plaintext `.env.local` file),
  sourced from the project's hosting environment
- **Impact:** During an authorized work session, a script pulled a live
  Clerk secret key (and the corresponding publishable key) from the
  project's hosting environment into a plaintext local `.env.local` file.
  The key values were never printed, displayed, or transmitted anywhere.
  The script was deleted, and a subsequent check confirmed that no Clerk
  secret remains in the workspace copy of the file.
- **Mitigation:** The pull script was deleted and the workspace copy
  verified clean; the exposure was contained to the local file. Key
  rotation, however, was not performed.
- **Re-probe result:** Workspace check confirmed the Clerk secret is
  absent from the local `.env.local`.
- **Status:** **Open** — contained, but key rotation remains pending as
  of 2026-12-31 (operator's decision). This entry stays open until
  rotation is performed and verified.

## Entry 5 — An omission in this ledger, corrected the day it was found

- **Date:** 2026-12-31
- **Severity:** Moderate — no exposure occurred; the failure was in the
  completeness of this public record itself
- **Surface:** This ledger
- **Impact:** A pre-submission audit on 2026-12-31 found that Entry 4's
  incident — the 2026-12-08 Clerk credential pull — was missing from this
  ledger, while related December incidents (Entries 1–3) were disclosed.
  A ledger that discloses some incidents and silently omits another is a
  curated record, and a curated record is worth less than the failures it
  lists.
- **Mitigation:** The omission was corrected by amendment the same day it
  was found — Entry 4 above — before the Catalyst Fund submission, on the
  operator's explicit instruction.
- **Re-probe result:** This entry is the re-probe: it logs the omission
  itself, so the record shows both the gap and its repair.
- **Status:** **Closed** — corrected 2026-12-31 by the addition of Entry 4
  and this entry.

---

*Ledger seeded 2026-12-31 from the December 2026 record. New entries are
appended, never edited in place; a correction is a new entry that names the
one it corrects.*
