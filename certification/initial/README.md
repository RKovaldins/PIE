# Cognition claim certification experiment

Read `REPORT.md` for the argument and actual results. The original manuscript and RH sources are preserved.

The project uses the official Lean 4.36.0 Windows toolchain, including the independent kernels configured in the recovered RH checking method. `_tooling` is ignored by Git. The source-download manifest records its release digest.

From this directory, using a Python interpreter:

```powershell
python build_model.py
python run_lean_certification.py
python run_minimal_certification.py
python run_claim_controls.py
python run_statement_control.py
```

`bootstrap_verification_sources.py` downloads the original checking sources and the official toolchain archive. This workstation's toolchain is extracted under `_tooling/lean-4.36.0-windows`. Git for Windows supplies `which` and `env` for the current Lake preflight. The Windows runs use the documented no-sandbox option on this project's inert exports; the Linux isolation step remains a separately recorded environment difference.

To repeat just the claim-admission return against an existing actual certificate:

```powershell
python certify_claim.py --claim COGNITION_CLAIM.json --formal-certificate lean_runs/minimal_001/FORMAL_CERTIFICATION.json
```

Each formal run retains its own outputs. `CURRENT_MINIMAL_RUN.json` identifies the latest source-matched export run. `certify_claim.py` checks current byte bindings before reusing a formal certificate. The positive scoped case, the unbound interpretation and altered-input controls are separate readouts.
