# Luxor session shape and file API (2026-11-24)

Read from live probe sessions of the internal workspace on 2026-11-24 and from the control-plane and data-plane
messages decoded from the SDK's serialized protobuf descriptors (the SDK was read as data, not run).

- Default session: 2 vCPU, 4096 MiB memory, 5 GiB root disk, user `tenki`, home `/home/tenki`, `sudo` available.
- Control plane: Connect-RPC over JSON at `https://api.luxor.ai/tenki.sandbox.v1.SandboxService/<Method>`, Bearer
  `lx_` key. `metadata` is a JSON object; tags are at most 20, each at most 32 characters; `ListSessions` filters by
  tags only.
- Data plane: Connect over HTTP/2 with envelope streaming on a workspace host (`*.us.sb.tenki.sh`), authenticated by a
  per-session credential minted by `CreateSessionCredential` (valid about 15 minutes).
- The file calls (`Stat`, `List`, `Mkdir`, `WriteFile`, `ReadFileStream`, `WriteFileStream`) reach only
  `/home/tenki`; a path elsewhere is refused. The package reads other paths with `cat` through `Run` and writes them
  by staging under `/home/tenki/.sps-stage` and moving the file. A streaming write without `mode` leaves the file at
  mode 0000.
- `Run` ends only the command's own process at its timeout and leaves the command's children running; the package
  starts the command in its own process group and ends the group.
- `PauseSession` and `ResumeSession` repeat without error and keep files and memory, including running processes.
- No per-session cost or usage field exists in any message (see `2026-11-24-list-price-page.md`).
