# Install PIE

Current plugin release: **0.1.0+release.20261128.2**.

Download [PIE_plugin_20261128_02.zip](PIE_plugin_20261128_02.zip) and its [SHA-256 sidecar](PIE_plugin_20261128_02.zip.sha256). The archive contains the current installed runtime, model payload, Codex and OpenCode adapters, tools, hooks, skills and receiver setup. The archive is about 1.4 GB; the extracted payload is about 1.9 GB before dependency installation.

The extraction directory, research workspace, private data directory and Python interpreter need path.

Original PIE code and associated documentation are [MIT licensed](../LICENSE). [DEPENDENCIES.md](DEPENDENCIES.md) and [DEPENDENCIES.json](DEPENDENCIES.json) retain the bundled components, Python dependency graph, document packs, external tools, conditional solver extras and model hashes. [Third-party notices](third_party_notices/) preserve their separate licences and attribution.

## Windows setup

Install CPython 3.12 x64, uv/uvx and the host application you intend to use. Extract the archive, then open PowerShell in its directory containing `setup.py`.

```powershell
Get-FileHash ../PIE_plugin_20261128_02.zip -Algorithm SHA256
py -3.12 ./setup.py verify
py -3.12 ./setup.py configure --repository-root "C:/Research/My field" --data-root "C:/PIE data"
py -3.12 ./setup.py start
py -3.12 ./setup.py register
```

Compare the first command's digest with the sidecar; adjust its archive location as needed. Configuration creates a fresh workspace when the selected directory is absent. A preexisting workspace must contain `PIE_v2.0`. Installation downloads pinned Python dependencies and Serena; a working runtime can instead be supplied through `--reuse-python` and `--serena`.

`register` adds the local Codex marketplace. Install PIE Host Runtime in Codex, approve its hooks and restart Codex. The archive's `PIE_INSTALL_INSTRUCTIONS_v0_2.md` also describes the OpenCode adapter, shared Serena ownership and optional tools. Keep the extracted payload in place after configuration; use a fresh extraction and configuration when moving the installation.

Agent delegation and model-worker invocation require an explicit user request. The optional browser tunnel uses the receiver's own identity and credentials.

## Use PIE from a second computer through an MCP tunnel

In this setup the Windows PC runs PIE, owns the workspace files and runs the
tunnel client. The Linux PC uses the connected PIE app. Keep the Windows PC
awake with PIE and the tunnel running throughout the demo.

### On the Windows host

1. Start the configured PIE installation and call `pie_status`
   locally. Confirm that it reports ready.
2. Reuse the existing PIE tunnel profile if one is configured. To set up a new
   profile, follow the [OpenAI Secure MCP Tunnel guide](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels).
   Associate the tunnel with the intended ChatGPT workspace, and with the
   Platform organization if Codex will connect directly. Use the working PIE
   MCP gateway on the host as the local upstream. For the installed stdio entry,
   use the configured plugin's `pie-host-runtime` entry in `.mcp.json` with its
   command, arguments, working directory and environment.
3. Start the profile through its existing startup helper. For a manually managed
   profile, open PowerShell in the tunnel client's folder and run the following
   with your configured profile name and runtime credential available to the
   client. Keep the runtime credential on the host.

```powershell
.\tunnel-client.exe doctor --profile YOUR_PROFILE --explain
.\tunnel-client.exe run --profile YOUR_PROFILE
```

Confirm the client is healthy and polling before testing from Linux.

### On the Linux client

1. Open ChatGPT in the same workspace and select the existing PIE app. For the
   initial connection, a workspace member with permission can open **Plugins**,
   choose **Add custom MCP server**, set **Connection** to **Tunnel**, and
   select the host's tunnel. Use the authentication required by the gateway.
2. Call `pie_status` through that app. A successful response verifies the
   remote MCP connection. This browser path requires only a browser and access
   to the app on Linux.
3. To use Linux Codex directly, select the authorized tunnel-backed MCP target
   exposed to its Platform organization and repeat `pie_status` there. The
   host still runs the tunnel client.

### Show that the workspace is live

1. On Windows, create a small uncommitted file in the project, such as
   `reports/tunnel-demo.json` containing `{"marker":"first"}`. From
   Linux, ask the connected PIE app to read that exact host-side path through a
   source-bound read. Use a file within the project scope authorized for the
   demo.
2. Change the marker on Windows and bind the updated file again. Read it from
   Linux. Seeing the new value before any commit or sync demonstrates that Linux
   is reading the host workspace live.
3. Read the host's worklog the same way. To show PIE-tracked activity, query
   `pie_project_state` for a known project ID and `pie_agent_status` for a
   known agent binding and owner. Use a project with an existing recorded
   claim or agent binding for this part of the demo.

If the remote call fails, check whether the Windows client is healthy and
polling, then check the app's workspace and the tunnel association. Repeat the
remote `pie_status` call before relying on a file read.

## Release certificate

[RELEASE.json](RELEASE.json) identifies the current distribution and installed parent. [REBINDING_WITNESS.json](REBINDING_WITNESS.json) records complete source/shipped coverage, regression results and actual fresh-MCP returns. [RELOCATION_WITNESS_v0_2.json](RELOCATION_WITNESS_v0_2.json) records extraction and execution at independently selected paths. The earlier relocation and packaging witnesses remain records of the earlier release.

Every shipped tool script now has a `<module>::REBIND` operation. Bind current inputs, output paths, data parameters and source-backed readouts while retaining its existing code body and declared workflow. The full cross-lane composition still executes freeze, transport, comparator audit and Hessian. See [the binding notation and examples](MODULAR_TOOL_BINDINGS.md), [updated source and skills](source/) and [the executable MCP witness](verify_rebinding.py).

To repeat that bounded witness with an existing runtime Python and Serena executable:

```powershell
python ./verify_receiver.py --archive ./PIE_plugin_20261128_02.zip --work "C:/Release checks/PIE trial" --serena "C:/path/to/serena.exe"
```

Use a new `--work` directory. The witness starts and stops its own isolated PIE backend, reads status and operation metadata through MCP, and checks the configured bundle's hashes. It invokes no agent or model worker and leaves the shared Serena service alone.

The publication's certification experiment retains its frozen source snapshots and original verdicts. This directory supplies the current installable plugin independently of that experiment.
