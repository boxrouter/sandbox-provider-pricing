# Luxor: the 1 GiB file rows, from an AWS test server (2026-11-24)

`tester-files-1gib-from-test-server.json`: the SPS tester (`sandbox-provider-spec test luxor`, spec 0.5.103,
`sps-provider-luxor` 0.1.0 installed from wheels on an AWS test server, us-east-1, with the INTERNAL key read by
the server's own role) against the internal Luxor workspace, with `file_stream_large=true`:

| Row | Result | Time |
| --- | --- | --- |
| `files.stream.v1.write.1gib` | passed | 104.0 s |
| `files.stream.v1.read.1gib` | passed | 79.3 s |
| `contract.files_1gib_roundtrip` | passed | 189.0 s |

The server's installed wheel is not a git checkout, so the report's `revision` is the null id: it is evidence of
the run, not a declaration report. The 5 GiB rows are not claimed (`limits.file_bytes` is 1 GiB).

An earlier run of the same two stream rows from the home link (2026-11-24, 6 min and 5 min, both passed) broke the
rule that heavy transfers run from a server and is not cited.
