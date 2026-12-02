# Backlog

The shared work list. Each item is written to become a GitHub issue once the repo
is pushed (labels suggested). Grouped by where it comes from.

## Metatask: clean-up AI slope
- Make all read.me files human readable

## From the C-Prolog pilot (chassis correctness)

These are the defects the validator found on the first hand-rolled template
([pilots/c-prolog](pilots/c-prolog)). The engine-wired [`chassis/`](chassis)
closes them by construction; each issue is "confirm the chassis clears it + add a
regression".

- **B3 — Bit-reproducible dates, no noon-UTC fabrication** `chassis` `bug`
  Template defaulted year-only dates to noon UTC and set committer=author date.
  Engine uses the fixed `curation-epoch` (D4); verify identical hashes on rebuild.


## Setting up a new SWHAP workbench (decision D11)

The exact workflow to set up each new SWHAP workbench will have to be determined based on first user interviews. These tasks are too early to pick up.

- **P1 - Set up an intake interface**, in which a legacy source code + metadata can be submitted by a third party for archival. SHould be intergrated with the rest of the workflow. Github forms do not seem sufficient for this purpose and other options should be evaluated
- **P2 — Provisioning: curator-click → GitHub App** `chassis` `security`
  One code path with a swappable gate. Start manual (curator "Use this template");
  later a GitHub App using the generate-from-template API with a **short-lived
  minted token, Actions-only, no webhook server** (App scales per-org for D6).
  Derive the App's exact token scopes from the instrumented C-Prolog #2 run.
- **P3 — Per-acquisition repos are org-owned** `chassis`
  Provision into `SWHAP-workbenches` (not contributor personal accounts —
  outsiders can't create in the org anyway); apply branch protection post-create
  (templates carry none).

## Chassis engineering seams

- **S1 — Move extraction into the engine (`swhap extract`)** Today `scripts/extract_any.py` and `build_source_tree.py` live in the chassis. Risk: `swhap-validate` and `swhap-inspect` live in the engine. These two implementations can drift apart and disagree. Fix: all the scripts inside the engine, used by everything.
- **S2 — Thin caller + versioned engine (C5)** 
  Move all logic behind a **versioned reusable workflow / packaged engine** Today: each workbench has copies of the workflow files and installs the engine from @main. A copied workflow never updates itself. Fix: workflows become a few lines that call a reusable workflow pinned to a version (@v1). To update hundreds of workbenches, you bump the version number.
- **S3 — Confirm the Save Code Now endpoint / credentials** `chassis`
  Verify the SWH API path; prefer routing through the engine's
  `publish --save-code-now` adapter over a raw curl.
- **S4 — Split untrusted build from the token (C1/C2)** `chassis` `security`
  build-and-publish must become two jobs: a **secrets-free** build (ephemeral
  runner, read-only token) and a **curator-Environment-gated** publish that never
  checks out or runs archive content. The token must never share a job with
  untrusted extraction.
- **S5 — Candidate re-validation mechanics** `chassis` `engine`
  Resolve how `swhap-validate` validates a candidate ref (checkout vs a new flag).
- **S6 — GitLab / platform abstraction (C6, D6)** `engine`
  Keep the engine a plain CLI/container behind an interface; Actions, the
  generate API, Environments, and typed issue-forms are GitHub-only and won't
  port to a self-hosted GitLab instance.

## Quality gap surfaced by the pilot (engine)

- **Q1 — Curation-noise + PII lint (advisory)** `engine` `enhancement` `security`
  Neither the template nor the engine flags in-tree build artifacts (`.o`, `.out`,
  `*.save`), macOS AppleDouble files (`._*`), or foreign bundled files. Tree-
  fidelity *passes* faithful junk. Add a curator-approvable heuristic lint —
  **including a PII content-scan** (C-Prolog #2 shipped a stranger's SSN in
  `hw4.pl`; PI-1 only lints the CSV today, not file contents).
- **W1 — BP-2 allowlist must permit `codemeta.json` at root** `engine` `bug` ✅ **done**
  Architecture B5 promotes `codemeta.json` to the default-branch root (SWH indexes
  only there), but `_MAIN_ALLOW` rejected it → BP-2 FAIL (found on C-Prolog #2).
  Fixed: `codemeta.json` added to `_MAIN_ALLOW` in `branch_purity.py`; regression
  test `test_bp2_codemeta_at_root_allowed` added. Confirmed on C-Prolog #2 rebuilt
  with root codemeta → 0 FAIL / 1 WARN / 21 PASS; full validator suite 131 passed.
- **W2 — Workbench self-CI vs branch-purity** `engine` `chassis` ✅ **done**
  `.github/` was not in `_MAIN_ALLOW`, so a provisioned workbench couldn't carry
  its own CI without failing BP-2. Ruling: `.github/` is allowed **on the
  workbench branch** (workbench infrastructure) and **forbidden on `SourceCode`**
  (source-only). Fixed: `.github` added to `_MAIN_ALLOW` and to the SourceCode
  forbidden list; regression tests `test_bp2_github_ci_on_main_allowed` +
  `test_bp2_github_on_sourcecode_forbidden`. Added `chassis/.github/workflows/
  self-validate.yml` (read-only, secrets-free compliance heartbeat). The
  thin-caller-of-a-versioned-reusable-workflow restructure remains **S2**.
- **W3 — Curation-exclusion manifest** `engine`
  Record the curator's noise/PII exclusions so the curated tree is reproducible
  from raw + extraction-recipe + exclusions (today the exclusions are hand-applied
  and only documented in the journal).

## Milestone M2 / project (from the roadmap)

- **M1 — Name ≥2 non-expert usability testers (criterion C5)** `project`
  Recruiting is on the M2 critical path; needed to test the intake honestly.
- **M2 — Legacy-audit target pair** `project` `engine`
  Confirm two real published acquisitions to prove backward-compat reading
  (proposed: `Unipisa/CMM-Workbench` + `mathfichen/chainage_de_contour`).
- **M3 — Curator workflow + legal go/no-go gate** `chassis` `enhancement`
  The human-review + license-approval step before publish.

> Not tracked as repo issues: the Wild_LIFE DEC-license outreach and the
> `stories.k2.services` key rotation are handled outside this repo.
