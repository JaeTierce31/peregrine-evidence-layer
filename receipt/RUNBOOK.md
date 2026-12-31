# Peregrine Five-Step Receipt — Runbook v1 (2026-12-30)

Adopted by J3S 2026-12-30 (Option One): Peregrine receipt first, minimal
OpenTelemetry schema embedded, bake-off deferred. Companion files in this
folder: `schema.json` (trace schema), `validate_receipt.py` (validator +
Mu seal, stdlib only, tests pass 2026-12-30).

**The five steps (one trace, five spans, in order):**
1. `peregrine.sign_in` — J3S signs in to Peregrine on his phone.
2. `peregrine.site.create_or_edit` — create or edit a site inside Peregrine.
3. `peregrine.site.save` — save; record `content.sha256` of saved content.
4. `peregrine.site.reload_verify` — reload; saved content must match hash.
5. `peregrine.preview.deploy` — deploy preview; record `preview_url.sha256`.

Rules: hash-only attributes, no private data ever (forbidden list in
schema). Verdict PASS only if all five spans ok + Esther allow. FAIL or
UNKNOWN = no rung, no selling unlock. **J3S performs every step himself**
(sign-in credentials never pass through the agent). Agent records span
timestamps/hashes from what J3S reports or screenshots.

## Preflight — measured 2026-12-30 (BLOCKED)

`GET https://peregrine-sovereign-dominion.vercel.app/api/health`
probed twice, 09:40:51Z and 09:41:05Z — **HTTP 503 both times**:

- `ok:false`, commit `183958609da37e9eda77ad69502694ab1bf0a9e3` (unchanged)
- env present: `databaseUrl:true`, `supabaseUrl:true`, `supabaseAnonKey:true`
- `supabaseAuth`: ok:false, `unreachable`, `connection_failed` (24ms / 4ms)
- `neon`: ok:false, `unreachable`, `connection_failed` (2548ms / 2537ms)
- Landing page: HTTP 200.

## Blockers (precise)

1. **B1 — Backends unreachable (BLOCKS STEP 1).** Both Supabase Auth and
   Neon report `connection_failed` while env vars are present and the app
   itself serves. This differs from Dec 26, 2026 checks (both reachable).
   Hypothesis, NOT proven: free-tier pause/scale-to-zero (Neon suspends
   compute; Supabase pauses inactive projects). Agent cannot wake them
   from here — no dashboard action taken, none authorized. **J3S-side
   wake path:** open the Supabase and Neon dashboards (or simply attempt
   sign-in in Peregrine); if a project shows Paused/Suspended, resume it,
   then re-probe health. Receipt run cannot start until health = 200.
2. **B2 — Git-history purge not run.** Dec 11 red-team credential was
   rotated dead, but history purge still pending (needs fresh device code
   + explicit force-push tap). Step 5 preview deploy from the current
   repo proceeds only on J3S's explicit call; the purge is NOT part of
   this runbook and must not be smuggled into it.
3. **B3 — C1 fresh signing blocked.** Mu receipt is a hash chain only —
   tamper-evident, not signed. Receipts are labeled `signed:false` /
   UNSIGNED until J3S picks the signing path (server-side recommended).
4. **B4 — No physical verdict yet.** Builder/probe results do not count.
   The receipt exists only when J3S runs the five steps on his phone and
   the reload hash matches.

## Run sequence (once B1 clears)

1. Re-probe `/api/health` → require 200, both checks ok. Record response.
2. J3S: sign in (span 1) → create/edit a throwaway test site (span 2) →
   save (span 3, capture content hash) → reload and confirm the content
   is identical (span 4) → deploy preview (span 5, hash the URL).
3. Assemble trace JSON per `schema.json`; run
   `python3 validate_receipt.py trace.json` → require PASS.
4. Seal Mu receipt (hash-chained, labeled UNSIGNED per B3); append to
   this folder's `receipts.jsonl`.
5. Report verdict to J3S. PASS unlocks the Peregrine-first selling gate
   discussion — nothing is sent or sold by this runbook itself.

## Fallbacks

- Health still 503 after dashboard wake attempt → stop; escalate as a
  platform incident with the two probe timestamps above, do not retry-loop.
- Reload hash mismatch (span 4) → FAIL receipt is still sealed and kept;
  the failure is evidence, not waste. Diagnose persistence before re-run.
- Preview deploy blocked by B2 decision → seal a partial trace as
  UNKNOWN (four spans), never PASS; selling gate stays closed.
