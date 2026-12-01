# Reproduce the November 28 release disclosure

Source commit `1feb74ed718a055c202f6ddc56cffb2217deb218` contains the published release described in the [plugin README](https://github.com/RKovaldins/PIE/blob/1feb74ed718a055c202f6ddc56cffb2217deb218/plugin/README.md). The Windows receiver witness uses an existing Python runtime and Serena executable. Use Python 3.12 with the [release dependencies](https://github.com/RKovaldins/PIE/blob/1feb74ed718a055c202f6ddc56cffb2217deb218/plugin/DEPENDENCIES.json).

Clone PIE with Git LFS, then download the release asset. To fetch this asset individually, clone with LFS smudging disabled and run the following in the checkout:

```text
git lfs pull --include="plugin/PIE_plugin_20261128_02.zip" --exclude=""
```

From the review folder, run this command with paths you choose. Both `--work` and `--output` are new directories.

```text
python release-witness/disclose.py --archive "C:/public-pie/plugin/PIE_plugin_20261128_02.zip" --serena "C:/tools/serena.exe" --public-repo "C:/public-pie" --work "C:/synthetic-pie" --output "C:/public-evidence"
```

The disclosure runner verifies the LFS object digest and runs the pinned upstream `verify_receiver.py`. That script extracts the archive, runs receiver configuration, starts a loopback backend on the synthetic roots, and executes the packaged verification witness. The runner then starts the same isolated installation for a fresh MCP inventory and two exact readout comparisons. Stop/start occurs only against the synthetic backend. Hook and skill records are declarations. The desktop app's global registration is outside this exercise.

The disclosure directory records these artifacts:

- `installed-files.json` contains installation-relative paths, byte counts, and SHA-256 hashes for the extracted and configured release tree.
- `registered-components.json` contains the live MCP tool names and the installed MCP, hook, and skill declarations.
- `installation-configuration.json` contains sanitized generated configuration. Markers such as `<INSTALL>` and `<WORK>` identify different roots without reporting host paths.
- `public-source-mappings.json` contains Git-blob matches to the pinned public tree. Unmatched files remain identified by their installed SHA-256 and the enclosing archive digest.
- `runtime-evidence.json` contains the upstream witness result, observed runtime status, and a synthetic readout trace. `SemanticPacketProposal` is described through the live registry. The exercised cognition example uses deterministic readouts and the separate controller replay in the parent folder.
- `representative-execution-trace.json` records the four actual stages of the packaged comparison, their output hashes, and the final verdict.

In the recorded run, the bundled witness passed verification for 1,494 files. The full configured extraction inventory contains 1,760 files. The installed gateway reported 28 MCP tools, and the installed operation catalogue lists 1,797 operation identities. The synthetic sources agree under the three-coordinate readout. Under the expanded readout, their fourth coordinate differs by `3`. The published quotient controller is supplied in the parent replay, and is absent from the current installable release.

Configuration and execution logs in `--work` are local verification artifacts. The disclosure files are the shareable exports.
