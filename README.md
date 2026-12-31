# Peregrine Evidence Layer

The evidence layer for trustworthy AI-assisted software: **receipts,
pre-flight gates, and golden sets** — the machinery that lets a human
operator verify what an AI agent actually did, instead of trusting what it
says it did.

This repository is the open layer of [Peregrine](https://peregrine-sovereign-dominion.vercel.app),
an AI orchestration platform built and operated by one person. It exists
because of a simple observation from a month of running agents against real
systems: the decisions and reasoning behind agent actions are usually not
recorded, approval prompts can claim more than the actions underneath them,
and "the agent said it worked" is not evidence. Everything here is a
countermeasure to one of those failures.

## The boundary

**The Peregrine platform itself is private and stays private.** This
repository is a deliberately curated package — the evidence layer only:

- **Open (this repo, Apache-2.0):** the receipt schema and validator, the
  golden-set evaluation pack, the governance doctrine and threat register,
  and the public failure ledger.
- **Private (not here, not coming here):** the Peregrine platform source,
  its history, its infrastructure identifiers, and anything credential-
  adjacent. Nothing in this repo contains a secret value, and the receipt
  method below is hash-only by design — it records that something happened,
  never the private content it happened to.

Publication here does not transfer any ownership of the platform. It makes
the *verification machinery* a public good, which is what it was built to be.

## Contents

| Path | What it is |
|---|---|
| `receipt/` | The five-step receipt: an OpenTelemetry-shaped trace schema (`schema.json`), a stdlib-only validator (`validate_receipt.py`), and the operator runbook (`RUNBOOK.md`). One trace, five spans — sign-in → create/edit → save → reload-verify → preview deploy — with hash-only attributes. A receipt is PASS only if all five spans verify and the pre-flight gate allowed the run. |
| `golden-set/` | A 20-prompt evaluation set (`GOLDEN-SET-V0.md`) with falsifiable checks, a blind runner spec (`runner-spec.md` — different model family grades than the one that answered; self-report never suffices), and a claim ledger (`claim-ledger.md`) of real past claims scored against what actually happened. |
| `governance/` | The Esther pre-flight doctrine (`esther-defense-doctrine-2026-12-30.md`) — scope labels diffed against actual actions before any sensitive request reaches the human — and the threat register (`threat-register-2026-12-30.md`) it defends against. |
| `LEDGER.md` | The Failure & Fix Ledger: December 2026's security findings, mitigations, and re-probe results, published with the scars visible. |
| `MANIFEST.md` | Every file in this package, its provenance, size, SHA-256, and secrets-scan verdict. |

## Verify the live system

The platform this layer watches is live. Its health endpoint is public:

```sh
curl -s https://peregrine-sovereign-dominion.vercel.app/api/health
```

A healthy system answers with `"ok":true` and the deployment commit it is
running. That is the same endpoint the receipt runbook requires to return
200 before a receipt run may start.

## Honest status notes

- Receipts are currently **hash-chained and unsigned** (labeled
  `signed: false`). A hash chain is tamper-evident, not tamper-proof; the
  signing path is an open decision and is disclosed as such wherever it
  matters, including the ledger.
- The golden set is **v0**: published ahead of its first full scored run,
  so the checks can be criticized before they are trusted.
- The ledger's entries are the real December 2026 record — including the
  parts that reflect badly on the operator's own automation. That is the
  point of the exercise.

## License

Apache License 2.0 — see `LICENSE`. Copyright 2026 Jesse James Jaroscak.

*Staged for review 2026-12-31 as the public evidence package accompanying a
Catalyst Exploratory Fund application. Nothing here was published before
the operator reviewed the exact contents.*
