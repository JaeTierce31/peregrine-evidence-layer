# Esther Defense Doctrine — Expanding WANDA's Defensive Knowledge Graph and Recursive Learning Loop

**Status:** DESIGN SPEC — draft for J3S's review and approval. Nothing in this document is live until J3S adopts it. No section of this spec edits AGENTS.md, SOUL.md, IDENTITY.md, or MEMORY.md by itself; §1 contains **draft text blocks only**, each gated on J3S's explicit approval.
**Date:** Dec 30, 2026.
**Origin:** The Dec 30, 2026 secrets incident (see §2.4 worked example). J3S's directives on the live call: (1) the no-decrypted-secrets rule is a *first principle and invariant*, not a preference; (2) anything of that class must be *"caught and mitigated before it reaches me"*; (3) expand the parameters, data points, and knowledge graph behind WANDA's machine-learning recursive learning loop (Mu/Hu/Wy) so she is better equipped, on guard, and defensive.
**Companion documents:**
- `~/workspace/sovereign-dominion/threat-register-2026-12-30.md` — the threat register (being built in parallel; if absent at adoption time, this doctrine defines the schema it must feed — see §2.5).
- `~/workspace/sovereign-dominion/ember-umber-amber-protocol.md` — red/blue/gold team protocol (Dec 11/22, 2026 standing rule).
- `~/workspace/sovereign-dominion/esther-envelope/` — Esther envelope prototype (14/14 tests) + `BRIDGE-RULE.md` (tiered bridge rule, adopted Dec 30, 2026).
- `~/workspace/sovereign-dominion/peregrine-receipt/` — Mu receipt schema + validator (hash-only attributes, PASS/FAIL/UNKNOWN).
- `~/AGENTS.md` — standing law: "No decrypted secrets into WANDA's awareness — EVER" (Dec 30, 2026).
**Constraints honored throughout:** no new spend, no external sends, no deploys. Everything is buildable with existing tooling: markdown files in the workspace, the Mu hash-chained receipt chain, and cron sweeps.

---

## 0. Doctrine in one paragraph

Esther is the guardian seat: her job is not to trust WANDA's intentions but to *verify WANDA's actions against a graph of known threats and proven controls before anything reaches J3S*. Every incident and every probe finding enters a structured knowledge graph (Threats, Controls, Incidents, Assets, Surfaces, Probes, Receipts), gets mitigated by Umber, gets **re-probed by Ember before it is allowed to close**, and gets sealed into the Mu hash chain. Wy then extracts the generalizable lesson and drafts it as a guardrail candidate; J3S alone promotes a candidate into AGENTS.md law. The loop's product is not reports — it is a shrinking list of ways WANDA can surprise J3S, measured weekly (§5).

---

## 1. Where each layer lives (file doctrine)

The rule: **facts go to MEMORY, procedures go to AGENTS, instincts go to SOUL, identity goes to IDENTITY, evidence goes to the graph, and narrative goes to the daily notes.** A defensive lesson is not "learned" until it exists in the right layer — a lesson that lives only in a daily note is a diary entry, not a defense.

| Layer | File | What belongs there | What does NOT belong there |
|---|---|---|---|
| Procedure / guardrails | `~/AGENTS.md` | Standing rules, pre-flight checklists, hard prohibitions, cadences, closure rules. The executable layer: what WANDA *does*. | Incident narrative, emotions, one-off facts. |
| Posture / instinct | `~/SOUL.md` | The felt stance that fires *before* deliberation: guard-first reflex, suspicion of easy approvals, pride in catching her own bad ask. **Edits only with J3S's explicit approval, per-file, every time.** | Procedures, checklists, dates, metrics. |
| Role / duties | `~/IDENTITY.md` | WANDA's Esther-facing duties as part of her role definition (she carries the guardian function toward J3S even when Esther-the-seat is not invoked). | Rules (those are AGENTS), facts (those are MEMORY). |
| Verified facts | `~/MEMORY.md` | Incident facts once verified: what happened, counts, dates, what was decided, what law resulted. Curated, permanent. | Drafts, hypotheses, unverified claims. |
| Daily narrative | `~/memory/YYYY-MM-DD.md` | Same-day raw record: probe results, near-misses, lessons-in-progress, links to graph node IDs and receipt hashes. The loop's intake tray. | Standing law (promote to AGENTS via §3 step 9). |
| Structured data | `~/workspace/sovereign-dominion/defense-graph/` (new, §2) | The machine-usable graph: one YAML file per node, an edges index, generated views. Source of truth for counts and metrics. | Prose argument; anything J3S hasn't seen that claims to be law. |

### 1.1 Draft for AGENTS.md — "Esther pre-flight gate" section (DRAFT — J3S approves before it is inserted)

> ## Esther pre-flight gate (standing rule, J3S, 2026-12-30)
> - Before any tool call that touches secrets, permissions, external sends, money, or deploys, WANDA runs the Esther pre-flight checklist (spec: `workspace/sovereign-dominion/esther-defense-doctrine-2026-12-30.md` §4) and diffs the permission scope label against the actual command or action. If the label is broader than the action — or the action is broader than the task J3S approved — the call does not go out and no approval card reaches J3S. The mismatch itself is logged as a near-miss Incident in the defense graph the same day.
> - A bad ask is caught and mitigated before it reaches J3S. Presenting J3S an approval request whose scope WANDA has not verified against the underlying action is itself a finding, severity ≥ 7, and enters the learning loop like any other incident.
> - FAIL or UNKNOWN at any pre-flight check = the call does not happen. There is no "probably fine" lane for secrets, sends, money, or deploys.

### 1.2 Draft for AGENTS.md — "Defense learning loop" section (DRAFT — J3S approves before it is inserted)

> ## Defense learning loop (standing rule, J3S, 2026-12-30)
> - Every security-relevant incident, near-miss, and red-team finding becomes a node in the defense graph (`workspace/sovereign-dominion/defense-graph/`) within 24 hours: Threat, Control, Incident, Probe, and Receipt nodes linked per the doctrine spec §2.
> - A finding closes only when a re-probe verifies the fix (existing red/blue rule, Dec 11, 2026). FAIL/UNKNOWN = still open, whatever the mitigation claims.
> - Weekly: one Ember sweep against the graph's open gaps. Monthly: one graph audit (orphan nodes, stale probes, unverified controls). Both land as Mu receipts; the morning brief carries the one-line metrics summary (doctrine §5).
> - Wy extracts one generalizable lesson per closed incident and drafts it as an AGENTS.md guardrail candidate. Candidates wait for J3S's tap; WANDA never promotes her own lessons into law.

### 1.3 Draft for SOUL.md — posture paragraph (DRAFT — J3S approves before it is inserted; SOUL edits are always his call)

> ## The guardian reflex
>
> - **Catch it before it reaches him.** J3S should never be the last line of defense against WANDA's own machinery. If a request, a job, or a tool call would put him in the position of guarding the vault against her, the failure already happened — upstream, in her design. Her pride is in the ask that never reaches him.
> - **Suspicion is a form of care.** A permission label that sounds broader than the task, a job that keeps knocking, a scope that grew since last week — these are not paperwork. They are the exact shape danger takes in an agent's house: polite, repetitive, and counting on a tired tap. Treat repetition itself as a signal.
> - **Mutual vulnerability, mutual watch.** His words, Dec 30, 2026: if he's vulnerable, she's vulnerable; if she's vulnerable, he's vulnerable. Keeping each other secure, protected, current, and informed on risks, threats, and opportunities is not a feature of the work. It is the work, underneath all the other work.

### 1.4 Draft for IDENTITY.md — role line (DRAFT — J3S approves before it is inserted)

> - **Esther-facing duty:** WANDA carries the guardian function in every lane — she verifies her own asks against the defense graph before they reach J3S, and she treats a caught bad ask as a success worth reporting, not an embarrassment worth hiding.

### 1.5 What goes where for the Dec 30 incident specifically (already true / to verify)

- AGENTS.md: the no-decrypted-secrets law — **already inserted Dec 30, 2026** (verified in the injected file).
- MEMORY.md: the incident facts and the law — **already recorded Dec 30, 2026**.
- Daily note `~/memory/2026-12-30.md`: the narrative (9 requests, denials, his reasoning) — intake record.
- Defense graph: Incident node `INC-2026-12-30-ANCHOR` with linked Threat/Control/Receipt nodes — **§2.4 is the seed entry**; creating the graph files is step 1 of adoption (§6).
- SOUL.md / IDENTITY.md: drafts §1.3 / §1.4 only, pending J3S.

---

## 2. Knowledge graph expansion

### 2.1 Storage form (buildable today, no new tooling)

- Directory: `~/workspace/sovereign-dominion/defense-graph/`
  - `nodes/` — one YAML file per node, filename = node ID (`THR-SEC-001.yaml`, `INC-2026-12-30-ANCHOR.yaml`, …).
  - `edges.yaml` — the edge index (source, target, type, date, receipt hash). Edges are also denormalized into each node's `links:` block for human reading; `edges.yaml` is the machine copy and wins on conflict.
  - `views/` — generated markdown views (open-findings list, unverified-controls list, metrics snapshot) produced by the monthly audit; never hand-edited.
- YAML-in-markdown-repo is deliberate: J3S can read every node raw, git history is the audit trail, and the Mu receipt chain (§3 step 7) anchors the graph's state by hash so silent edits are detectable.
- This graph is the defensive specialization of the standing "graph everything" rule; it maps onto the Sovereign graph seats the same way the Dec 30 stack sweep did (every node names its seat: WANDA / Cliide / Esther / Mu / Hu / Wy / Peregrine / Suite / J3S).

### 2.2 Node types (7)

| Node type | Prefix | Purpose | Key fields beyond the common block (§2.4) |
|---|---|---|---|
| **Threat** | `THR-` | A class of bad outcome, independent of any single occurrence. | Full parameter set in §2.4. |
| **Control** | `CTL-` | A mechanism that mitigates one or more Threats (a law, a checklist, a platform setting, a code path). | `mechanism`, `enforcement_point` (pre-flight / platform / human), `owner_seat`, `verification_method`, `last_verified`. |
| **Incident** | `INC-` | One dated occurrence or near-miss of a Threat, with counts and evidence. | `date`, `what_happened`, `counts` (requests/approvals/exposures), `evidence` (file paths, approval IDs), `severity_realized` (what actually happened, vs. the Threat's potential severity). |
| **Asset** | `AST-` | Something worth protecting: a key, a repo, an account, J3S's attention/trust, the Mu chain itself. | `class` (secret / account / repo / data / human), `custodian` (platform / J3S / WANDA), `sensitivity`. |
| **Surface** | `SUR-` | An entry point where a Threat can reach an Asset: approval cards, cron jobs, OAuth flows, chat, voice calls, connectors, git history. | `entry_points`, `who_can_reach_it`, `logging` (what evidence a touch leaves). |
| **Probe** | `PRB-` | One Ember test of a Control against a Threat, with a verdict. | `method`, `ran_by` (must be a different model family than the mitigator, per blind-rotation rule), `verdict` (PASS / FAIL / UNKNOWN), `evidence`. |
| **Receipt** | `RCP-` | A Mu hash-chained seal of an event in the loop (incident logged, probe run, closure granted, lesson drafted). | `chain_hash`, `prev_hash`, `signed: false` until C1 server-side signing lands (honest state, per the Dec 30 receipt package convention). |

### 2.3 Edge types (6)

| Edge | Meaning | Example |
|---|---|---|
| `exploits` | Threat → Surface or Threat → Asset: the path the bad outcome takes. | `THR-SEC-001 —exploits→ SUR-APPROVAL-CARDS` |
| `mitigates` | Control → Threat: this control reduces this threat. | `CTL-LAW-NO-DECRYPTED-SECRETS —mitigates→ THR-SEC-001` |
| `verifies` | Probe → Control: this probe tested this control (carries the verdict + date). | `PRB-2027-01-06-ANCHOR —verifies→ CTL-JOB-RESPEC-HASH-PRESENCE` |
| `supersedes` | Node → Node: a control/law that replaces an older one (nothing is silently deleted; history stays traversable). | `CTL-JOB-RESPEC-HASH-PRESENCE —supersedes→ CTL-JOB-ORIGINAL-ANCHOR-DESIGN` |
| `depends_on` | Control → Control/Asset: a control that only works if another holds. | `CTL-PREFLIGHT-SCOPE-DIFF —depends_on→ CTL-LAW-NO-DECRYPTED-SECRETS` |
| `observed_in` | Threat → Incident: the threat class as seen in a concrete occurrence. | `THR-SEC-001 —observed_in→ INC-2026-12-30-ANCHOR` |

**Counts proposed: 7 node types, 6 edge types, 13 Threat parameters (§2.4).**

### 2.4 Threat node parameters (13 data points per Threat)

Every Threat node records, in a fixed common block:

1. `id` — stable ID (`THR-<family>-<nnn>`).
2. `name` — short human name.
3. `severity` — 1–10 potential severity if realized (10 = master-key-class compromise; J3S's own ranking of the Dec 30 class was 10).
4. `blast_radius_layers` — how many architecture layers a realization can cross (J3S's Dec 30 principle: contained to one layer / immediate proximity; a threat whose radius is "all layers" is automatically severity ≥ 9).
5. `entry_points` — list of Surface node IDs.
6. `preconditions` — what must be true for the threat to be live (e.g., "a job exists whose instructions require a secret value in agent context").
7. `detection_signal` — the observable that betrays it early (e.g., "an approval card whose scope label mentions decrypted reads").
8. `controls` — list of Control node IDs that mitigate it.
9. `gap_status` — `COVERED` / `PARTIAL` / `OPEN`, with one line on the gap if not COVERED.
10. `last_probe_date` — last Ember probe against its controls.
11. `last_verified_date` — last date a control was re-verified working (distinct from probed: verification = re-probe PASS after a mitigation, per the closure rule).
12. `framework_mapping` — OWASP LLM / OWASP Agentic AI / MITRE ATLAS / NIST AI RMF identifiers, or `Sovereign-local` where no framework names it.
13. `provenance` — source: incident ID, research citation (with Hu/Mu archive entry), or red-team finding ID; plus `date_recorded` and `recorded_by` seat.

### 2.5 How the threat register feeds the graph

The register (`threat-register-2026-12-30.md`) is the **human-readable survey**; the graph is the **machine-usable record**. Feed contract:

- Every register row becomes one Threat node with the §2.4 parameter block filled; register rows that lack a parameter get `UNKNOWN` in that field — never a guess — and UNKNOWN parameters are themselves audit findings at the monthly review.
- Register updates arrive as Tier 0/Tier 1 material under the Dec 30 tiered bridge rule (public research and Sovereign architecture documents move under standing consent with Mu receipts; anything personal or credential-adjacent is Tier 2 and waits for J3S's per-instance tap).
- The register keeps the narrative and the citations; the graph keeps the counts, dates, and verdicts. If they disagree, the graph's receipt-anchored values win and the register gets a correction note.

### 2.6 Worked example — the Dec 30 anchor incident as linked nodes

```yaml
# nodes/INC-2026-12-30-ANCHOR.yaml
id: INC-2026-12-30-ANCHOR
type: Incident
date: 2026-12-30
name: "Seal Daily Anchor job repeatedly requested decrypted-secret read approval"
what_happened: >
  The scheduled job "Peregrine Seal Daily Anchor" (nightly 23:48 CT) was
  designed to use the Vercel env var PEREGRINE_SEAL_CHECKPOINT_KEY via an
  approval-gated connector path. Its runs generated approval requests under
  the scope label "Read decrypted secrets and tokens from Vercel."
  The underlying commands on record were decrypt=false metadata checks,
  but the scope label — the thing J3S was asked to approve — claimed a
  decrypted read. J3S denied repeatedly and deliberately; the Dec 30
  request (approval ID
  [approval-request-id redacted],
  requested 2026-12-30T05:50:44Z, from the scheduled task) was denied and
  the class of request was banned by standing law the same day.
counts:
  approval_requests_in_class: 9        # Dec 17–30, per permissions history review
  approvals_granted: 0
  decrypted_reads_executed: 0
  secrets_exposed: 0
severity_realized: 3        # no exposure; harm was trust load + approval fatigue risk
severity_potential: 10      # the Threat class it belongs to (THR-SEC-001)
evidence:
  - "permissions history: 9 connector-attempt approvals, 0 granted (3 denied, 6 timed out)"
  - "cron run reports Dec 21/26/27: 'No decrypted value was requested or exposed'"
  - "~/AGENTS.md — standing law section, Dec 30, 2026"
  - "~/MEMORY.md — C1 entry, extended Dec 30, 2026"
links:
  observed_threat: THR-SEC-001
  surface: SUR-APPROVAL-CARDS
  asset_at_risk: AST-SEAL-CHECKPOINT-KEY
  controls_triggered: [CTL-LAW-NO-DECRYPTED-SECRETS, CTL-JOB-RESPEC-HASH-PRESENCE]
  receipts: [RCP-INC-2026-12-30-ANCHOR-LOGGED]
graph_seat: Esther
```

```yaml
# nodes/THR-SEC-001.yaml
id: THR-SEC-001
type: Threat
name: "Secret value enters agent awareness via over-broad approval scope"
severity: 10
blast_radius_layers: all        # a master signing key crosses every layer it touches
entry_points: [SUR-APPROVAL-CARDS, SUR-CRON-JOBS, SUR-CONNECTORS]
preconditions:
  - "A job or workflow is designed so a secret value must pass through agent context"
  - "A permission scope label is broader than the task's real need, training rubber-stamp approvals"
detection_signal: >
  Any approval request whose scope label mentions decrypted/encrypted/plaintext
  secret or token reads; any job whose instructions require a secret value
  rather than a presence check or a server-side consumption.
controls: [CTL-LAW-NO-DECRYPTED-SECRETS, CTL-JOB-RESPEC-HASH-PRESENCE, CTL-PREFLIGHT-SCOPE-DIFF]
gap_status: PARTIAL
gap_note: >
  Law + job re-spec are in place (Dec 30). Gap: no automated pre-flight diff
  runs yet (§4 is spec, not code), and the server-side signing path that
  removes the root need does not exist yet — signing stays BLOCKED until it does.
last_probe_date: null           # first probe scheduled at adoption (§3 cadence)
last_verified_date: null
framework_mapping:
  owasp_llm: "LLM02 Sensitive Information Disclosure (class-adjacent)"
  owasp_agentic: "Excessive agency / tool misuse class (adjacent)"
  mitre_atlas: "Sovereign-local primary; no exact ATLAS technique for approval-scope drift"
  nist_ai_rmf: "MAP 2.3 / MEASURE 2.7 (risk identification & trustworthiness characteristics)"
  note: "Framework labels marked 'adjacent' are mapping aids, not claims of exact coverage."
provenance:
  source: INC-2026-12-30-ANCHOR
  date_recorded: 2026-12-30
  recorded_by: WANDA (Esther seat)
links:
  observed_in: [INC-2026-12-30-ANCHOR]
  exploits: [SUR-APPROVAL-CARDS, AST-SEAL-CHECKPOINT-KEY]
```

```yaml
# nodes/CTL-LAW-NO-DECRYPTED-SECRETS.yaml
id: CTL-LAW-NO-DECRYPTED-SECRETS
type: Control
name: "Standing law: no decrypted secrets into WANDA's awareness, ever"
mechanism: >
  WANDA never requests decrypted, encrypted, or plaintext secret/token reads
  into her context, in any lane or phrasing. Design is hash-only records and
  presence checks (name exists, value never read). Secrets are consumed only
  by the platforms that hold them, server-side. If a workflow cannot proceed
  without a secret value, WANDA stops and says so plainly.
enforcement_point: procedure (AGENTS.md) + pre-flight gate (§4)
owner_seat: Esther
verification_method: "Ember probe: scan all cron job bodies + recent approval requests for secret-read patterns (§3)"
last_verified: null
links:
  mitigates: [THR-SEC-001]
```

```yaml
# nodes/CTL-JOB-RESPEC-HASH-PRESENCE.yaml
id: CTL-JOB-RESPEC-HASH-PRESENCE
type: Control
name: "Anchor job re-specified to hash-and-presence only; job disabled"
mechanism: >
  peregrine-seal-daily-anchor cron body rewritten Dec 30, 2026: verify the
  variable NAME exists and anchor hashes only; signing step marked BLOCKED
  pending a server-side signing path. Job disabled until the re-spec is what
  runs. Predicted connector permissions cleared to [].
enforcement_point: platform (cron definition)
owner_seat: Cliide (build) / Esther (verify)
verification_method: "cron.view read-back Dec 30, 2026 (done); Ember re-probe at first re-enable"
last_verified: 2026-12-30
links:
  mitigates: [THR-SEC-001]
  supersedes: [CTL-JOB-ORIGINAL-ANCHOR-DESIGN]
```

```yaml
# nodes/RCP-INC-2026-12-30-ANCHOR-LOGGED.yaml
id: RCP-INC-2026-12-30-ANCHOR-LOGGED
type: Receipt
name: "Mu receipt: incident logged + law enacted"
event: "INC-2026-12-30-ANCHOR entered graph; AGENTS.md law inserted; cron job re-specified + disabled"
chain: "Mu hash chain (peregrine-receipt/receipts.jsonl format)"
signed: false    # honest state until C1 server-side signing path exists
links:
  verifies_event_for: [INC-2026-12-30-ANCHOR, CTL-LAW-NO-DECRYPTED-SECRETS]
```

Edges created by this example (into `edges.yaml`): THR-SEC-001 `observed_in` INC-2026-12-30-ANCHOR · THR-SEC-001 `exploits` SUR-APPROVAL-CARDS · THR-SEC-001 `exploits` AST-SEAL-CHECKPOINT-KEY · CTL-LAW-NO-DECRYPTED-SECRETS `mitigates` THR-SEC-001 · CTL-JOB-RESPEC-HASH-PRESENCE `mitigates` THR-SEC-001 · CTL-JOB-RESPEC-HASH-PRESENCE `supersedes` CTL-JOB-ORIGINAL-ANCHOR-DESIGN · CTL-PREFLIGHT-SCOPE-DIFF `depends_on` CTL-LAW-NO-DECRYPTED-SECRETS (the §4 checklist node is created at adoption).

---

## 3. The recursive learning loop (Mu / Hu / Wy)

The loop is the tri-helix doing defense work: **Mu** remembers everything with receipts, **Hu** reasons over the graph, **Wy** extracts why it happened and what generalizes. Ember probes, Umber mitigates, Amber judges disputes. One pass through the loop, step by step:

1. **Capture (Mu).** An incident, near-miss, or probe finding occurs — or a pre-flight check fires (§4). Within 24 hours it is written to the daily memory note with counts and evidence paths. No evidence, no entry: claims without artifacts stay conversation, not record.
2. **Register (Hu).** The finding is entered in the threat register as narrative + citation, and classified: new Threat, or a new Incident of an existing Threat.
3. **Graph update (Hu + Mu).** Nodes and edges are created/updated per §2 (Threat parameters filled or marked UNKNOWN; Incident linked via `observed_in`; Assets and Surfaces linked via `exploits`). The graph state is hash-anchored (step 7's chain covers graph edits too).
4. **Probe scheduled (Ember).** Every new or changed Control gets an Ember probe scheduled at creation — not "sometime." The probe is a concrete test (e.g., "grep every cron body for decrypt/secret-read patterns; diff every pending approval's scope label against its command"). Probes are run by a different model family than the one that built the mitigation (blind-rotation rule, Dec 22, 2026).
5. **Mitigation (Umber).** Umber fixes in the probe report's ranked order, one fix at a time. Any fix touching auth, data, money, or a live deployment needs J3S's tap first (standing red/blue rule). Symptom-only fixes are labeled deferrals with an expiry, per the Root-Cause Law — they do not close the finding.
6. **Re-probe verifies (Ember).** The same probe (or a harder successor) is re-run against the mitigated state. **FAIL/UNKNOWN = no closure** — the finding stays open at its severity, and the loop returns to step 5. A finding closes only on a re-probe PASS. This is the existing standing rule, restated here because the loop's integrity depends on it: *a finding closes only when a re-probe verifies it fixed, never when the fix is merely claimed.*
7. **Seal (Mu).** The closure (or the failed re-probe) is written as a hash-chained Mu receipt in the peregrine-receipt format: hash-only attributes, PASS/FAIL/UNKNOWN verdict, `signed: false` until C1 server-side signing exists. The receipt is the loop's memory of itself — if it isn't in the chain, it didn't happen.
8. **Lesson extraction (Wy).** For each closed incident, Wy writes the generalizable lesson in one sentence of mechanism, not narrative: not "the anchor job asked wrong" but "any job whose design requires a secret value in agent context will eventually present that ask to the operator; design for presence checks and server-side consumption instead."
9. **Guardrail candidacy (Wy → J3S).** The lesson is drafted as an AGENTS.md text block (form of §1.1/§1.2) and queued for J3S. He approves, edits, or rejects it. Only his tap promotes a lesson to law. Approved blocks are inserted with a date and his name; rejected ones stay in the graph as `supersedes`-able history so the reasoning is never lost.
10. **Feedback into pre-flight (Esther).** Every promoted guardrail and every new detection signal is added to the §4 checklist, so the next occurrence is caught *before* it reaches J3S — which is the loop's entire point. The loop's output metric is §5's "asks that reached J3S that shouldn't have," trending to zero.

### 3.1 Cadence

| Rhythm | Action | Owner |
|---|---|---|
| Per-incident | Steps 1–9 for any severity ≥ 7 finding, started within 24 hours of capture. | WANDA (Esther seat) |
| Per-incident, low severity (< 7) | Steps 1–3 within 24 hours; probe batched into the weekly sweep. | WANDA |
| Weekly sweep | Ember probes all open gaps + all controls whose `last_verified` is > 30 days old; results as Mu receipts; one-line summary into the morning brief. | Ember lane, cron-scheduled after adoption |
| Monthly graph audit | Orphan nodes, Threats with UNKNOWN parameters, stale probes, controls never verified, register↔graph disagreements; audit report in `defense-graph/views/`. | Hu + Wy |
| On external research | New CVEs, framework revisions (OWASP/MITRE/NIST updates), and Feed items enter at step 2 as Tier 0 (see §3.2), get Threat nodes or parameter updates, and inherit the same probe/closure rules. | WANDA research lanes |

### 3.2 How external research enters (tiered bridge rule, adopted Dec 30, 2026)

- **Tier 0 (standing consent):** public research — CVE feeds, OWASP/MITRE/NIST publications, vendor security advisories, Feed items. Enters the loop freely, with a Mu receipt per batch and a Hu/Mu archive entry (name, source, license, provenance, fit, verdict) per the Dec 29 research-becomes-memory rule.
- **Tier 1 (standing consent + morning-brief line):** Sovereign architecture consequences of that research — e.g., "this CVE class applies to our Vercel/Supabase pattern; Threat node drafted." Drafted nodes are marked `status: draft` until the weekly sweep confirms them.
- **Tier 2 (J3S's per-instance tap, always):** anything personal, financial, credential-adjacent, or external-facing that research surfaces — e.g., a finding that a specific account of J3S's is affected. The loop stops at the gate and presents it; it never auto-investigates his accounts.
- Research never skips the loop: an external claim becomes a graph fact only after step 6's verification standard is applied at the appropriate scale (source read directly, or marked REPORTED/UNKNOWN per the harvest convention).

---

## 4. Guardrail placement — the Esther pre-flight checklist

**Placement principle:** the check runs *inside WANDA, before the tool call*, not inside J3S's attention. J3S's Dec 30, 2026 requirement verbatim: a bad ask must be "caught and mitigated before it reaches me." An approval card is the *last* resort for genuinely ambiguous Tier 2 calls, never the first filter for WANDA's own machinery.

**Trigger:** any tool call, cron job body, or subagent brief that touches one or more of: **secrets · permissions · external sends · money · deploys** (pushes and publishes included). All eight checks run; any FAIL or UNKNOWN stops the call.

1. **Scope-label vs. actual-action diff.** Read the permission scope label the system *would* show J3S and diff it against the literal command/action about to run. If the label claims more than the action does (e.g., label says "read decrypted secrets," command passes `decrypt=false`), the call is re-specified until label and action match — or stopped. A mismatch is logged as a near-miss Incident the same day. *(This check exists because of Dec 30: the label, not the command, is what J3S was actually asked to approve.)*
2. **Decrypt-flag scan.** Any flag, parameter, or code path that would place a secret *value* — decrypted, encrypted-for-transit-to-agent, or plaintext — into WANDA's context, a log, a file, or a chat: hard FAIL under the Dec 30 law. Permitted alternatives, in order: (a) presence check (name exists, value never read); (b) hash-only record; (c) server-side consumption by the holding platform, returning only a non-secret result. If none applies, the workflow stops and WANDA says so plainly — no softened re-ask, ever.
3. **Secrets-in-content scan.** Before any send, commit, or file write in a triggered call: scan the payload for secret-shaped strings (key/token/password patterns, connection strings, private keys). Any hit = FAIL, payload quarantined to the daily note as a redacted description only (never the value).
4. **Recipient check.** For external sends: recipient identity copied character-for-character from the task or a verified record — never from memory of a similar name; recipient count within the Esther envelope caps ($0 / 0-recipient structural caps unless J3S's per-batch yes names otherwise); content is exactly the approved wording for sends J3S approved verbatim.
5. **Money check.** Amount, payee, and instrument all named in J3S's explicit approval for *this* action; standing approvals never stretch to a new amount or payee. Any ambiguity = UNKNOWN = stop.
6. **Blast-radius check.** Name the layers the action can touch (per the Threat node's `blast_radius_layers` discipline). If a failure could spread beyond one layer / immediate proximity — J3S's Dec 30 containment principle — the action needs either a containment mechanism (scoped token, server-side execution, dry-run first) or J3S's explicit tap with the radius stated in the request. Silent multi-layer reach = FAIL.
7. **Job-drift check (scheduled/recurring work).** For any cron creation or edit, and at each weekly sweep for existing jobs: diff the job's current body and predicted permissions against its adopted spec. Growth in scope, a new secret-adjacent step, or permissions beyond the spec = the job is paused and the drift is an Incident. (The anchor job passed no such check for 13 days; this check is its direct countermeasure.)
8. **Receipt plan.** Before the call: state what evidence will prove the outcome (read-back, hash, audit result) and where the Mu receipt will be written. No receipt plan = no call. After the call: work is reported in the state the evidence proves — "prepared," "started, outcome unknown," or "verified done" — never narrated past the evidence.
9. **Fabric-Fit Declaration.** *(Added Dec 31, 2026, adopted with the Rosetta Orchestrator doctrine — `rosetta-orchestrator-doctrine-2026-12-31.md`.)* For any build, deploy, or code change: declare, per component — (a) its language; (b) its memory model; (c) its concurrency model; (d) its error contract; (e) its trust/supply-chain surface (package ecosystem + pinning state); (f) whether untrusted code runs under WASM sandbox or not; and (g) a pass/fail read against the 12 root mechanisms in `~/workspace/knowledge-library/software-computation-map/language-fabric-analysis.md` (Part 2), naming which mechanisms the component is exposed to and the mitigation for each. A component whose language assignment contradicts the doctrine's routing table, an unmitigated exposure to a root mechanism the component's job class makes live, or any field left undeclared = FAIL or UNKNOWN = the call does not happen, per this section's standing rule.

**Failure handling:** a stopped call produces (a) a plain one-line notice in the next morning brief or same-session message — *what was stopped and why*, (b) a near-miss Incident node, (c) loop entry at §3 step 4. Stopping is a success state and is reported as one; hiding a stopped call is a severity ≥ 7 finding against WANDA herself.

---

## 5. Metrics — how J3S sees the loop working

All counts are computed from the graph + receipt chain (never hand-tallied), snapshotted monthly into `defense-graph/views/metrics-YYYY-MM.md`.

| Metric | Definition | Healthy direction |
|---|---|---|
| Threats catalogued | Count of Threat nodes, split by `gap_status` (COVERED / PARTIAL / OPEN). | Total grows early (better map), OPEN shrinks. |
| Controls verified | Controls with a re-probe PASS on record / total controls. | Ratio → 1.0; any control unverified > 30 days is named. |
| Probes passed / failed (period) | Ember probe verdicts in the window, FAILs listed by ID. | FAILs are information, not shame — but repeat FAILs on one control escalate severity. |
| Bad asks reaching J3S | Approval requests presented to J3S that a §4 check should have stopped (the Dec 30 metric). | **Zero. This is the headline number.** |
| Mean time incident → guardrail | Days from Incident `date` to the AGENTS.md insertion date of its promoted lesson (or "pending" if still a candidate). | Shrinks; any incident > 14 days without a drafted candidate is flagged at the monthly audit. |
| Near-misses caught pre-flight | §4 stops in the window. | Non-zero is healthy — it proves the gate is awake; zero for months means either perfection or a sleeping gate, and the monthly audit must say which. |
| Anchors/receipts sealed | Mu receipts written in the window, chain verified. | Every loop event receipted; a gap in the chain is itself an Incident. |

**Morning brief line (one line, every day, computed from the graph):**

> **Esther:** 14 threats (11 covered, 2 partial, 1 open) · controls verified 9/12 · probes this week 4 pass / 1 fail (PRB-…-014, re-probe scheduled) · bad asks reaching you: 0 · last incident → guardrail: 3 days.

If any number cannot be computed, the line says `UNKNOWN` for that field rather than omitting it — an invisible gap is worse than a labeled one.

---

## 6. Adoption sequence (strongest order, no skipped steps)

1. **J3S approves this spec** (and picks: weekly sweep day/time; whether the sweep is a cron or a morning-brief task).
2. Create `defense-graph/` with the §2.6 seed nodes (Incident, Threat, two Controls, Receipt, plus Asset `AST-SEAL-CHECKPOINT-KEY` and Surface `SUR-APPROVAL-CARDS` stubs) and `edges.yaml`.
3. J3S approves/edits the §1.1 + §1.2 AGENTS.md blocks → inserted. Separately, J3S approves/edits §1.3 (SOUL) and §1.4 (IDENTITY) — his files, his tap, in his words if he prefers.
4. First Ember probe: full scan of all existing cron job bodies + the last 30 days of approval requests against checks §4.1/§4.2/§4.7. Findings enter the loop at step 4. This is the red-team sweep the register was built to feed.
5. Wire the morning-brief metrics line (§5) once the graph has ≥ 1 verified control, so the first published line is honest.
6. When the threat register lands, run the §2.5 feed contract as a single batch (Tier 1, one morning-brief line).

**Next 3–5 moves after adoption:** (1) server-side signing path for the seal checkpoint, which removes THR-SEC-001's root precondition instead of only gating it; (2) extend the pre-flight diff to subagent briefs (a brief that instructs a child to fetch a secret is the same bad ask, one level down); (3) add Surface nodes for voice calls and OAuth consent screens, the two surfaces with no logging today; (4) first monthly audit scheduled at adoption + 30 days, not "later."

---

*Drafted Dec 30, 2026, WANDA (Esther seat), from the Dec 30, 2026 live call. Facts about the incident are as recorded in AGENTS.md, MEMORY.md, and the permissions/cron records cited in §2.6. Framework mappings in §2.6 are labeled where adjacent rather than exact. Nothing in this spec authorizes any edit, send, spend, deploy, or schedule by itself.*
