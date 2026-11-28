# Install PIE

Current plugin release: **0.1.0+release.20261128.1**.

Download [PIE_plugin_20261128_01.zip](PIE_plugin_20261128_01.zip) and its [SHA-256 sidecar](PIE_plugin_20261128_01.zip.sha256). The archive contains the current installed runtime, model payload, Codex and OpenCode adapters, tools, hooks, skills and receiver setup. Its compressed size is about 1.41 GB; the extracted payload occupies about 1.91 GB before dependency installation.

The extraction directory, research workspace, private data directory and Python interpreter need path.

Original PIE code and associated documentation are [MIT licensed](../LICENSE). [DEPENDENCIES.md](DEPENDENCIES.md) and [DEPENDENCIES.json](DEPENDENCIES.json) retain the bundled components, Python dependency graph, document packs, external tools, conditional solver extras and model hashes. [Third-party notices](third_party_notices/) preserve their separate licences and attribution.

## Windows setup

Install CPython 3.12 x64, uv/uvx and the host application you intend to use. Extract the archive, then open PowerShell in its directory containing `setup.py`.

```powershell
Get-FileHash ../PIE_plugin_20261128_01.zip -Algorithm SHA256
py -3.12 ./setup.py verify
py -3.12 ./setup.py configure --repository-root "C:/Research/My field" --data-root "C:/PIE data"
py -3.12 ./setup.py start
py -3.12 ./setup.py register
```

Compare the first command's digest with the sidecar; adjust its archive location as needed. Configuration creates a fresh workspace when the selected directory is absent. A preexisting workspace must contain `PIE_v2.0`. Installation downloads pinned Python dependencies and Serena; a working runtime can instead be supplied through `--reuse-python` and `--serena`.

`register` adds the local Codex marketplace. Install PIE Host Runtime in Codex, approve its hooks and restart Codex. The archive's `PIE_INSTALL_INSTRUCTIONS_v0_2.md` also describes the OpenCode adapter, shared Serena ownership and optional tools. Keep the extracted payload in place after configuration; use a fresh extraction and configuration when moving the installation.

Agent delegation and model-worker invocation require an explicit user request. The optional browser tunnel uses the receiver's own identity and credentials.

## Release certificate

[RELEASE.json](RELEASE.json) identifies the parent and distribution hashes. [RELOCATION_WITNESS.json](RELOCATION_WITNESS.json) records the parent release's extraction, configuration and live MCP check at paths with spaces and independently selected workspace/data roots. [PACKAGING_WITNESS.json](PACKAGING_WITNESS.json) binds this licensed successor to that parent and verifies that every runtime and model member retains its hash.

To repeat that bounded witness with an existing runtime Python and Serena executable:

```powershell
python ./verify_receiver.py --archive ./PIE_plugin_20261128_01.zip --work "C:/Release checks/PIE trial" --serena "C:/path/to/serena.exe"
```

Use a new `--work` directory. The witness starts and stops its own isolated PIE backend, reads status and operation metadata through MCP, and checks the configured bundle's hashes. It invokes no agent or model worker and leaves the shared Serena service alone.

The publication's certification experiment retains its frozen source snapshots and original verdicts. This directory supplies the current installable plugin independently of that experiment.
