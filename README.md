# swhap-automation

Tooling to help **non-experts turn legacy source-code archives** (`.tar`,
`.tgz`, `.zip`, …) into a **SWHAP-compliant acquisition workbench** — a curated,
reproducible Git repository that Software Heritage can archive and that cites
correctly.

SWHAP is the [Software Heritage Acquisition
Process](https://www.softwareheritage.org/): the method for rescuing historic
software, reconstructing its release history, and archiving it with provenance. For more generic information about the SWHAP, you can visit the dedicated page on [Software Heritage website](https://www.softwareheritage.org/swhap/). 


Performing the SWHAP by hand is documented in this [dedicated guide](https://github.com/SoftwareHeritage/swhapguide/blob/master/SwhapGuide-GitHub-CLI.pdf), but is a tedious work. 
This project automates the SWHAP process. As a first instance, the project focuses on automating the "deterministic" parts of the process, which do not require the use of LLMs.
As a second step, the project will investigate the use of LLMs for semi-automatically generating the different metadata files used in the process. The determinist and AI layer will be kept strictly separated.  The AI layer **proposes** changes; it never silently mutates the result. A human curator will always be in charge of checking and validating the different parts of the process. 

This tooling is initially developped for the own needs of Sotware Heritage. It is **instance zero** of a model where each institution self-hosts its own instance.

## Repository map

| Path | What it is |
|---|---|
| `engine/` | The engine holds the different scripts and files used for the deterministic part of the automated process. In particular, `swhap-validate` holds various compliance checkers and `swhap-core` holds the actual automation scripts.|
| `chassis/` | For each software archival project, an instance of the chassis (called **workbench**) needs to be instantiated. This can be done easily by copying the matching [Github template](https://github.com/SWHAP/swhap-workbench-template). It contains various workflows that pull from the engine.  |
| `intake/` | A template for a future frontdoor, allowing a third aprty to submit a legacy software. Not operationnal yet. |
| `docs/` | The binding decisions, architecture, roadmap, and a plain-language glossary. **Read `docs/` before proposing design changes.** |
| `pilots/` | Real acquisitions used as evidence and test cases (currently C-Prolog). |

## Status

**M2 — MVP: a Github template + documentation**
- **Test the Chassis** : ✅ chassis was tested on [Chat-80](https://github.com/mathfichen/Chat-80). Allowed to fix bugs, simplify when possible and make the `archive` workflow work.
- **Documentation**: ✅ a [dedicated Swhap Guide](https://github.com/mathfichen/swhapguide/blob/master/SwhapGuide-GitHub-Scripts.md) was written.
- **Publish Github template**: based on the reviewed chassis, an updated Githib template should be published, to be used by third partiesSee [`docs/roadmap.md`](docs/roadmap.md) for where we are and what's next.

## Getting involved

### Building the tooling?

Start at [`docs/onboarding.md`](docs/onboarding.md)
  — it sequences the reading, then [`CONTRIBUTING.md`](CONTRIBUTING.md) §B. Unsure what a code like `Model P`, `BP-3`, `D4`, or `C5` means?
  [`docs/glossary.md`](docs/glossary.md) has all of them in plain terms.

### Archive legacy code

If you own legacy software you would like to preserve, you can either:
- Perform the SWHAP yourself, using the [Github template](https://github.com/SWHAP/swhap-workbench-template) we developped for you, and the [matching documentation](https://github.com/mathfichen/swhapguide/blob/master/SwhapGuide-GitHub-Scripts.md) [link to update once PR accepted] 
- [Contact Software Heritage](https://odoo.softwareheritage.org/en_GB/contactus) describing the source code material and data at your disposal and requesting Software Heritage support for archiving it
 

## License

GPL-3.0-or-later. See [`LICENSE`](LICENSE).
