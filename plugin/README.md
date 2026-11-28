# Install PIE

Current plugin release: **0.1.0+release.20261128**.

Download [PIE_plugin_20261128.zip](PIE_plugin_20261128.zip) and its [SHA-256 sidecar](PIE_plugin_20261128.zip.sha256). The archive contains the current installed runtime, model payload, Codex and OpenCode adapters, tools, hooks, skills and receiver setup. Its compressed size is about 1.41 GB; the extracted payload occupies about 1.91 GB before dependency installation.

The extraction directory, research workspace, private data directory and Python interpreter are receiver bindings. Choose your own paths. The author's user name, drive and development checkout are unnecessary.

## Windows setup

Install CPython 3.12 x64, uv/uvx and the host application you intend to use. Extract the archive, then open PowerShell in its directory containing `setup.py`.

```powershell
Get-FileHash ../PIE_plugin_20261128.zip -Algorithm SHA256
py -3.12 ./setup.py verify
py -3.12 ./setup.py configure --repository-root "C:/Research/My field" --data-root "C:/PIE data"
py -3.12 ./setup.py start
py -3.12 ./setup.py register
```

Compare the first command's digest with the sidecar; adjust its archive location as needed. Configuration creates a fresh workspace when the selected directory is absent. A preexisting workspace must contain `PIE_v2.0`. Installation downloads pinned Python dependencies and Serena; a working runtime can instead be supplied through `--reuse-python` and `--serena`.

`register` adds the local Codex marketplace. Install PIE Host Runtime in Codex, approve its hooks and restart Codex. The archive's `PIE_INSTALL_INSTRUCTIONS_v0_2.md` also describes the OpenCode adapter, shared Serena ownership and optional tools. Keep the extracted payload in place after configuration; use a fresh extraction and configuration when moving the installation.

Agent delegation and model-worker invocation require an explicit user request. The optional browser tunnel uses the receiver's own identity and credentials.

## Release evidence

[RELEASE.json](RELEASE.json) identifies the installed parent and distribution hashes. [RELOCATION_WITNESS.json](RELOCATION_WITNESS.json) records the extraction, configuration and live MCP check at paths with spaces and independently selected workspace/data roots. Existing Python dependencies were reused for that witness. A new machine's dependency installation and complete research workflow remain separate checks.

To repeat that bounded witness with an existing runtime Python and Serena executable:

```powershell
python ./verify_receiver.py --archive ./PIE_plugin_20261128.zip --work "C:/Release checks/PIE trial" --serena "C:/path/to/serena.exe"
```

Use a new `--work` directory. The witness starts and stops its own isolated PIE backend, reads status and operation metadata through MCP, and checks the configured bundle's hashes. It invokes no agent or model worker and leaves the shared Serena service alone.

The publication's certification experiment retains its frozen source snapshots and original verdicts. This directory supplies the current installable plugin independently of that historical experiment.
