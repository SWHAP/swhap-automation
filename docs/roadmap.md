# Roadmap

Milestones with exit gates. Current position: **M2 in progress**.

| Milestone | Goal | Status |
|---|---|---|
| **M1** | Deterministic core: builder + validator, proven on Wild_LIFE | ✅ **complete** |
| **M2** | MVP: a Github template + documentation | 🔨 **in progress** |
| **M3** | Usability test + define user journey | ⏳ next |
| **M4** | Beta - A third-party intake iterface + automated curator workflow | ⏳ |
| **M5** | Usability test | ⏳ |

## M1 — complete

Built the validator **first** (so generator mistakes get caught), then the
builder.

- **M1a** — `check_swhap.sh` / `swhap-validate` with the TF/BP/CSV/CM/SZ/PI
  batteries; adversarially proven to catch the real corruption in the *published*
  Wild_LIFE exemplar (leaked files, stale license, missing tags).
- **M1b** — the canonical `version_history.csv` parser and the Git-history
  builder; **bit-reproducible** (D4), single-parser (D2), both proven by
  execution.
- **M1c** — regenerated Wild_LIFE under both branch layouts; ruled **Model P**
  (D1) and **rebuild-and-replace** (revised D3). The corrected workbench is
  reproducible from committed inputs and validates green.

Exit gate met: a bit-reproducible, validator-green Wild_LIFE regeneration from
committed inputs; the corrupted published exemplar formally banned as a
reference.

## M2 — MVP: a Github template + documentation
- **Publish step + revised-D3 rebuild-and-replace** — ✅ done in `engine/`
  (`swhap publish [--supersede]`, DV-1 divergence guard, snapshot-SWHID lineage;
  346 tests).
- **Test the Chassis** : ✅ chassis was tested on [Chat-80](https://github.com/mathfichen/Chat-80). Allowed to fix bugs, simplify when possible and make the `archive` workflow work.
- **Documentation**: ✅ a [dedicated Swhap Guide](https://github.com/mathfichen/swhapguide/blob/master/SwhapGuide-GitHub-Scripts.md) was written.
- **Publish Github template**: based on the reviewed chassis, an updated Githib template should be published, to be used by third parties

## M3 - Usability test + define user journey
- **User tests** : have the MVP tested by two non-expert users
- **Define user journey**: based on user feedback, define prefered user journey and use cases. Define specification for further developments

## M4 - Beta - A third-party intake iterface + automated curator workflow 

- **Third-party intake interface (D5)** — Build a web interface allowing third-party to request a SWHAP and to desposit their source code and meta data. A github form was investigated (see `Intake` folder) but might not be fliexible enough (does not work if mutiple versions to one software for example). To be further specified. 
- **Curator workflow + legal go/no-go gate** — Automate the curator workflow, that takes the submitted source codes, instantiate a workbench, build the final repo and archive it. Should include validation go/no-go steps
- **AI generated metadata** - An optional module to automatically generate the metadata files from the input information.
- **Packaged tooling** - package the tool so another institution can stand up its own instance (D6) — deployment documents as first-class deliverable.
- **Updated documentation**

## M5 **Usability test (criterion C5)** — Test the Beta version with external users.

A second real pilot end-to-end through, possibly on a larger source code based. Could be done on a corpus of Born-Digital litterature

## M6
- **Github independance** - Migrate actions and workflows in a command line and web interface system. The SWHAP should work on any forge (not just Github)

