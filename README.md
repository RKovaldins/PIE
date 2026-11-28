# The Dichotomy of a Multifaceted Holonomy

Ričards Kovaldins · research manuscript v0.14 · 28 November 2026

[Read the manuscript](dichotomy_of_a_multifaceted_holonomy_v0_14.pdf). Appendix E explains the formal certification procedure, Colosseum, measured results and replication.

This directory is the publication companion. It contains the theorem documents, mathematical and implementation sources, frozen experimental inputs, proof exports, raw execution evidence and replay tools. The certification target remains the preserved v0.13 snapshot. The added appendix presents that experiment.

## Directory guide

| Directory | Contents |
|---|---|
| `literature/` | Referenced papers and books; `MISSING_PUBLICATIONS.md` lists cited publications absent from this folder. |
| `author_works/` | Indexed authored works, earlier manuscript PDFs and sources, plus the named neural calculation inputs. |
| `theorems/` | Fifteen theorem entries, with original source documents and amendments kept separate. Each theorem carries its references; `theorems/REFERENCES.md` collects the research bibliography. |
| `manuscript_source/` | Current TeX, bibliography, actual code listings, certification appendix and PIE authoring/compiler records. |
| `source/workspace/` | Copied source closure at its original relative layout, including PIE runtime, gremlin, quotient constructor, model files and the examined manuscript snapshot. |
| `certification/initial/` | Initial formal challenge and solution, original checking-method configuration, accepted exports and the subsequent Colosseum experiment. |
| `certification/whole_manuscript/` | Whole-source freeze, coverage ledger, thirty-one-clause translation, accepted thirty-clause face, raw compiler/checker returns and frozen software trials. |
| `certification/native_receipts/` | Copied native PIE execution/trial records, named by digest. |
| `dependencies/` | Lean release archive and licenses, pinned Mathlib and its eight package source archives, numerical Python package copies and retained research-source dependencies. |
| `reproduce/` | Portable setup, experiment replay and optional formal-source rebuild entry points. |
| `reproduction_runs/` | Fresh replay outputs, including the completed publication-folder recheck and any invalid wrapper attempts. |
| `manifests/` | File hashes, historical-location relocation map, dependency pins and packaging verification. |

## Actual verdicts

| Formal target | Original checking procedure |
|---|---|
| Initial nontrivial continuation proposition | Accepted by Lean paranoid, nanoda and Lean default kernel |
| Singleton quotient control, its own explicit proposition | Accepted by the same three kernels |
| Discharged thirty-clause mathematical face | Accepted by the same three kernels |
| Declared thirty-one-clause dossier | Rejected at axiom audit: `sorryAx`; independent kernels were not reached |

| Operational contestant | Trials | Laws |
|---|---:|---:|
| Standalone emitted quotient program | 3/8 | 3/10 |
| Singleton quotient control | 0/8 | 0/10 |
| Complete already-existing constructor | 8/8 | 10/10 |

The whole manuscript's verdict is **NOT_CERTIFIED_WITH_FORMALIZATION_GAPS**. The torus-interface proof translation is unfinished. The claim ledger separately identifies other untranslated mathematical claims, observations, hypotheses and authorial commitments. The complete constructor's eight passing trials are retained alongside that boundary.

The standalone program and the complete constructor are different contestants. The passing constructor was already present in the frozen sources; it was not repaired during certification. The singleton control proves a different proposition using the same checking method. These distinctions are part of the experimental result.

## Quick replication on Windows x64

Install [Git LFS](https://git-lfs.com/), then clone the repository. Archives and proof exports use LFS; `git lfs pull` retrieves their complete contents.

```powershell
git lfs install
git clone https://github.com/RKovaldins/PIE.git
cd PIE
git lfs pull
```

Use CPython 3.12. A local Lean installation can be supplied, or unpack the included official release. The numerical archive includes NumPy 2.5.3, SymPy 1.13.1 and mpmath 1.3.0 with their distribution metadata and licenses.

Run in this directory:

```powershell
py -3.12 reproduce/setup_dependencies.py --python --lean
py -3.12 reproduce/replay.py hashes
py -3.12 reproduce/replay.py trials
py -3.12 reproduce/replay.py formal --lean-bin local_tooling/lean-4.36.0-windows/bin --git-bin "C:/Program Files/Git/usr/bin"
```

Git for Windows supplies the original Comparator's `git`/`env` preflight utilities. If they are already on `PATH`, omit `--git-bin`. Other systems can install the versions in `dependencies/python/requirements.txt` and obtain the corresponding Lean release; the supplied formal replay wrapper currently targets Windows executable names.

`trials` uses the original copied runner, worker, constructor and PIE Verify implementation. Only input paths are relocated. The source oracle, authority, predicates and candidate code retain their frozen content. A worker crash aborts adjudication. Expected scores are 3/8, 0/8 and 8/8.

`formal` reads the preserved export pairs and generates relocated Comparator configurations. It invokes the unmodified `lake comparator`, unchanged axiom whitelist and three configured kernels. Expected outcomes are three acceptances and one `sorryAx` rejection. It retains the original no-sandbox warning: these Windows runs check our own exports and do not reproduce the Linux source-build sandbox.

Each replay creates a new directory under `reproduction_runs/`. Existing evidence is retained. PIE's resident backend, tunnel, Qwen models and an OpenCode installation are unnecessary for these deterministic certification replays.

## Rebuilding the formal sources

Rechecking supplied exports and rebuilding their source translations are separate entry points. Source rebuilding requires Mathlib's compiled dependencies, available either through its pinned cache or by compiling the included sources.

```powershell
py -3.12 reproduce/setup_dependencies.py --mathlib
# In local_tooling/mathlib-v4.36.0, with Lean 4.36.0 on PATH:
lake update
lake exe cache get
# Return to the publication directory:
py -3.12 reproduce/rebuild_formal.py --lean-bin local_tooling/lean-4.36.0-windows/bin --mathlib-root local_tooling/mathlib-v4.36.0
```

The included `lake-manifest.json` pins all package revisions. `lake update` may fetch Git metadata for unpacked source archives; use the pinned lock, not a newer library release. The Mathlib commit is `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Source archives for all eight locked packages are included. `lake exe cache get` downloads compiled artifacts; building those pinned sources is the alternative.

The rebuild helper copies the existing Lean sources to a fresh output directory, determines their local import order, compiles them, exports both broad targets using the original primitive target rules, and runs the same original Comparator. It preserves the unfinished torus proof and expected rejection. Original scripts and earlier compiler outputs are also retained under `certification/whole_manuscript/`.

To rebuild the manuscript, run `pdflatex -interaction=nonstopmode -halt-on-error dichotomy_of_a_multifaceted_holonomy.tex` twice from `manuscript_source/`. Its assets and bibliography are local. The PDF supplied here was built through PIE's PrepareManuscript → CompileManuscript path; the actual build records are in `manuscript_source/build_records/`.

## Evidence navigation

- `certification/initial/colosseum/RESULT.json` and `REPORT.md`: initial operational comparison.
- `certification/whole_manuscript/RESULT.json`: authoritative whole-source stopping verdict.
- `certification/whole_manuscript/CLAIM_COVERAGE.json`: coverage of all 49 manuscript claim records.
- `certification/whole_manuscript/original_checker_runs/run_001/`: broad challenge/solution exports, configurations, stdout and stderr.
- `certification/whole_manuscript/trial_runs/run_002/`: valid frozen-source worker executions and generated products.
- `certification/whole_manuscript/TRIAL_VALIDITY.json`: separates the invalid apparatus attempt from the valid run.
- `certification/initial/colosseum/{FROZEN,VACUOUS,RECONSTRUCTING}_VERIFICATION_RESULT.json`: native Colosseum, laws, recoverability and matched-Hessian readouts.
- `certification/whole_manuscript/frozen/`: original immutable objects, their source identities and exact snapshots.

Earlier initial top-level records include a superseded interpretation-binding gate. Its files remain historical evidence; the operative experiment reported in Appendix E is the fixed Colosseum comparison and whole-source run identified above.

The replay entry points resolve bundled inputs from repository-relative paths. Original certification records are retained under `certification/`.

Third-party licenses accompany their copied sources and distributions. See `dependencies/SOFTWARE_DEPENDENCIES.json` for implementation and environment pins. This local publication assembly does not publish or license third-party material anew.
