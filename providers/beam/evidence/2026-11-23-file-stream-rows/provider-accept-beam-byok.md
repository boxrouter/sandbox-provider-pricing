# provider-accept: beam byok on local

verdict: **incomplete** — run `qa-20261123T143434Z-08ef20` against `http://127.0.0.1:18030/api/v1` (2026-11-23T14:34:34.624572+00:00 – 2026-11-23T14:42:02.079493+00:00)

| check | status | detail |
| --- | --- | --- |
| `canaries` | refused | Not applicable: beam is a registered provider, and the platform canaries read the INTERNAL accounts of the providers in provider_access (the platform nightly). (1s) |
| `f7.python-workflow` | pass |  (52s; $0.0500; sandboxes: 01a208d4-8e29-8001-9345-856b3e465da0, 01a208d4-8e29-8001-9345-856b3e465da0, 01a208d5-5038-8001-8840-a6a63ce12459, 01a208d5-5038-8001-8840-a6a63ce12459) |
| `r17.bad-command` | pass |  (2s; $0.0050; sandboxes: 01a208d5-56bf-8001-bd9e-681b2ca887e8, 01a208d5-56bf-8001-bd9e-681b2ca887e8) |
| `r17.command-timeout` | pass |  (5s; $0.0080; sandboxes: 01a208d5-5ecc-8001-9af1-4dbfaf4f4da7, 01a208d5-5ecc-8001-9af1-4dbfaf4f4da7) |
| `r17.concurrent-destroy` | refused | Cloud's matcher reports beam's declaration offers no processes (request id 01a208d5-703a-70d1-a510-fe6ef69cc291, code no_eligible_route). (1s; $0.0050) |
| `r17.disk-full` | pass |  (3s; $0.0050; sandboxes: 01a208d5-7480-8001-9b98-6fa4b095b184, 01a208d5-7480-8001-9b98-6fa4b095b184) |
| `r17.egress-denied` | pass |  (2s; $0.0050; sandboxes: 01a208d5-7eb7-8001-8ea3-bad7c2e413d4, 01a208d5-7eb7-8001-8ea3-bad7c2e413d4) |
| `r17.exec-after-destroy` | pass |  (2s; $0.0050; sandboxes: 01a208d5-86da-8001-8fa5-70e1f432a524, 01a208d5-86da-8001-8fa5-70e1f432a524) |
| `r17.exec-while-paused` | refused | Cloud's matcher reports beam's declaration offers no pause_resume (request id 01a208d5-8ea5-7d33-b3e6-5987d5b4db36, code no_eligible_route). (1s; $0.0050) |
| `r17.lifetime-ends-mid-command` | pass |  (302s; $0.0050; sandboxes: 01a208d5-92ed-8001-9d61-9313935bc90a, 01a208d5-92ed-8001-9d61-9313935bc90a) |
| `r17.missing-file` | pass |  (2s; $0.0050; sandboxes: 01a208da-2d67-8001-8a27-ccd36fd5940e, 01a208da-2d67-8001-8a27-ccd36fd5940e) |
| `r17.out-of-memory` | pass |  (2s; $0.0050; sandboxes: 01a208da-341c-8001-b740-c299d633efd6, 01a208da-341c-8001-b740-c299d633efd6) |
| `r2a.commands` | pass |  (4s; $0.0100; sandboxes: 01a208da-3ce9-8001-87ad-95afc49b585e, 01a208da-3ce9-8001-87ad-95afc49b585e) |
| `r2a.destroy-list-settles` | pass |  (2s; $0.0050; sandboxes: 01a208da-4da1-8001-a41c-b83a948500bc, 01a208da-4da1-8001-a41c-b83a948500bc) |
| `r2a.file-transfer-streams` | refused | beam: the deployment's sandbox file transfer switch is off: {'code': 'unsupported_feature', 'fix': 'Sandbox file upload and download are turned off for this deployment. For large files, use a volume.', 'message': 'Sandbox file upload and download are not enabled. Fix: Sandbox file upload and download are turned off for this deployment. For large files, use a volume.', 'request_id': '01a208da-51ed-7aec-9a37-0fe042cd32b2', 'outcome': 'not_started', 'retry': 'after_fix', 'retry_after_seconds': None, 'doc_url': 'https://boxrouter.ai/docs/error-codes#unsupported_feature', 'operation_id': None, 'owner': 'caller', 'provider': None, 'provider_code': None, 'native_code': None, 'native_status': None, 'native_message': None, 'details': {}} (request id 01a208da-51ed-7aec-9a37-0fe042cd32b2, code unsupported_feature). (1s; sandboxes: 01a208da-51dc-8001-b27b-0c151a4ec625, 01a208da-51dc-8001-b27b-0c151a4ec625) |
| `r2a.file-transfers` | refused | beam: the deployment's sandbox file transfer switch is off: {'code': 'unsupported_feature', 'fix': 'Sandbox file upload and download are turned off for this deployment. For large files, use a volume.', 'message': 'Sandbox file upload and download are not enabled. Fix: Sandbox file upload and download are turned off for this deployment. For large files, use a volume.', 'request_id': '01a208da-55db-73ab-9e31-7b9aefc1e0d3', 'outcome': 'not_started', 'retry': 'after_fix', 'retry_after_seconds': None, 'doc_url': 'https://boxrouter.ai/docs/error-codes#unsupported_feature', 'operation_id': None, 'owner': 'caller', 'provider': None, 'provider_code': None, 'native_code': None, 'native_status': None, 'native_message': None, 'details': {}} (request id 01a208da-55db-73ab-9e31-7b9aefc1e0d3, code unsupported_feature). (2s; sandboxes: 01a208da-55d2-8001-8dff-ed0d4639b8c1, 01a208da-55d2-8001-8dff-ed0d4639b8c1, 01a208da-59ab-8001-9881-3c23f574b292, 01a208da-59ab-8001-9881-3c23f574b292) |
| `r2a.files` | pass |  (60s; $0.0500; sandboxes: 01a208da-5f59-8001-a692-b50a19503854, 01a208da-5f59-8001-a692-b50a19503854) |
| `r2a.lifecycle` | pass |  (1s; $0.0050; sandboxes: 01a208db-4b6e-8001-86a6-d50d4b47b756, 01a208db-4b6e-8001-86a6-d50d4b47b756) |
| `r2a.processes` | refused | Cloud's matcher reports beam's declaration offers no processes (request id 01a208db-4fdf-7fcc-9319-251e2210e2ca, code no_eligible_route). (1s) |
| `r2a.terminals` | refused | Cloud's matcher reports beam's declaration offers no terminal (request id 01a208db-5275-7008-8ae4-4f5e427bb670, code no_eligible_route). (1s) |
| `r3.env-config` | provider-independent | TypeScript SDK reads its configuration |
| `r3.error-request-id` | provider-independent | the TypeScript SDK error carries the request id |
| `r3.esm-cjs` | provider-independent | the TypeScript SDK loads as ESM and CommonJS |
| `r3.files-binary` | provider-independent | TypeScript SDK file encoding |
| `r3.journey` | pass |  (1s; $0.0100; sandboxes: 01a208db-5551-8001-af0e-bec417a5d848) |
| `r3.processes` | provider-independent | TypeScript SDK process streams |
| `r8.forced-fallback` | blocked | requires accounts: QA_ACCOUNTS_STACK is not set (not the accounts stack); run `QA_NIGHTLY_PROVIDERS=beam scripts/nightly.sh f7.python-workflow 'r2a.*' 'r3.*' 'r8.*' 'r17.*' canaries` and pass --report |
| `r8.key-whoami` | blocked | requires accounts: QA_ACCOUNTS_STACK is not set (not the accounts stack); run `QA_NIGHTLY_PROVIDERS=beam scripts/nightly.sh f7.python-workflow 'r2a.*' 'r3.*' 'r8.*' 'r17.*' canaries` and pass --report |
| `r8.no-fallback` | provider-independent | the router refuses a request that names a provider, without falling back |
| `r8.payer-boundary` | provider-independent | the router's payer boundary between managed and provider keys |
| `r8.provider-keys` | provider-independent | Cloud's provider-account routes (test, rotate, disconnect) |
| `r8.provider-keys-cli` | provider-independent | the CLI drives Cloud's provider-account routes (add, rotate, remove) |
| `r8.provider-keys-sdk` | provider-independent | the SDKs drive Cloud's provider-account routes (add, rotate, remove) |
| `r8.real-key-setting` | blocked | requires accounts: QA_ACCOUNTS_STACK is not set (not the accounts stack); run `QA_NIGHTLY_PROVIDERS=beam scripts/nightly.sh f7.python-workflow 'r2a.*' 'r3.*' 'r8.*' 'r17.*' canaries` and pass --report |
| `r8.real-key-setting-cli` | blocked | requires accounts: QA_ACCOUNTS_STACK is not set (not the accounts stack); run `QA_NIGHTLY_PROVIDERS=beam scripts/nightly.sh f7.python-workflow 'r2a.*' 'r3.*' 'r8.*' 'r17.*' canaries` and pass --report |
| `cleanup` | pass | zero leaks through Cloud: every sandbox labelled with the run is destroyed, read back from Cloud's listing (beam is registered; it has no native checker) |
