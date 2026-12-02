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


## Instantiating a new SWHAP workbench (decision D11)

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

## Chassis and engine engineering

- **S1 — All scripts inside the engine** `engine` `chassis` Today `scripts/extract_any.py` and `build_source_tree.py` live in the chassis. Risk: `swhap-validate` and `swhap-inspect` live in the engine. These two implementations can drift apart and disagree. Fix: all the scripts inside the engine, used by everything.
- **S2 — Thin caller + versioned engine (C5)** `chassis` `ci` 
  Move all logic behind a **versioned reusable workflow / packaged engine** Today: each workbench has copies of the workflow files and installs the engine from @main. A copied workflow never updates itself. Fix: workflows become a few lines that call a reusable workflow pinned to a version (@v1). To update hundreds of workbenches, you bump the version number.
- **S3 — Confirm the Save Code Now endpoint / credentials** `chassis` Verify the SWH API path ✅ the `archive` workflow is now working. Now SWH private token is needed. 
- **S4 — Split untrusted build from the token (C1/C2)** ✅ there currently are two main workflows `dryrun`and `build-and-publish`. `dryrun` unpacks the archives and build SourceCode branch in the runner. If it passes, then `build-and-publish` does the same for good, in the remote repository. Should be enough to guarantee safety, to be double checked
- **S5 — Candidate re-validation mechanics** `chassis` `engine`
  Resolve how `swhap-validate` validates a candidate ref (checkout vs a new flag). ✅ the candidate branch is being checked during the `dry-run`workflow
- **S6 — GitLab / platform abstraction (C6, D6)** `engine`
  Keep the engine a plain CLI/container behind an interface; Actions, the
  generate API, Environments, and typed issue-forms are GitHub-only and won't
  port to a self-hosted GitLab instance.

## Quality gap surfaced by the pilot (engine)

- **Q1 — Curation-noise + PII lint (advisory)** `engine` `enhancement` `security` Old archives often contain junk that was never meant to be part of the source: compiled files (.o, .out), editor saves (*.save), macOS leftovers (._*, called AppleDouble files), or files from other projects bundled in by accident. The Tree Fidelity checks only only verifies that git match the tarball?". If the junk is in the tarball, git matching it is a pass. The checker faithfully approves the junk. Proposal: a lint that flags suspicious files. "Advisory" and "curator-approvable" mean it warns and a curator can accept or exclude, instead of failing outright.
PII content scan: PII is personal data. On a test project (C-Prolog #2), a stranger's Social Security number was found inside a source file (hw4.pl) and went through. Current PI-1 check only looks at emails in the CSV, not inside files. 
- **W1 — BP-2 allowlist must permit `codemeta.json` at root** `engine` `bug` ✅ **done**
The branch-purity rule (BP-2) has an allowlist of what may sit on the workbench branch (_MAIN_ALLOW). `Publish` copies codemeta.json to the root because Software Heritage only reads it there. The allowlist didn't include it, so BP-2 failed.
Fix: added it to the list
- **W2 — Workbench self-CI vs branch-purity** `engine` `chassis` ✅ **done** A workbench wants its own workflows in .github/, but .github wasn't allowed on the workbench branch, so BP-2 failed. Ruling: allowed on the main branch, forbidden on SourceCode, which must hold source only.
- **W3 — Curation-exclusion manifest** `engine`
  When a curator removes junk or PII from the tree, that's currently done by hand and only noted in the journal. Proposal: a file listing the exclusions, so the clean tree can be rebuilt automatically from the raw archive, the extraction recipe, and that list. Why it matters: build is meant to be reproducible, and hand edits break that.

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
