# Follow-up — 2026-12-23 (PR #238 merged; post-merge Windows build queued)

- PR [#238 — bound Xianyu backup restore size and row counts](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/238) passed candidate Mainland Windows [#735](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51232389491), event `pull_request`, head `e0485027a9e26c6acd4441f44943fc5fafc04583`. Full REST jobs endpoint reports **48/48 successful, zero failed**. Xianyu profit job `158248714316`: **172 tests passed in 2.69s**, `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0), standalone delivery ZIP uploaded. PR #238 squash-merged as `55c74393e33e2b504c389dc5742416e9b4331284`.
- Main HEAD after merge: `55c74393e33e2b504c389dc5742416e9b4331284`. Post-merge Mainland Windows [#736](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51319539744) and ABE [#680](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51319539637) were queued at the time of this checkpoint; no post-merge customer package is available yet. Do not relabel Main #732 artifacts as built from the new HEAD.
- Immediately preceding main Mainland Windows [#732](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51232068807), head `4e251452f395ee3357587435cdd2499f3022d5c6`, completed **48/48 successful jobs**. Xianyu profit job `158247643040`: **170 tests passed in 1.50s**, `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test exit 0. Main #732 artifacts: customer package `17621645955` (774,997,107 bytes), manifest `17619184921` (5,101 bytes), group parts 01–08: `17619249462`, `17619818597`, `17619688757`, `17620198220`, `17620217977`, `17620417571`, `17620123229`, `17620736802`. The manifest was downloaded and inspected: archive 774,775,921 bytes, SHA256 `ed55c7b764d9a044820b2a794587d986cbd8a07f1f732428f69e13770f8e03af`, CRC marked passed, 100 entries / 98 files / 47 EXEs / 47 manuals, all timestamped 2026-12-23 02:56:36 UTC. The full customer ZIP has **not** been downloaded/reconstructed in this checkpoint, so ZIP contents/CRC are manifest claims, not independent full-archive verification.
- Main #732 package catalog in the manifest: A Office 5 / ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. These remain suggested prices, not confirmed sales.
- ABE [#679](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51262080787) on pre-merge main completed build/deploy 2/2 successfully; Pages artifact `17631359984`. Post-merge ABE #680 was queued; no test count is claimed for #680.
- PR #238 hardens restore by limiting input to 50 MiB, bounding actual bytes read, rejecting more than 100,000 rows before replacing the current ledger, preserving SHA256/schema/duplicate checks, and adding regression tests plus Chinese safety documentation.
- Authorization remains **PENDING FINAL ACCEPTANCE**. The embedded public key in `src/license.py` and `config/mainland_license_public_key.pem` are still known to differ; no seller private key was accessed, requested, generated, guessed or replaced. Genuine Windows GUI license issue/activation/restart and real-user backup/restore acceptance remain incomplete.

---

# Follow-up — 2026-12-23 (post-PR #237 main build in progress; PR #238 opened)

- Post-merge main Mainland Windows [#732](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51232068807), head 4e251452f395ee3357587435cdd2499f3022d5c6, is still running. At latest inspection: 18/30 jobs succeeded, 9 in progress, 3 queued, zero failures. The Xianyu profit job 158247643040 completed successfully: 170 tests passed in 1.50s, SELF_TEST_OK, PyInstaller 6.22.3, frozen EXE self-test exit 0, and standalone ZIP creation succeeded. Individual profit artifact 17619414411 was downloaded and inspected: outer ZIP CRC OK, 2 entries (EXE + delivery ZIP), 29,623,633 bytes, SHA256 e833d9327f2b62a298fd7dc4f121db31824751ec8bef0d1baf3bf966688f10cb. Inner delivery ZIP CRC OK, 3 files (EXE, README, Chinese manual 27), 14,805,917 bytes, SHA256 251920c107c7c913b773071e6e689a37662235e225d010af9d3d66dc0233dd70; EXE SHA256 9107268cb7f338b6a62b8b9e4fa191634a93c84ffee1dbe4f4d7b9cdc38beb5b. This is an individual product artifact, not the full customer package.
- Post-merge ABE [#678](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51232068766) completed successfully: build/deploy 2/2, 1,219 tests passed in 5.28s, business engine and both product factories succeeded. Pages artifact 17618834694, 47,518 bytes, digest sha256:f85b942549f79421c4ef8d7a3e2830b873c77efe558e4b34903201c4365b6084.
- New [PR #238](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/238) bounds backup restore to 50 MiB and 100,000 records, with bounded actual reads and atomic-rejection tests. Candidate Mainland Windows [#733](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51232189370) is queued/in progress (4 running, 26 queued at latest inspection); do not merge until all 30 jobs, 170+ Xianyu tests, source self-test, PyInstaller and frozen EXE self-test pass.
- Full post-merge main customer package and manifest have not yet appeared in #732. Do not treat the older Main #723 package or the PR #731 candidate as the current package for main 4e251452.
- Release remains PENDING FINAL ACCEPTANCE; seller-key mismatch and genuine Windows GUI/activation/restart remain outstanding.

---

# Automation checkpoint — 2026-12-23 (CSV formula guard merged; bounded backup restore PR in validation)

- Main HEAD: 4e251452f395ee3357587435cdd2499f3022d5c6, squash merge of [PR #237](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/237). PR #237 includes the CSV formula guard fix and order-independent SKU CSV regression assertion. Candidate Mainland Windows [#731](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51049167498), head 4462f6db1e6f1a452f2fff0ab027a123ed6599fe: 30/30 jobs succeeded, Xianyu profit job 157616594451 passed regression tests, source self-test, standard PyInstaller EXE build, frozen EXE self-test and standalone ZIP creation. Candidate package artifacts are not a post-merge main release.
- PR #235 candidate Mainland Windows [#730](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/50958055210) concluded failure. PR #237 corrected the SKU CSV assertion to compare values independent of output sort order and reran the full matrix successfully. PR #237 merged as 4e251452f395ee3357587435cdd2499f3022d5c6; #232, #234 and #235 are superseded and should not be merged independently.
- Latest ABE scheduled run [#677](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51194375361) on main 0577ccd4: build/deploy 2/2 succeeded, test step passed, artifact 17604153140 (47,528 bytes; digest sha256:242ab21eccb77a8bd1fb6e9beabd876852c2e87db64fe7b453967fc23404fe9d). This run predates PR #237 merge. ABE push run [#672](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/50716902322) also succeeded 2/2.
- Latest verified main Windows customer package remains Main #723 on older product commit 3ec8d3a042acbdc939787b7e32ca0d6317eddc62, customer artifact 17342179284, manifest 17343135873; it is not a package for current main 4e251452. Post-merge main Windows package verification is still pending.
- New PR work: bounded backup restore size/row limits are being added on a separate branch. Seller-key mismatch and genuine Windows activation/restart acceptance remain unresolved. Status: PENDING FINAL ACCEPTANCE.

---

# Automation checkpoint — 2026-12-22 (CSV formula safety fix in review)

- Main HEAD at inspection: `0577ccd4da1c0bb6def032e265c18cf89ccde226`. Open PRs: #232 (formula-injection guard), #233 (release checkpoint), #234 (repair test fixture indentation). PR #234 Mainland Windows #728 failed in the Xianyu profit job: **168 passed, 2 failed**. The log shows the round-trip assertion expected the BOM to disappear after the protective apostrophe, and the SKU summary test expected original leading whitespace although row normalization strips it. PR #232 Mainland Windows #727 failed during test collection with an `IndentationError` at `tests/test_mainland_xianyu_profit.py:106`. Neither PR is merge-ready.
- New [PR #235](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/235), head `fbdc2b915fdc2ee52c209a970a2cf25d0db83b07`, hardens `_safe_csv_text` to inspect past Unicode whitespace and leading BOM while preserving the original SKU string after a protective apostrophe. Regression tests assert normalized values and the BOM-preserving output. `docs/XIANYU_CSV_FORMULA_SAFETY.md` documents the export behavior and import caveat. Its fresh Mainland Windows matrix has not yet appeared in the Actions query; do not merge until it completes.
- Main release evidence remains Main #723 / commit `3ec8d3a042acbdc939787b7e32ca0d6317eddc62` as recorded below; this is the latest verified Windows package in the ledger, not a package built from the newer documentation HEAD. Do not label it a build of current HEAD `0577ccd4...`.
- ABE scheduled run [#675](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/50937007550) on current main HEAD: build/deploy **2/2 succeeded**; Pages artifact `17494744166`, digest `sha256:3919b38367ae54cecbef4a906371d9830775997377b306fa0e3837f2000493d0`. ABE test step succeeded; the run logs/artifact need further content inspection before claiming the artifact payload was independently validated.
- License mismatch remains: embedded key in `src/license.py` DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; configured key in `config/mainland_license_public_key.pem` DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. No private key accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI/data/backup acceptance and seller-key match plus real activation/restart remain outstanding.
- Release status: **PENDING FINAL ACCEPTANCE**.

---

# Release checkpoint — 2026-12-20 (Main #723; PR #227 merged; customer package independently reconstructed)

- Current main HEAD: `3ec8d3a042acbdc939787b7e32ca0d6317eddc62`, merge result containing the SKU after-sales order-rate and desktop summary feature. The after-sales rate counts unique order IDs per SKU; same-order multi-line details count once; a SKU's order is after-sales when any detail is marked after-sales/refunded or has a positive refund. SKU CSV and desktop summary show after-sales count/rate and net margin. Manual 27 sections 19–20 document the metric and desktop view.
- Main Mainland Windows [#723](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/50569356359), exact head above: **30/30 jobs succeeded**. Xianyu profit job `156037411703`: **169 tests passed in 2.15s**, `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0). Profit standalone artifact [17343140011](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/50569356359/artifacts/17343140011); outer ZIP 29,620,068 bytes, SHA256 `b67fb1d5d1f1c4d5204541e72b7e3df7a6e7c076c28a6348bc1786b34b0dd9c8`. Downloaded and inspected locally: outer ZIP CRC passed; contains 15,086,158-byte EXE and 14,804,169-byte mainland delivery ZIP. Inner ZIP CRC passed and contains EXE, README and Chinese manual 27. EXE SHA256 `057a4329d4c8f773d0ec358d52a9bb4fd15f199cad39df35b2114398e81e1d68`; inner delivery ZIP SHA256 `3b123133eb4781c48c8d918957d9d7e37ec2228bc139b47704a86460943d67ba`.
- Main #723 customer package artifact [17342179284](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/50569356359/artifacts/17342179284); manifest artifact [17343135873](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/50569356359/artifacts/17343135873). Direct download of the 775 MB outer customer artifact failed, so all eight package-parts artifacts were downloaded instead: 01 `17342309966`, 02 `17342523123`, 03 `17342583551`, 04 `17342842261`, 05 `17342129784`, 06 `17342947027`, 07 `17342469132`, 08 `17342623338`. Every group ZIP CRC passed; all 37 chunks matched declared byte counts and SHA256. Reconstructed inner ZIP: **774,749,749 bytes**, SHA256 **`838cea59833e3e7b507bf9d7bfe454397452d4c5126130f7f6e85deff92d83d5`**, exactly matching manifest; final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals** (plus the manuals index README). All 47 EXE paths and 47 manual paths match manifest; all entries timestamped **2026-12-20 02:19:58 UTC** (10:19:58 China time).
- Bundle catalog inspected from reconstructed package: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full suite 46 business apps + launcher / ¥39.9. Prices remain suggestions, not verified sales.
- ABE [#669](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/50584071810): build/deploy **2/2 succeeded**, **1,218 tests passed in 7.57s**; Pages artifact [17349415054](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/50584071810/artifacts/17349415054). Log recorded a non-fatal external source fallback `URLError`; deployment succeeded.
- Separate Windows EXE Build [#401](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/50569356408): test/build **2/2 succeeded**, artifact `17341734551`.
- Open PRs at checkpoint: #224 (original after-sales feature branch, superseded by merged PR #227); #225 and #228 (older release documentation checkpoints); #226 (earlier indentation repair branch); #229 (post-merge release record). These are not evidence of unmerged product code in main. Do not merge stale documentation or superseded PRs without reconciling their base and content.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Embedded Ed25519 public key in `src/license.py` and configured key in `config/mainland_license_public_key.pem` remain mismatched (DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741` vs `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`). No seller private key was accessed, requested, uploaded, generated, guessed or replaced. Genuine Windows GUI issue/activate/close/restart and seller public-key match acceptance remain outstanding. Customer backup/restore acceptance also remains to be completed on a real Windows machine. Do not represent the suite as fully sale-ready before these gates pass.

---

# Follow-up — 2026-12-17 (Main #711 package independently reconstructed; Main #714 matrix complete)

- Documentation-only PR [#220](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/220) was merged as `f5ec3d3f106f85259c8d045dbe7d177f7d0eb1f0`; this is the current main HEAD at this checkpoint. Product code remains at `0f73a1ed6baa3114bf22b2cb15c43b5a2573ea28` from PR #219, so the Mainland Windows #714 product build below covers the current product source. PR #218 was closed as superseded.
- **Correction to the preceding #711 verification note:** the full #711 customer package was successfully reconstructed on 2026-12-17. All eight group artifacts and all 37 chunk SHA256/byte counts were checked, every group ZIP and the reconstructed ZIP passed CRC, and the reconstructed 774,746,057-byte archive SHA256 exactly matched manifest `29863da2723eb6bc3ad7b0e28e3ac16392660285a16bffe3436dcb3dd9afd7e4`. It contains 100 entries / 98 files / 47 EXEs / 47 product manuals, plus the manuals index README; all 47 EXE paths and 47 manual paths exactly match the manifest. All entries timestamped 2026-12-15 11:25:04 UTC. See prior section for all artifact IDs and bundle descriptions. This remains a **pre-PR-219** package and is not the current post-merge product package.
- Main Mainland Windows [#714](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49961367885), product head `0f73a1ed6baa3114bf22b2cb15c43b5a2573ea28`: **30/30 jobs succeeded, zero failures**. Xianyu profit job `153997191782`: **165 tests passed in 2.28s**, `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test exit 0. Standalone profit EXE artifact [17074555489](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49961367885/artifacts/17074555489). At latest artifact inspection, the full customer-package, manifest and chunk-group artifacts had **not yet appeared**; do not claim a post-merge #714 customer package until they are available and independently reconstructed.
- Latest ABE on current main [#655](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49961743724): build/deploy **2/2 succeeded**, **1,214 tests passed in 5.75s**. Pages artifact [17073149225](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49961743724/artifacts/17073149225), 46,385 bytes, SHA256 `898fb2d4895bc8c599f1d7779541e1373a8705107d805454b545ac1fa6c673df`; ZIP CRC passed, inner TAR 307,200 bytes / SHA256 `28f918f4bded55ce763aa1ec893d0a5b92ad3b04c922db7b14d71b4f1106ee28`, 198 entries including 17 product.json and 12 listing.txt files.
- PR [#221 — SKU net profit margin export](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/221) is still open. The first candidate run #715 was superseded after a test fixture was corrected to isolate non-SKU costs. Updated head `7a8ebd9d25f2e7fe5f9cba4428b7d0da3f502816` is running Mainland Windows [#716](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49961817006); it was queued with 30 jobs and no failure observed yet. Do not merge before the updated run completes with all 30 jobs successful and the profit job's margin/zero-revenue regression test plus frozen EXE self-test passing.
- License mismatch and real Windows GUI / seller-key / activation / restart acceptance gates remain unchanged; status remains **PENDING FINAL ACCEPTANCE**.

---

# Release checkpoint — 2026-12-17 (PR #219 merged; PR #221 validation in progress)

- Current main HEAD after squash merge of [PR #219 — SKU profit ranking](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/219): `0f73a1ed6baa3114bf22b2cb15c43b5a2573ea28`. PR #219 candidate Mainland Windows [#713](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49790459790), head `47d3d7dcb5cbbf2da1d3252d4b9fea908bb7b14c`: **30/30 jobs succeeded**, xianyu-profit job `153396401529`: **165 tests passed in 2.09s**, source self-test `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0). Candidate profit artifact [16995928222](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49790459790/artifacts/16995928222) is a PR candidate, not a main release.
- Main Mainland Windows [#711](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49528232794) was built from pre-PR-219 main SHA `72a68c41b2cd987a32dde5101626cb672a35dd15`: **30/30 jobs succeeded**. Its customer package was fully reconstructed and independently inspected on 2026-12-17 from all eight group artifacts plus manifest: customer artifact [16872631909](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49528232794/artifacts/16872631909), manifest [16873290992](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49528232794/artifacts/16873290992); group artifact IDs `16871384729`, `16873311103`, `16871914325`, `16873585248`, `16872967169`, `16873630125`, `16872757637`, `16871669115`. Manifest ZIP CRC passed. All 8 group ZIP CRC checks passed; all **37/37 chunks** matched declared byte counts and SHA256; reconstructed archive size **774,746,057 bytes**, SHA256 `29863da2723eb6bc3ad7b0e28e3ac16392660285a16bffe3436dcb3dd9afd7e4`, exactly matching manifest. Reconstructed inner ZIP CRC passed: **100 entries, 98 files, 47 EXEs, 47 product manuals** (plus the manuals index README), every EXE/manual path matched the manifest. All archive entries timestamped **2026-12-15 11:25:04 UTC**. Six bundle descriptions inspected: A Office 5 / ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full suite 46 business apps + launcher / ¥39.9. These are suggested prices, not validated sales prices. **This package predates PR #219 and is not the current main release after that merge.**
- Post-merge main Mainland Windows [#714](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49961367885), head `0f73a1ed6baa3114bf22b2cb15c43b5a2573ea28`, was queued/in progress at this checkpoint; no post-merge customer package is yet confirmed. Do not use #711 as the current package for this SHA.
- Post-merge ABE [#654](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49961367880): build/deploy **2/2 succeeded**, **1,214 tests passed in 6.91s**; Pages artifact [17074650242](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49961367880/artifacts/17074650242), 46,389 bytes, SHA256 `26d9c437704172a9d50046272e55998005128f5d5b9b07fa89d97524a34e44ef`.
- New [PR #221 — add SKU net profit margin](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/221) adds net profit / net revenue × 100 (two decimals; blank when net revenue is zero), regression coverage and Chinese manual section 18. Its Mainland Windows candidate [#715](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49961454281) was queued/in progress at this checkpoint; do not merge until all 30 jobs, SKU tests, source and frozen EXE self-tests pass. No failures were observed in its pending jobs at this checkpoint.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Embedded Ed25519 public key in `src/license.py` DER SHA256 remains `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; configured key in `config/mainland_license_public_key.pem` remains `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. No seller private key was accessed, requested, uploaded, generated, guessed or replaced. Genuine Windows GUI/use acceptance, seller public-key match, real issue/activate/close/restart, and customer backup/restore acceptance remain outstanding.

---

# Release checkpoint — 2026-12-16 (post-merge Main #711)

- Verified current main HEAD: `72a68c41b2cd987a32dde5101626cb672a35dd15`. Open PRs at inspection: [#218](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/218) documentation checkpoint and [#219](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/219) SKU profit ranking feature. PR #219 head `1105f972637a53eea587f3fdc1f007df4b509680` has one failed Mainland Windows run [#? / run 49705564334](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49705564334); failed job `153113207833` (xianyu-profit), 1 failed / 164 passed. Exact failure: test expected Chinese SKU tie-break order 甲 before乙, but implementation's documented deterministic Python Unicode order yields 乙 before甲. This is a test expectation mismatch, not an application exception. A test-only correction was committed to the PR branch as `47d3d7dcb5cbbf2da1d3252d4b9fea908bb7b14c`; awaiting its new Windows matrix. Do not merge PR #219 until all checks pass.
- Post-merge Mainland Windows [#711](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49528232794), exact head `72a68c41b2cd987a32dde5101626cb672a35dd15`: **30/30 jobs succeeded**. Customer-package artifact [16872631909](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49528232794/artifacts/16872631909), outer artifact size **774,966,633 bytes**; manifest artifact [16873290992](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49528232794/artifacts/16873290992). Manifest inspection metadata declares archive size **774,746,057 bytes**, SHA256 `29863da2723eb6bc3ad7b0e28e3ac16392660285a16bffe3436dcb3dd9afd7e4`, CRC passed, 100 entries / 98 files / 47 EXEs / 47 manuals. All package entries have timestamp **2026-12-15 11:25:04 UTC (19:25:04 China time)**. The manifest lists the full 47 executable and 47 manual paths and six bundle descriptions. Important verification limitation: the 5 KB manifest artifact was downloaded and inspected, but downloading the 774 MB customer-package artifact failed in this run; therefore the archive bytes, ZIP CRC, file list, and SHA256 have **not been independently rechecked from the actual ZIP in this run**. Treat manifest values as build-produced metadata, not a newly reconstructed archive verification.
- Bundle catalog in manifest: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full suite 46 business apps + launcher / ¥39.9. Suggested prices are not validated sales prices.
- Latest ABE [#652](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49754939959): build and deploy **2/2 succeeded**, **1,213 tests passed in 5.35s**, Pages artifact [16976659542](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49754939959/artifacts/16976659542). Previous ABE #651 also succeeded.
- Separate Windows EXE Build #397 and PR #217 candidate run #710 completed successfully in the previous checkpoint; no new failure in those mainline jobs. PR #219's one failing test is the only confirmed failure requiring remediation in this inspection.
- Authorization remains **PENDING FINAL ACCEPTANCE**: embedded Ed25519 public key in `src/license.py` and `config/mainland_license_public_key.pem` do not match. No private key has been accessed, generated, guessed, replaced or requested. Genuine Windows GUI issue/activate/close/restart, seller public-key match, and customer backup/restore acceptance remain outstanding.

---

# Release checkpoint — 2026-12-14 (post-merge Main #709 independently reconstructed)

- Current main HEAD: `f4d99cc0a611d8d6f6cc3a5d7ec07efb0ef11311` (PR [#214 — Export month-over-month Xianyu profit report CSV](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/214) merged). At this checkpoint the only open PR is documentation-only [#215](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/215); no open product-code PRs.
- Post-merge Mainland Windows [#709](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49260077855), exact head `f4d99cc0a611d8d6f6cc3a5d7ec07efb0ef11311`: **30/30 jobs succeeded**, zero failed/incomplete jobs. Xianyu profit-ledger job `151551578517`: **162 passed in 2.36s**, source self-test `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (process exit 0). No failed jobs; therefore no failure logs to remediate.
- Current Main #709 customer package artifact [16737823825](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49260077855/artifacts/16737823825), outer GitHub artifact **774,972,192 bytes**; manifest artifact [16738755863](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49260077855/artifacts/16738755863). Eight group artifacts (01–08): `16738172519`, `16737064487`, `16738591322`, `16736874837`, `16737499957`, `16738636142`, `16737499984`, `16738900010`.
- Downloaded manifest and all eight group ZIPs. Each group ZIP passed CRC; all **37/37 chunks** matched manifest byte counts and SHA256. Reconstructed customer ZIP: **774,751,403 bytes**, SHA256 **`4fc03c3789a8afc87f13bfa5ecf8bb905716ddca0dff66e4e1440c5b2d549372`**, exactly matching manifest; final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals** (manuals are under `package/说明书/`, not a folder named `manuals/`). All entries timestamped **2026-12-14 10:03:52 UTC (18:03:52 China time)**.
- Inspected `套餐说明.txt` and `分类套餐目录.md`: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Xianyu transaction 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full suite 46 business apps + launcher / ¥39.9. Each software has a corresponding Chinese manual. Prices remain unvalidated suggestions, not actual sales.
- Post-merge ABE [#647](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49260077711): build/deploy **2/2 succeeded**; build job `151551576039` ran **1,211 tests passed in 6.09s** and completed the product/Xianyu factories. Pages artifact [16737603295](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49260077711/artifacts/16737603295), 46,390 bytes, digest `sha256:744da02c71b49a381da5f955042c206c5b8d4ff1c5862fd25e26bb09b09278cc`.
- Separate Windows EXE Build [#394](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49260077617): test and build **2/2 succeeded**; FreelancerInvoiceKit artifact [16737686447](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49260077617/artifacts/16737686447).
- PR #214 candidate evidence remains distinct: candidate [#707](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49196018749) completed 30/30 jobs; it is not used as the post-merge package evidence above.
- Release remains **PENDING FINAL ACCEPTANCE**. `src/license.py` embedded Ed25519 key and `config/mainland_license_public_key.pem` remain mismatched (DER SHA256 fingerprints `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741` and `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`). No private key was accessed, generated, guessed, replaced or requested. Genuine Windows GUI issue/activate/close/restart, seller-key match, and customer backup/restore acceptance remain outstanding.

---
# Release checkpoint — 2026-12-14 (post-merge PR #212 Main #708 independently reconstructed)

- Current main HEAD at this verification: 0751b40da97fe898688799619cf833361f467adf (PR [#212 — month-over-month profit analysis](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/212) merged). The only open PR at inspection was documentation PR [#213](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/213); no open product-code PRs.
- Post-merge Mainland Windows [#708](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49103425863), exact head 0751b40da97fe898688799619cf833361f467adf: **30/30 jobs succeeded**, zero failed/incomplete. Profit-ledger job 151046503102 completed automated regression tests, source self-test, standard EXE build, frozen EXE self-test and standalone delivery ZIP upload successfully. No failure logs were present because no job failed.
- Post-merge customer package artifact [16671627822](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49103425863/artifacts/16671627822), outer size 774,974,176 bytes; manifest [16672171044](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49103425863/artifacts/16672171044). Chunk groups: group-01 16671663194, group-02 16671608267, group-03 16672007030, group-04 16671069676, group-05 16671333895, group-06 16672445081, group-07 16671468715, group-08 16671034726.
- Downloaded manifest and all eight group ZIPs. Each group ZIP passed ZipFile.testzip(). All **37/37 chunks** matched manifest byte counts and SHA256. Reconstructed ZIP: **774,754,109 bytes**, SHA256 **0922f56597b5b36ad82728de90b9243ea381c3b3ba102f14c3ba5fdddfddf358**; exactly matches manifest. Final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals**. All entries timestamped **2026-12-13 11:27:06 UTC**. Inspected 套餐说明.txt and 分类套餐目录.md; A/B/C/D/E/F descriptions and counts match the six-bundle catalog (5/17/17/4/3 and full 46 business tools + launcher). Suggested prices remain unvalidated.
- Post-merge ABE [#708](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49103425848): build/deploy **2/2 succeeded**; pytest and all three factories completed. Pages artifact [16671737660](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49103425848/artifacts/16671737660), 46,394 bytes, digest sha256:04db779067a499e1d702a9314c3c20f81bc4ddfec0fa2e47f1ec187d0403cbeb.
- Separate Windows EXE Build [#708](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49103425912): test and build **2/2 succeeded**.
- PR #212 candidate [#705](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49055305887) was 30/30 successful; profit-ledger tests **160 passed**, source self-test and frozen EXE self-test passed. Candidate evidence is distinguished from the post-merge main evidence above.
- Release remains **PENDING FINAL ACCEPTANCE**. src/license.py embedded Ed25519 key and config/mainland_license_public_key.pem remain mismatched (previously measured DER SHA256 prefixes B64663DA... and 7AEA3764...). No private key was accessed, generated, guessed, replaced or requested. Genuine Windows GUI workflow, real seller-key match, license issue/activate/close/restart and customer data/backup-restore acceptance remain outstanding.

---
# Release checkpoint — 2026-12-13 (PR #212 merged; post-merge Main package pending)

- Current main HEAD: `0751b40da97fe898688799619cf833361f467adf` (squash merge of PR #212, month-over-month Xianyu profit analysis). Previous main documentation checkpoint was `4d1a76fdafcc516be6c4d7e43bc0bea2c49ee0ae`.
- PR [#212 — Add month-over-month profit analysis](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/212) passed its Mainland Windows candidate run [#705](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49055305887): **30/30 jobs succeeded**, zero failed/incomplete jobs. Profit-ledger job #150893806095 ran **160 tests passed in 2.52s**, source self-test `SELF_TEST_OK`, PyInstaller 6.22.3, and frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0). Candidate profit EXE artifact [16650933140](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49055305887/artifacts/16650933140); candidate customer package artifact [16651955067](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49055305887/artifacts/16651955067). Candidate package is not yet recorded as the post-merge main release; no independent chunk reconstruction/ZIP inventory is claimed here.
- PR #212 adds offline month-over-month comparison for order count, net revenue and net profit against the immediately preceding calendar month, including year boundaries and missing months. Percentage change is blank when the previous-month baseline is zero. Adds a desktop action, regression tests and Chinese manual section 14. No licensing key or cloud/network dependency changes.
- PR #212 merged successfully as `0751b40da97fe898688799619cf833361f467adf`. After merge, the GitHub connector returned no workflow runs associated with this merge commit and no combined status checks; therefore post-merge Mainland Windows EXE and ABE results remain **not yet observed**. Do not present PR candidate #705 as a post-merge main build.
- Current open PRs at checkpoint: none. Documentation update for this checkpoint is being prepared separately.
- Latest confirmed ABE on the preceding main documentation HEAD [#642](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49055474305): build and deploy **2/2 succeeded**. Build job #150894355110 completed pytest and all three factories, then uploaded Pages artifact [16651631138](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/49055474305/artifacts/16651631138), 46,376 bytes, digest `sha256:f7f1eb1fc061d50f7f4fee3e4ac6b66f366bc5061274160246a1cad3fc8a766d`. This run is based on pre-PR-212 main and is not post-merge ABE verification.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Embedded Ed25519 key in `src/license.py` and configured key in `config/mainland_license_public_key.pem` still differ. No seller private key was accessed, generated, guessed, replaced or requested. Genuine Windows GUI issuance, activation and close/restart persistence remain outstanding. Seller should provide only the public PEM or SHA256 fingerprint exported locally from the existing private key; never send the private key.

---

# Release checkpoint — 2026-12-12 (Main #704 quarterly CSV export verified)

- Current main HEAD: `761e0a160f577dcf1ee83d0d3383fb2c1b4245cb` (commit message: `feat: add quarterly profit CSV export`; parent `1c3e7656a0d5ab06161ea50c5aa0ca9fa2be7601`). The change adds an aggregate-only quarterly CSV export, desktop action, regression tests, and Chinese manual update.
- Open PR at this checkpoint: [#211 — release status documentation](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/211). No open product-code PRs were listed.
- Post-merge Mainland Windows [#704](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48918687210), head `761e0a160f577dcf1ee83d0d3383fb2c1b4245cb`: **30/30 jobs succeeded**, no failed or incomplete jobs. Profit ledger job `150452090867` ran **158 tests passed in 1.61s**, `SELF_TEST_OK`, PyInstaller 6.22.3, and `FROZEN_EXE_SELF_TEST_OK` (exit 0). Its standalone Windows artifact is [16592945214](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48918687210/artifacts/16592945214), 29,616,350 bytes.
- Main #704 customer package artifact [16592287300](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48918687210/artifacts/16592287300), 774,964,361 bytes (outer GitHub artifact). Manifest artifact [16592443942](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48918687210/artifacts/16592443942). Eight package-part group artifacts: group-01 `16592478735`, group-02 `16592458817`, group-03 `16592696576`, group-04 `16592448931`, group-05 `16592701686`, group-06 `16592374211`, group-07 `16591983160`, group-08 `16591528597`.
- Downloaded manifest and all eight group ZIPs. All group ZIP CRC checks passed; **37/37 chunks** matched declared byte counts and SHA256. Reconstructed customer ZIP: **774,742,801 bytes**, SHA256 `2b4dfa0cc5aedb870badee4632bd37045e706d4427d4009cc37673c93d063578`, exactly matching manifest; ZIP CRC passed. Archive contains **100 entries, 98 files, 47 EXEs, 47 product manuals** (48 Markdown files in the manuals folder including its index). All entries timestamped `2026-12-12 02:26:04 UTC` (10:26:04 China time).
- Inspected `套餐说明.txt` and `分类套餐目录.md`: A office 5 / suggested ¥29.9; B store 17 / ¥29.9; C finance & transactions 17 / ¥29.9; D contracts/construction/property 4 / ¥29.9; E customer/personal 3 / ¥19.9; F 46 business tools + launcher / ¥39.9. Prices are unvalidated suggestions, not observed sales. Package states local Windows operation without VPN/ChatGPT/external AI and data under `%LOCALAPPDATA%\\MainlandBusinessTools`.
- Post-merge ABE [#641](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48958702484), same main HEAD: build and deploy **2/2 succeeded**; pytest **1,207 passed in 7.58s**. The log shows a non-fatal external fallback HTTP 502 while the workflow completed successfully; do not interpret it as a test failure. Immediate push-triggered ABE #640 also succeeded 2/2; its Pages artifact [16592511244](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48918687112/artifacts/16592511244) is from #640, not #641.
- Separate Windows EXE Build [#390](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48918687111): test and build jobs **2/2 succeeded**.
- Package remains **PENDING FINAL ACCEPTANCE**. `src/license.py` and `config/mainland_license_public_key.pem` have previously been found to contain different Ed25519 public keys. No private key was accessed, generated, guessed, replaced, or requested. Genuine Windows GUI license issuance, activation, restart persistence, and user backup/restore acceptance remain outstanding. Seller should provide only a public PEM or SHA256 fingerprint exported locally from the existing private key; never send the private key.

---
# Release checkpoint — 2026-12-09 (Main #696 post-PR-196 verified)

- Main product HEAD: `4ea6b197a32a8704d2a5ebf5ceeb7c8e906be6b7`; main also contains docs-only checkpoint `8fee16a504b568534825f4a09c9c957884c90da8`. No other open PRs were found before this documentation change.
- Post-merge Mainland Windows [#696](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48216162759): **30/30 jobs succeeded**, zero failures. Xianyu profit-ledger: **152 tests passed**, `SELF_TEST_OK`, PyInstaller 6.22.3, `FROZEN_EXE_SELF_TEST_OK` (exit 0). Xianyu returns: **176 tests passed**, `SELF_TEST_OK`, frozen EXE self-test exited 0.
- Customer package artifact [16243792132](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48216162759/artifacts/16243792132), 774,971,109 bytes. Manifest [16243792188](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48216162759/artifacts/16243792188). Eight group ZIP artifacts: `16243887059`, `16244016897`, `16243392841`, `16243602459`, `16243802199`, `16243577302`, `16243947005`, `16243522521` (groups 01–08 respectively).
- Independent reconstruction: **37/37 chunks** matched manifest byte counts and SHA256. ZIP **774,750,669 bytes**, SHA256 `f314c6396592802f6d89085c6b5a9768a45e8d05ea27323ba4815897542f7d8d`; ZIP CRC passed. Archive: **100 entries, 98 files, 47 EXEs, 47 product manuals** plus index. All entries timestamped `2026-12-09 02:54:20 UTC` (10:54:20 China time).
- Catalog: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full bundle 46 business apps + launcher / ¥39.9. Prices are unvalidated suggestions. Package notes specify local Windows use without VPN/ChatGPT/external AI and data under `%LOCALAPPDATA%\\MainlandBusinessTools`.
- ABE on same product HEAD: [#626](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48216162922), build/deploy **2/2 succeeded**. Pages artifact [16241884297](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48216162922/artifacts/16241884297), 47,722 bytes, digest `sha256:0375328fe48cfe23e941c25460065f661725f55492b88c9eff3b4dc0d01c8fef` (deployment artifact, not Windows customer ZIP).
- Release remains **PENDING FINAL ACCEPTANCE**. `src/license.py` and `config/mainland_license_public_key.pem` still contain different Ed25519 public keys. No private key was accessed, generated, guessed, replaced or requested. Genuine Windows GUI issue/activate/restart and user data/backup acceptance remain outstanding. Seller should provide only public PEM or SHA256 fingerprint exported locally from the existing private key; never send the private key.

---

# Release checkpoint — 2026-12-09 (Main #695 verified; PR #196 merged; Main #696 queued)

- Current main HEAD after merge: `4ea6b197a32a8704d2a5ebf5ceeb7c8e906be6b7`. PR [#196 — Bound Xianyu profit ledger CSV imports](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/196) merged successfully (squash); PR head was `07d0c0fea087b24758bb9117605a0b2bed697a4c`. The change enforces a 50 MiB pre-check and bounded 50 MiB + 1 byte binary read, accepts UTF-8/UTF-8 BOM only, and preserves the ledger on oversize/encoding failure.
- PR #196 candidate Mainland Windows [#694](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48049269914): **30/30 jobs succeeded**, no failed/incomplete jobs. Profit-ledger job ran **152 tests passed**, `SELF_TEST_OK`, PyInstaller 6.22.3, and `FROZEN_EXE_SELF_TEST_OK` (exit 0). Candidate package/manifest and all 8 chunk-group artifacts were produced.
- Main Mainland Windows [#695](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48049547190), built from pre-merge product HEAD `1cff980c718d3196c8f21a20e9759c36edb086a1`: **30/30 jobs succeeded**, no failures or incomplete jobs. Profit-ledger job ran **150 tests passed**, source self-test passed, frozen EXE self-test exited 0. This is the latest fully verified main package before PR #196; it does not include PR #196's CSV bound fix.
- Main #695 customer package artifact [16161674030](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48049547190/artifacts/16161674030); manifest artifact [16163326196](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48049547190/artifacts/16163326196). Outer customer artifact is 774,961,103 bytes (larger than the connector's direct-download limit), so all 8 group ZIP artifacts were downloaded instead and independently checked. The manifest declares inner ZIP **774,740,517 bytes**, SHA256 `83e75776fdad98abb3a6a1a09beb10c7e937fa1041411ac560e283733c0fdd50`. All **37 chunks** matched manifest byte counts and SHA256; all 8 group ZIP CRC checks passed; reconstructed ZIP CRC passed and its size/SHA256 exactly matched manifest.
- Main #695 chunk-group artifact IDs: group-01 `16162158488`, group-02 `16163630645`, group-03 `16162747705`, group-04 `16162103595`, group-05 `16163845232`, group-06 `16162528036`, group-07 `16161594289`, group-08 `16163116820`.
- Reconstructed archive inspection: **100 entries, 98 files, 47 EXEs, 47 product manuals** (48 Markdown files in the manual directory including the index README). All ZIP entries timestamped `2026-12-08 11:34:34 UTC`. Inspected `套餐说明.txt` and `分类套餐目录.md`: A office 5 / suggested ¥29.9; B store 17 / ¥29.9; C finance & trading 17 / ¥29.9; D contracts/construction/property 4 / ¥29.9; E customer/personal 3 / ¥19.9; F full bundle 46 business apps + launcher / ¥39.9. Prices remain unvalidated suggestions, not observed sales.
- Latest ABE associated with the same pre-merge product HEAD: [#625](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48049546934), build/deploy **2/2 succeeded**, **1,199 tests passed in 6.41s**, `error: null`; business, product and Xianyu factories completed. Pages artifact [16161583152](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48049546934/artifacts/16161583152), 46,400 bytes, digest `sha256:3f3f08430d9bf40c35d44ab10ab490629780b8262eb21da95a6edc0e2308d29c`. This is the latest confirmed ABE run at this checkpoint.
- Post-merge Main Mainland Windows [#696](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48216162759) has been queued for the new main HEAD `4ea6b197a32a8704d2a5ebf5ceeb7c8e906be6b7`; no result or package artifact is available yet. Do not call #695 a build of the post-#196 main commit.
- Current open PRs: none at this checkpoint. The next required step is to inspect #696's full job matrix, failure logs and new customer package; independently reconstruct/verify its package before calling it the current main release.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Public-key mismatch and genuine Windows GUI/license issue/activate/restart acceptance remain unresolved.

---

# Follow-up — 2026-12-08 (PR #190 merged; latest Main #695 pending; PR #196 candidate running)

- Product-code main HEAD: `1cff980c718d3196c8f21a20e9759c36edb086a1`, squash merge of PR [#190 — Add date-range filtering to Xianyu after-sales cost reports](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/190).
- PR #190 candidate Mainland Windows [#688](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47735079834): **30/30 jobs succeeded**, no failed jobs. The PR adds inclusive application-date start/end filters to the after-sales cost breakdown, permits either bound to be blank, rejects malformed dates or start-after-end, preserves an existing CSV on invalid input, keeps order IDs/tracking numbers out of aggregate output, and updates the Chinese manual. It also carries the deterministic fixed-date test fixture.
- Post-merge main Mainland Windows [#695](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48049547190) was pending at the last check; no jobs or customer-package artifacts were yet returned. Earlier Main #693 was superseded/cancelled by the newer main push after 18/30 jobs had succeeded; its remaining jobs were cancelled, not failed. Do not call #693 a failed build or use its absent package as a release.
- Separate Windows EXE Build [#382](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48049546996) was still in progress; this is not the 47-product customer package workflow.
- PR #196 candidate Mainland Windows [#694](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48049269914) was still running at the last check: 3/30 jobs completed successfully, 15 in progress, 12 queued, zero failures. It reapplies the profit ledger's bounded 50 MiB/UTF-8 CSV import and atomic-failure tests on the post-PR #195 fixed-date main base. PR #196 remains unmerged.
- Latest completed ABE remains [#622](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48048852607): build/deploy 2/2 succeeded, **1,195 tests passed in 5.09s**, Pages artifact [16163010464](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48048852607/artifacts/16163010464), 46,365 bytes, SHA256 `b168bca844b65e8bd7dc24c843b0892df06f0519c1021d691a2bac00706976e3`. This run includes PR #195's fixture repair but predates PR #190's after-sales report feature; it is not an ABE verification of PR #190.
- Current open product PR: #196 only. PR #190 is merged; #191 duplicate closed; #193 superseded/closed; #195 merged. The documentation checkpoint PR #197 is also merged.
- The latest independently reconstructed package remains PR candidate #691 (manifest SHA256 `85eed84e3fb178eadd5fd169a5a656b9a2f52741d3e382466c70ecd3e73a4346`, 774,752,921 bytes, 100 entries, 47 EXEs, 47 product manuals plus index README). It is a candidate from PR #195, not the post-PR #190 main release. Wait for Main #695's own customer package and independently inspect it before calling it the latest main release.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Production public-key mismatch and real Windows GUI/license issue/activate/restart acceptance are unchanged.

---

# Follow-up — 2026-12-08 (post-merge ABE #622 passed; Main #693 and PR #196 still running)

- Main HEAD at the start of this follow-up: `40b8f6dc5187d6db49b3e6ab42a57b64763b3f8d` (docs-only merge of PR #194; product code remains PR #195 merge `7c71fd67b90fea79a649f9b4c331d53ba33a25b2`).
- Post-merge ABE [#622](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48048852607): build/deploy **2/2 succeeded**; pytest **1,195 passed in 5.09s**; business, product and Xianyu factories succeeded. Pages artifact [16163010464](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48048852607/artifacts/16163010464), 46,365 bytes, SHA256 `b168bca844b65e8bd7dc24c843b0892df06f0519c1021d691a2bac00706976e3`.
- Main Mainland Windows [#693](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48048852551): last checked 9/30 jobs completed successfully, 7 in progress, 14 queued, zero failures; no customer-package or manifest artifact existed at that check. Do not treat candidate #691 as the post-merge main release.
- Rebased profit CSV candidate PR [#196](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/196) was created from main after PR #195 and PR #194; it reapplies bounded 50 MiB/UTF-8 CSV import and atomic-failure tests. Mainland Windows [#694](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48049269914) was queued at last check (30 jobs, zero results yet). PR #193 was closed as superseded by #196; no profit CSV change has been merged.
- Remaining open PRs at this checkpoint: #190 (after-sales report date range) and #196 (profit CSV import). PR #191 and #193 were closed as duplicates/superseded; PR #192 was closed as an outdated release-ledger duplicate; PR #194 is merged.
- The most recent independently reconstructed customer package remains PR candidate #691 (see prior checkpoint). Main #693 must finish and its own package must be downloaded/reconstructed/verified before it can be called the latest main release.
- Authorization remains **PENDING FINAL ACCEPTANCE**; the production public-key mismatch and real Windows GUI/license activation/restart acceptance are unchanged.

---

# Latest checkpoint — 2026-12-08 (PR #195 merged; candidate Main Windows #691 verified; main #693 / ABE #622 queued)

> Current main HEAD: `7c71fd67b90fea79a649f9b4c331d53ba33a25b2`. The release remains **PENDING FINAL ACCEPTANCE**: Windows candidate and package integrity are verified, but the post-merge main build is queued and genuine seller-key/interactive Windows activation acceptance is incomplete.

## Main repository and fixed-date test repair

- PR [#195 — Make fixed-date return follow-up fixtures deterministic](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/195) was squash-merged as `7c71fd67b90fea79a649f9b4c331d53ba33a25b2`.
- The change only fixes the deterministic test fixture in `tests/test_mainland_xianyu_returns.py`: the 7-day, 8-day and overdue rows now explicitly use an application date two days before the fixed `as_of=2026-12-04`, with buyer return date one day before it. Product chronology validation was not relaxed.
- PR #191 was closed as an exact duplicate of PR #195 after comparing its only changed-file patch. PR #195 was validated by Mainland Windows EXE [#691](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47972919786): **30/30 jobs succeeded**, no failed jobs.
- Duplicate PR #195 was initially closed during deduplication, then reopened for its already-green candidate validation and merged. PR #191 remains closed unmerged; it was not separately merged.

## Candidate package #691 — downloaded and independently reconstructed

- Candidate customer package artifact [16129805244](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47972919786/artifacts/16129805244): 774,973,573 bytes; GitHub artifact digest `sha256:97a2899fdec521c86713e7f4396cc0627892b5d2b5275cdf9da279ef72630ae4`.
- Manifest artifact [16128398110](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47972919786/artifacts/16128398110): downloaded and inspected. It reports inner ZIP size **774,752,921 bytes**, SHA256 `85eed84e3fb178eadd5fd169a5a656b9a2f52741d3e382466c70ecd3e73a4346`, CRC passed, 100 entries, 98 files, 47 EXEs and 47 product manuals.
- Direct download of the 774,973,573-byte outer customer artifact exceeds the connector's 512 MiB limit. Instead, all 8 group ZIP artifacts were downloaded and extracted; all **37 chunks** were verified against manifest byte counts and SHA256, then concatenated in manifest order. The resulting 774,752,921-byte ZIP matched the manifest SHA256 exactly; ZIP CRC test passed.
- Reconstructed archive inspection: 100 entries, 98 files, 47 EXEs, 47 product manuals plus one manual-index README (48 Markdown files in the manuals directory). All 47 executable names matched the manifest's executable list; all 47 product manual names matched the manifest's manual list.
- Inner ZIP entry timestamp: `2026-12-08 02:46:18 UTC` (2026-12-08 10:46:18 China Standard Time).
- Package `套餐说明.txt` and `分类套餐目录.md` inspected. Bundles: A Office Efficiency 5 / suggested ¥29.9; B Store Operations 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal Affairs 3 / ¥19.9; F full bundle 46 business apps + toolbox launcher / ¥39.9. These are unvalidated suggested prices, not confirmed sales.
- Package README and manual index confirm local Windows delivery, no VPN/ChatGPT/external AI requirement, per-product Chinese manuals, and data path `%LOCALAPPDATA%\\MainlandBusinessTools`. This is a **PR candidate package**, not yet the post-merge main release package.

## Post-merge main workflows and failure review

- Latest main push triggered Mainland Windows EXE [#693](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48048852551) and ABE [#622](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48048852607). Both were **queued** at the time of this checkpoint; no result or main customer-package artifact is yet available.
- Main Windows #685 and ABE #619 failed on the same test fixture. ABE scheduled runs #620 and #621 also failed. Logs show `test_custom_followup_window_is_inclusive_and_validated` used fixed `as_of=2026-12-04`, while helper `sample()` defaulted `申请日期` from the runner's real date (2026-12-07/08); the fixture's buyer-return date was 2026-12-03. Depending on runner date, it failed either “申请日期不能晚于今天” or “买家寄回日期不能早于申请日期”. The product validation is correct; PR #195 fixes only the test fixture.
- ABE #619 / #620 / #621 failures had no Pages artifact because pytest stopped the build before factories/upload/deploy. Do not report the earlier successful ABE #618 as if it were a post-PR #189 or post-PR #195 run.
- PR #193's candidate Mainland Windows #690 failed the Xianyu returns job `146598965009`: 171 passed, 1 failed, same base-branch fixed-date fixture. Its profit-ledger bounded CSV change was not shown to fail; however, the full candidate matrix did not pass and PR #193 remains unmerged. Re-run/refresh it against the fixed main before merge.
- Main #685 produced no customer-package artifact because the test matrix failed. The older Main #683 and its package are historical and are not the current main release.
- PR #190 (after-sales cost report date-range filtering), PR #192 (older release-ledger update), PR #193 (bounded profit CSV import), and PR #194 (release-ledger update) are the remaining open PRs at this checkpoint. PR #195 is merged; PR #191 and the duplicate PR #195 closure event are not open.

## Remaining release blockers — pending final acceptance

- `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The production key mismatch remains unresolved. No seller private key was accessed, requested, uploaded, generated, guessed, replaced or rotated.
- Seller must privately export only the original seller public PEM or SHA256 fingerprint on a trusted Windows PC. Never send the private key. If the original key is unavailable locally, recover its existing secure backup rather than generating a replacement.
- Genuine Windows GUI/use-flow acceptance, seller-key match, real issue/activate test, close/restart re-verification and real data/backup workflow acceptance remain incomplete. Frozen EXE self-test is not genuine interactive acceptance.
- **Release status: PENDING FINAL ACCEPTANCE.** Do not list or represent the entire suite as fully sale-ready until seller-key and genuine Windows activation gates pass.

---

# Latest checkpoint — 2026-12-07 (PR #189 merged; PR #190/#191/#192 open; PR #193 added)

> Main HEAD at checkpoint: `75a5fdbb273163ae8dc518f31586ac400c832ae7`. Release remains **PENDING FINAL ACCEPTANCE**. This checkpoint records verified CI state and a new bounded-import candidate; it does not claim that PR #193 has passed or that a new package was produced from it.

## Current repository and open PRs

- Main HEAD: `75a5fdbb273163ae8dc518f31586ac400c832ae7` (PR #189 manual numbering fix merged).
- Open PRs at this checkpoint: #190 (after-sales report date range), #191 (fixed-date test fixture chronology), #192 (release-record update), and newly opened #193 (bounded CSV import for profit ledger).
- PR #193 head: `0ecc24052a01354de3dde020d6d96ba29a741720`; source commit `9e553556418ae637e9724959d70c5bcd3968a0f5`. Branch `fix/xianyu-profit-bounded-csv-import-20261207`.
- PR #193 changes only `src/xianyu_profit.py` and `tests/test_mainland_xianyu_profit.py`: limits CSV input to 50 MiB both before and during binary read, decodes only UTF-8/UTF-8 BOM, preserves the existing 100,000-row cap, schema validation, duplicate detection and atomic all-or-nothing import. Added regression tests for oversized files and invalid UTF-8. JSON/CSV schema, backup format, product ID and production public keys are unchanged.
- PR #193 has no Actions run visible yet for its head commit; do not merge until the full Mainland Windows matrix and relevant tests pass.

## Latest completed main Windows workflow and package

- Main Mainland Windows [#683](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47645513070): completed successfully; 30/30 jobs succeeded, no failed jobs.
- Workflow head SHA: `bc529df6d4f439588fe46929206d172a73532819`. PR #189 manual numbering fix was merged afterward as `75a5fdbb273163ae8dc518f31586ac400c832ae7`; therefore #683 is the parent build and is not a post-PR-189 build.
- Customer package artifact [15985918548](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47645513070/artifacts/15985918548): 774,959,658 bytes; GitHub artifact digest `sha256:cfbcfa16071ea1b3dc66435eef191b524589192d86a6bf2cdbb9c9e3db0e2687`.
- The independent package verification recorded in PR #192 applies to the parent run #683 package, not a build from the current main HEAD after PR #189. Its manifest plus eight group ZIPs / 37 chunks were downloaded and reassembled; inner customer ZIP 774,740,801 bytes, SHA256 `446818e870a94e0c90d373e16ef88a2fa4b5baf01b3f75aeade544aa85b3192b`; CRC passed; 100 entries (98 files, 2 directories), 47 EXEs and 47 product manuals; 48 Markdown manual files including index README. Do not present it as post-PR-189 or post-PR-193.
- Bundle structure and suggested prices are recorded in the prior checkpoint below; prices are unvalidated suggestions, not observed sales.

## ABE and independent Windows utility workflow

- Scheduled Autonomous Business Engine [#618](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47698451147): build and deploy both succeeded (2/2); Pages artifact [16007906690](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47698451147/artifacts/16007906690), 46,392 bytes, digest `sha256:610ebd400d14d3a31b0a747887c1dce3878685c109b849a6b4dba5dbc1afdd0d`. This artifact is a Pages deployment bundle, not a Windows customer package.
- Independent Windows EXE Build #378 previously completed 2/2; it is not the 47-product package workflow.


## PR #193 first candidate build regression

- Initial PR Mainland Windows run [#689](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47810142061) started 30 jobs. Profit assistant job `146598106906` failed: 151 passed, 1 failed.
- Failure was in the newly added invalid-encoding test fixture, not in the bounded-read implementation: the fixture wrote literal backslash characters instead of invalid UTF-8 bytes, so CSV header validation ran first.
- Corrected the fixture to write actual bytes `bytes([0xFF, 0xFE, 0xFA])` in commit `9dc0780d38fe37994b7ea4af60b2fc24d76b0dad`.
- As of this checkpoint no workflow run for the corrected head commit is visible. PR #193 remains open and must not be merged until a new complete Windows matrix passes. Do not claim the candidate has passed.

## Release blockers

- Embedded Ed25519 public key in `src/license.py`: DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem`: DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- Mismatch remains unresolved. No seller private key was accessed, requested, uploaded, generated, guessed, replaced or rotated.
- Genuine Windows GUI activation, seller-key match and close/restart acceptance remain incomplete. **PENDING FINAL ACCEPTANCE**; do not market the package as fully accepted or activation-verified.

---

# Latest checkpoint — 2026-12-05 (PR #182 merged; Main Windows #677 and ABE #611 verified)

> Main HEAD: `cf1859bb538fbf91156b1e378582ef8d6eb5ea28`. PR #182 is merged. The current main Windows package is technically verified and remains **PENDING FINAL ACCEPTANCE** because the production seller public keys still mismatch and genuine interactive Windows GUI/license activation/restart acceptance is not complete.

## Repository and merged product change

- Main HEAD and product-code commit: `cf1859bb538fbf91156b1e378582ef8d6eb5ea28`.
- PR [#182 — Allow configurable follow-up window in Xianyu returns assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/182) merged at this commit (PR head `7636948a295f4ed3cc594dc7fe13f61236ef7eeb`). Open PRs at checkpoint: **#183 only**; it is a separate unmerged candidate and is not part of this release.
- The Xianyu returns/refunds assistant now lets the user select a 0–365 day action-export horizon (default 3); zero means overdue and due today only. The range is inclusive; processing deadline and next-follow-up date remain separate priorities; terminal cases are excluded.
- Existing JSON data, CSV import/export schema, backup/restore format, product ID and production public keys were not changed by PR #182. Chinese manual updated. Product remains local/offline with no VPN, ChatGPT, external AI or cloud dependency.

## PR #182 candidate and Main Mainland Windows #677

- PR candidate Mainland Windows [#676](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47249330028): 48/48 jobs succeeded before merge.
- Main Mainland Windows [#677](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820): **48/48 jobs succeeded**, zero failed jobs, on main commit `cf1859bb538fbf91156b1e378582ef8d6eb5ea28`.
- Returns assistant job `145005546557`: **169 tests passed in 1.87s**; `SELF_TEST_OK`; PyInstaller 6.22.3 build completed; frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK`, process exit code 0.
- Returns single-product artifact [15833029069](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15833029069): 29,556,338 bytes; outer ZIP SHA256 `8f93fff44a98f821345e0d6bd8c3cc8adb36023d76733db210d01b7778692ff9`; outer CRC passed. Inner delivery ZIP: 14,771,791 bytes, SHA256 `6de933549697607bff4b9747192a59457a006ded6c4e34e95d6fc16516949d58`; CRC passed. EXE: 15,054,669 bytes, SHA256 `eccb90eb619491a25a0d60a58d040ae54243b8838fd586e32562f3265241ada1`. Inner ZIP includes the EXE, mainland README and updated Chinese manual (5,879 bytes; SHA256 `90b1098bf97bf5fbbf3c2a3da2e2e3b8c0a395117e4b66297fbe71e1bc5aaffc`).
- Package job `145007369001` logged `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK` (uploaded artifact contents matched inspected ZIP byte-for-byte) and `MAINLAND_PACKAGE_CHUNKING_OK` (37 parts; 774,740,801 bytes; SHA256 match).

## Latest main mainland-phase1-customer-package — independently downloaded and inspected

- Customer package artifact [15836365664](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15836365664): 774,961,677 bytes; GitHub artifact digest `sha256:082038501a43349f83a633e787648439de4af74c0676877530dfda7fc377ae48`.
- Manifest artifact [15837050367](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15837050367): 5,101 bytes; artifact digest `sha256:4514491b4b08bb014c9beb410debd2c1a72f2a5111f98dd21a7e87b6d852558f`.
- Eight group artifacts: 01 [15836710394](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15836710394), 02 [15836130831](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15836130831), 03 [15837185482](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15837185482), 04 [15836745706](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15836745706), 05 [15836200942](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15836200942), 06 [15836800680](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15836800680), 07 [15836985686](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15836985686), 08 [15837055677](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322582820/artifacts/15837055677).
- All 8 group ZIP CRC checks passed. All **37** parts were extracted, ordered, and checked against manifest byte counts and SHA256 values. Reassembled inner ZIP: **774,740,801 bytes**, SHA256 `446818e870a94e0c90d373e16ef88a2fa4b5baf01b3f75aeade544aa85b3192b`; ZIP CRC passed; 100 entries, 98 files and 2 directories; **47 EXE files and 47 product manuals**. The 48 Markdown files under the manuals directory include 47 product manuals plus the manual index README.
- ZIP timestamps: `2026-12-04 11:13:46 UTC` and `2026-12-04 11:13:48 UTC` (2026-12-04 19:13:46/48 China Standard Time).
- Package README confirms local Windows operation without ChatGPT, VPN or external AI. `套餐说明.txt` and `分类套餐目录.md` were inspected. Bundles: A Office Efficiency 5 / suggested ¥29.9; B Store Operations 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal Affairs 3 / ¥19.9; F full bundle 46 business apps + toolbox launcher / ¥39.9. Prices remain unvalidated suggestions, not confirmed transactions.
- A direct download of the 774,961,677-byte top-level customer artifact exceeded the connector's 512 MiB download limit. Instead, all eight independently downloadable group ZIPs and the manifest were downloaded; the exact 774,740,801-byte inner customer ZIP was reassembled and verified against manifest. Do not claim the oversized outer artifact itself was downloaded.

## Autonomous Business Engine #611 and Windows EXE Build #378

- ABE [#611](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47423076883): build/deploy **2/2 succeeded** on main commit `cf1859bb538fbf91156b1e378582ef8d6eb5ea28`; build job `145356412598` reported **1,192 tests passed in 7.32s**. Product and Xianyu factories completed. Market source returned `fallback: HTTPError`; fallback data was used, so current live-market freshness was not verified.
- Pages artifact [15890321743](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47423076883/artifacts/15890321743): 46,398 bytes; digest `sha256:62d99add9e3f4440966c98f9fa0d3f508751ef0726632ddfe1ceef2a0e0f4634`.
- Windows EXE Build [#378](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/47322583007): 2/2 jobs succeeded. This is a separate utility workflow, not the 47-product customer package workflow.

## Failure review

- Mainland Windows #673 failed in the shipping job during pytest collection: `IndentationError: unexpected indent` at `src/xianyu_shipping.py:859`. PR #180 corrected the CSV import indentation; PR #180 was merged and Main #674 subsequently passed 48/48. Main #677 is green with 48/48.
- Main #677's package job completed inspection, post-upload byte-for-byte re-download validation and chunk generation; no failed jobs remain in #677.

## Remaining release blockers — pending final acceptance

- `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The key mismatch remains unresolved. No seller private key was accessed, requested, uploaded, generated, guessed, replaced or rotated.
- The seller must privately export only the original seller public PEM or SHA256 fingerprint on a trusted Windows PC; never send the private key. Recover the existing secure backup if the original key is unavailable locally rather than generating a replacement.
- Genuine Windows GUI/use-flow acceptance, seller-key match, real issue/activate test, close/restart re-verification and data/backup workflow acceptance remain incomplete. Frozen EXE self-test is not genuine interactive GUI acceptance.
- **Release status: PENDING FINAL ACCEPTANCE.** Do not represent the technically verified package as fully accepted or ready to list until seller-key and real Windows GUI/license gates pass.

---

# Latest checkpoint — 2026-12-02 (PR #178 merged; Main Windows #672, ABE #606 and Windows EXE Build #376 verified)

> This checkpoint supersedes the #669/#605 checkpoint below. Main product-code commit is `800a0fa3dc7cde389bb907b7382ee9610e70bd13`. The release remains **PENDING FINAL ACCEPTANCE**: Windows CI and package integrity checks passed, but seller-key activation and genuine interactive Windows GUI acceptance have not passed.

## Repository and merged product change

- Main product-code HEAD: `800a0fa3dc7cde389bb907b7382ee9610e70bd13`.
- PR [#178 — Add local search and combined filters to Xianyu shipping ledger](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/178) was squash-merged as the commit above. PR head before merge: `a83b5b96a1ac8f03dd8e69f9e17d53204f0ea109`. Open PRs after merge: **0**.
- The offline Xianyu Shipping & Logistics Assistant now supports local keyword search across shipment ID, order ID, SKU/product, carrier and tracking number; combined logistics-status, actionable/pending and carrier filters; an explicit unassigned-carrier filter; visible/total counts; and one-click clearing of filters.
- “待处理” includes overdue dispatch, waiting for pickup, overdue delivery and logistics exceptions. Normal future-due packing and non-overdue transit records are excluded. Keyword search trims outer spaces and ignores Latin case.
- Filtering is view-only: it does not mutate ledger rows or narrow full-ledger summaries/CSV exports. No JSON schema, CSV import format, backup/restore format, product ID, production public key, seller private key or external-service dependency changed. The Chinese manual documents searchable fields, pending-status semantics, unassigned-carrier filtering and export scope.

## PR candidate verification — Mainland Windows #671

- PR candidate run [#671](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46878002710): **48/48 jobs succeeded** before merge.
- Shipping job `143449268893`: **173 tests passed in 1.99s**; `SELF_TEST_OK`; standard PyInstaller build succeeded; frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK`.
- Candidate shipping artifact [15602406945](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46878002710/artifacts/15602406945): 29,573,824 bytes; outer ZIP SHA256 `243297bd0c4e248dd8c71ab871d3acbae6f6690fe434cca3c11c2d392afa2111`; outer and nested ZIP CRC passed. Nested ZIP: 14,781,406 bytes, SHA256 `f8cd889dcdca0034d116a16fc8ef74357d9093905a3c912a568b408c830fe766`. EXE: 15,062,933 bytes, SHA256 `eea7115301fefa2fe5fc60ad3d385cfda79cf10098eea570bdc94755f6ffa33b`. Chinese manual: 11,888 bytes and contains the new search/filter instructions.
- Candidate customer package artifact [15601917960](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46878002710/artifacts/15601917960) was uploaded and re-downloaded by the workflow; its package job verified the re-downloaded contents byte-for-byte. The 8 candidate group artifacts were independently downloaded; all group ZIP CRCs, 37 part byte counts and SHA256 values passed. Reassembled candidate ZIP: 774,740,472 bytes, SHA256 `4cb6e6b902175038dc97525c56afe3c8033959bb1450187b3a87cfd735d0bc8b`; 47 EXEs, 47 product manuals; timestamp `2026-12-02 12:12:14 UTC`.
- Earlier candidate run #670 exposed one test-fixture chronology error: the overdue-delivery sample's actual dispatch date preceded its order date. The application code was not implicated. The fixture was corrected by moving its order date earlier in commit `a83b5b96a1ac8f03dd8e69f9e17d53204f0ea109`; run #671 then passed all 173 shipping tests.

## Main Mainland Windows release #672

- Main run [#672](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494): **48/48 jobs succeeded**, no failed jobs, on product-code commit `800a0fa3dc7cde389bb907b7382ee9610e70bd13`.
- Shipping job `143452985793`: **173 tests passed in 1.26s**; source self-test succeeded; standard PyInstaller build succeeded; frozen EXE self-test succeeded.
- Main single-product artifact [15601773924](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15601773924): 29,579,607 bytes; outer ZIP SHA256 `08715acefb93481fbe0196a0dd311e3941da763b39c05feb850e5bcd45d54a69`; outer/nested ZIP CRC passed. Nested delivery ZIP: 14,784,494 bytes, SHA256 `14e8dd7a2866da89d0e05eb135082a14e20eca8cb01d35f41fa099c1eabcb12f`. EXE: 15,066,158 bytes, SHA256 `56725a2c51a80b4fa48d8a6f5dc4c1b9948e7218dc400d51d6caedb8fa67b475`. Chinese manual: 11,888 bytes and includes the search/filter section.
- Package job `143455047081` logged `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK` (uploaded customer artifact matched the inspected ZIP byte-for-byte), `MAINLAND_PACKAGE_CHUNKING_OK` (37 parts; 774,742,933 bytes; SHA256 match) and `MAINLAND_PACKAGE_CHUNK_GROUPING_OK` (8 groups).

## Latest main mainland-phase1-customer-package — independently downloaded and verified

- Customer package artifact [15600589087](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15600589087): 774,963,288 bytes; artifact digest `sha256:3c5f3311588a63204df7793453e7cbb09c3f7ed1a3c93e9826e966e99eead9b9`.
- Manifest artifact [15600189745](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15600189745): 5,093 bytes; artifact digest `sha256:5a71f58a15beb4bd6842da9230a697c699a2e4ed7c641c937495edca907efc88`.
- Eight group artifacts were independently downloaded: 01 [15601697336](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15601697336), 02 [15600514291](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15600514291), 03 [15602975025](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15602975025), 04 [15601387674](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15601387674), 05 [15601382596](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15601382596), 06 [15600289471](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15600289471), 07 [15602707986](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15602707986), 08 [15602726515](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15602726515). All 8 group ZIP CRC checks passed; all **37** constituent parts matched manifest byte counts and SHA256 values.
- Reassembled inner ZIP: **774,742,933 bytes**, SHA256 `287b25be9961dba1a8b19c47e30a1e95c27760c263117a8f8d2b596597c2d436`; ZIP CRC passed; 100 entries, 98 files and 2 directories; **47 EXE files and 47 product manuals**. The archive contains the manual index plus the package README and bundle catalog.
- All archive entries have timestamp `2026-12-02 12:18:40 UTC` (`2026-12-02 20:18:40 Asia/Shanghai`).
- Package README confirms local Windows operation without ChatGPT, VPN or external AI. Package README, bundle catalog and package descriptions are present.
- Bundle catalog: A Office Efficiency 5 / ¥29.9; B Store Operations 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal Affairs 3 / ¥19.9; F full bundle 46 business apps + launcher / ¥39.9. Prices remain suggestions, not verified transactions.
- Separate category-series artifact [15602314013](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076494/artifacts/15602314013): 760,319,139 bytes; digest `sha256:2724faeb71a146f2ca663576890587a01a38b40a9962743432e0a3a87d89bef2`. The workflow logged five ZIPs: A 89,149,926 bytes; B 277,217,478; C 277,159,218; D 72,284,807; E 44,283,665. The full package catalog also describes F, the complete bundle.

## Autonomous Business Engine #606 and general Windows EXE Build #376

- ABE run [#606](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076299): build/deploy **2/2 succeeded** on commit `800a0fa3dc7cde389bb907b7382ee9610e70bd13`. Build job `143452982121`: **1,184 tests passed in 8.46s**; 17 `product.json` files, 12 Xianyu `listing.txt` files and 32 `index.html` pages were generated. Market source returned `fallback: HTTPError` / `HTTP Error 502: Bad Gateway`; fallback data was used. This is a market-data freshness limitation, not a local Windows product failure.
- Pages artifact [15602990753](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076299/artifacts/15602990753): 46,397 bytes; SHA256 `886c161d584505f0abbe008121016bad09a33a29db8d0307fd7f22972e5a4a54`; ZIP CRC passed. Inner TAR: 307,200 bytes, SHA256 `f4304e77c2fd58e070b88c269f9568f5689abdf8b5fa28c44a3e8e5849827868`; 198 entries, 152 files, 17 `product.json`, 12 `listing.txt` and 32 `index.html`.
- General Windows EXE Build [#376](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076290): **2/2 succeeded**; its test job reported **2 passed in 0.53s**. This workflow builds the separate `FreelancerInvoiceKit.exe`, not the Xianyu shipping assistant. Artifact [15602775686](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46879076290/artifacts/15602775686): 11,126,404 bytes; digest `sha256:4a00d7772a69c045ec86ab41164193f1f482915092db05da98ee78ad5a969e62`; ZIP CRC passed.

## Remaining release blockers — pending final acceptance

- `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The public-key mismatch remains unresolved. No seller private key was accessed, uploaded, generated, guessed, replaced or rotated.
- The seller must use the original signing key on a trusted Windows PC to export only the public PEM or SHA256 fingerprint with `tools/export_license_public_key.py`; provide only the public key/fingerprint, never the private key. If the original key is unavailable locally, recover its existing secure backup rather than creating a replacement.
- Genuine Windows GUI/use-flow acceptance, seller-key match, license issue/activation, close/restart re-verification and data/backup workflow acceptance remain incomplete. Frozen EXE self-test is not a substitute for real interactive GUI acceptance.
- **Release status: PENDING FINAL ACCEPTANCE.** Do not represent the technically verified customer package as fully accepted or list the complete product set as ready to sell until the seller-key and genuine Windows GUI/license gates pass.

---

# Previous checkpoint — 2026-12-02 (PR #175 merged; Main Windows #669 and ABE #604 verified)

> This checkpoint supersedes the older #660/#667 checkpoints below. Main product code is built from `a21c2ba1105e579a74f074886dfa457253ae1e3b`. The release remains **PENDING FINAL ACCEPTANCE**: the customer package is technically verified, but genuine Windows GUI acceptance and seller-key/license activation have not passed.

## Repository and merged product change

- Main product-code HEAD: `a21c2ba1105e579a74f074886dfa457253ae1e3b`.
- Docs-only PR [#176](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/176) merged as `8de8994023102f4791dd499ffd24ba0716400d2c`; this is the main HEAD at the time of this checkpoint. It changes only `docs/RELEASE_STATUS.md`; the product-code release commit remains `a21c2ba1105e579a74f074886dfa457253ae1e3b`.
- PR [#175 — Add carrier dispatch-period reconciliation export](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/175) was squash-merged as the commit above. PR head before merge: `05bc68b279e41d84765cfb65d8980bc19b7ea965`. Open PRs immediately after merge: **0**.
- The offline Xianyu Shipping & Logistics Assistant now exports a carrier reconciliation for an inclusive actual-dispatch-date range. It groups dispatched shipments by carrier and reports shipped/signed/unsigned counts, on-time assessed/on-time/late counts, missing-ETA signed parcels, exceptions, seller-entered freight and average pickup-to-signature days.
- The GUI asks for start/end dates (defaults to the first day of the current month through today). The export is UTF-8 BOM CSV, formula-safe and atomically replaced. It excludes order IDs, SKU/product names, waybill numbers, buyer notes and exception descriptions. Records without actual dispatch dates, packing rows and cancelled rows are excluded; missing-carrier exceptions are surfaced as “未填写承运商”.
- No JSON schema, full-ledger CSV import format, backup/restore format, product ID, license key, production public key or external-service dependency changed. The Chinese manual documents the date filter, metric denominators and the fact that freight values are seller-entered rather than an official carrier bill.

## PR candidate verification

- PR candidate Mainland Windows run [#668](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46804772387): **48/48 jobs succeeded** before merge.
- Shipping job `143199908556`: **169 tests passed in 1.91s**; source self-test succeeded; PyInstaller 6.22.3 build succeeded; frozen EXE self-test exited 0.
- Candidate customer package artifact [15567613076](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46804772387/artifacts/15567613076): 774,961,100 bytes; artifact digest `sha256:2b93ca3f6b90c13935c02003f070fb8ad653bd10eb49b501e0395da8a368b36e`. Candidate manifest artifact [15568211923](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46804772387/artifacts/15568211923). Its reconstructed ZIP was 774,740,391 bytes, SHA256 `f47224d5f26679fe368e6e417c41d891a7bea7d609c7e3eff8e7a298be179a3f`, CRC passed, 47 EXE and 47 manuals; all 37 parts matched the manifest. Candidate package timestamp: `2026-12-02 03:48:46 UTC`.
- Code-scanning AI findings run [#71](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46804778359) succeeded.

## Main Mainland Windows release #669

- Main run [#669](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453): **48/48 jobs succeeded**, no failed jobs, on commit `a21c2ba1105e579a74f074886dfa457253ae1e3b`.
- Shipping job `143202692656`: **169 tests passed in 1.80s**; `SELF_TEST_OK`; PyInstaller 6.22.3; frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK`, process exit code 0.
- Main single-product artifact [15567678935](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15567678935): 29,573,756 bytes; outer ZIP SHA256 `d6044f7b6ec08c9a33067acb107a318786ec644b658ebfbfce23c54f93254a22`; outer/nested ZIP CRC passed. Nested delivery ZIP: 14,781,288 bytes, SHA256 `bbd4943b7e0045f948f33a7d14bf7c2825b513881d8154ccf87586a25f3a0c53`. EXE: 15,063,346 bytes, SHA256 `9e0549f8f1510f44b2a38333cb3eb7bedcdaa935274db95d1d774758df12618c`. README: 1,149 bytes, SHA256 `11c6813e57fd249c6f5ace57e6120265975568e323a36eaaa8f9b00bbcdd8f58`. Chinese manual: 10,722 bytes, SHA256 `b01ea3712bd0069c592fa5be321907cb7b1b97bd20c33962b1aaf8c757c49155`.
- The package job `143204087381` logged `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`, `MAINLAND_PACKAGE_CHUNKING_OK` (37 parts; 774,733,310 bytes; SHA256 match) and `MAINLAND_PACKAGE_CHUNK_GROUPING_OK` (8 groups). The workflow re-downloaded the uploaded customer artifact and re-inspected it byte-for-byte.

## Latest main mainland-phase1-customer-package — independently downloaded and verified

- Customer package artifact [15567954019](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15567954019): 774,953,768 bytes; artifact digest `sha256:a74ff9cdb34cafbe47200877fd2aa47fa9d310ddd59006e4c03fdd0b03e79192`.
- Manifest artifact [15568414412](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15568414412): 5,099 bytes; artifact digest `sha256:e1e6ff6db0f442c7d594799da8a6886af05b2212a0b0f522cccfd337a022a61b`.
- Eight independently downloaded group artifacts: 01 [15568369728](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15568369728), 02 [15568494274](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15568494274), 03 [15567669449](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15567669449), 04 [15568424554](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15568424554), 05 [15567644665](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15567644665), 06 [15568514103](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15568514103), 07 [15567659455](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15567659455), 08 [15568494314](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594453/artifacts/15568494314). All group ZIP CRC checks passed; all **37** constituent parts matched the manifest byte counts and SHA256 values.
- Reassembled inner ZIP: **774,733,310 bytes**, SHA256 `7bbb01831061ac87ccdf1bdbc45cbd3782487a9799e5b50fb561bcf83dc5e9b2`; ZIP CRC passed; 100 entries, 98 files and 2 directories; **47 EXE files and 47 product manuals**. The archive has 50 Markdown documents when the catalog, package README and manual index are included; the manual index has 47 product entries.
- All archive entries have timestamp `2026-12-02 03:55:26 UTC` (`2026-12-02 11:55:26 Asia/Shanghai`).
- The package README confirms local Windows operation without ChatGPT, VPN or external AI. The updated shipping manual includes “承运商区间履约对账”.
- Bundle catalog: A Office Efficiency 5 / ¥29.9; B Store Operations 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal Affairs 3 / ¥19.9; F full bundle 46 business apps + launcher / ¥39.9. These remain suggested prices, not verified transaction prices.

## Autonomous Business Engine #604 and general Windows EXE Build #374

- ABE run [#604](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594421): build/deploy **2/2 succeeded** on main commit `a21c2ba1105e579a74f074886dfa457253ae1e3b`. Build job `143202690956`: **1,180 tests passed in 6.76s**; 12 product pages and 12 Xianyu listing files generated. The market source returned `fallback: HTTPError` / `HTTP Error 502: Bad Gateway`; the engine used fallback data. This is a market-data freshness limitation, not a Windows product build failure.
- Pages artifact [15569235074](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594421/artifacts/15569235074): 46,373 bytes; SHA256 `457c81e6433debb64e342af2b6e8c0bd723b17a9c8a2c9eb8e44409bb8dfd9ce`; ZIP CRC passed. Inner TAR: 307,200 bytes, SHA256 `02b6d061a1bb57010240f8106bf341c2f47f0fe165b0cb7f4b3091454d524b90`; 198 entries, 152 files, 17 `product.json`, 12 `listing.txt` and 32 delivery `index.html` pages.
- Latest ABE run [#605](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46806639245) ran on the docs-only main commit above: build/deploy **2/2 succeeded**; build job `143206233857` reported **1,180 tests passed in 6.69s**. The market source again returned `fallback: HTTPError` / `HTTP Error 502: Bad Gateway`; 12 product pages and 12 Xianyu listing files were still generated. No product code changed between ABE #604 and #605.
- Latest ABE Pages artifact [15567909746](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46806639245/artifacts/15567909746): 46,368 bytes; SHA256 `39a2b6f6b19a79fe22baa2231ebf347d1286bf61049cbeea5607679edbcc7cff`; ZIP CRC passed. Inner TAR: 307,200 bytes, SHA256 `6d1eeb4c688c5c8f6563772a1c1a3d840e911ecbae7715c1257af8ac42a09181`; 198 entries, 152 files, 17 `product.json`, 12 `listing.txt` and 32 delivery `index.html` pages.
- General Windows EXE Build [#374](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594498): **2/2 succeeded**. Artifact [15567953590](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46805594498/artifacts/15567953590): 11,126,335 bytes; digest `sha256:17b6c87dc3fc7001e8dd7f4a927f776b75b3a064a3244d0d472aeba7826af68f`.

## Failure-log review

- Earlier Mainland Windows #661 failed shipping job `143175227695`: 161 passed, 1 failed. The assertion expected `ORDER-H-01` first, while the implementation correctly sorted `ORDER-H-03` first. This was a stale test ordering expectation.
- Mainland Windows #662 was cancelled by workflow concurrency, but its shipping job `143177143640` had already failed one assertion: 161 passed, 1 failed. The test expected a formula-safe waybill in the first sorted row, but that row actually contained `ZT-03`; the assertion inspected the wrong sorted row. These were test expectation defects, not data loss or EXE runtime failures.
- The subsequent shipping changes and corrected tests passed in PR #172/#174 candidate runs, PR #175 candidate run #668 and main run #669. The current main release has no failed jobs.

## Remaining release blockers — pending final acceptance

- `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The public-key mismatch remains unresolved. No seller private key was accessed, uploaded, generated, guessed, replaced or rotated.
- The seller must use the original signing key on a trusted Windows PC to export only the public PEM or SHA256 fingerprint with `tools/export_license_public_key.py`; provide only the public key/fingerprint, never the private key. If the original key is unavailable locally, recover its existing secure backup rather than creating a replacement.
- Genuine Windows GUI/use-flow acceptance, seller-key match, license issue/activation, close/restart re-verification and data/backup workflow acceptance remain incomplete. Frozen EXE self-test is not a substitute for real interactive GUI acceptance.
- **Release status: PENDING FINAL ACCEPTANCE.** Do not represent the technically verified customer package as fully accepted or list the complete product set as ready to sell until the seller-key and genuine Windows GUI/license gates pass.

---

# Latest checkpoint — 2026-12-02 (PR #171 merged; Main Windows #660 and ABE #600 verified)

> This checkpoint describes the latest successful main product-code release as of this update. PR #172 is a separate, still-unmerged candidate and must not be substituted for this main package.

## Repository and merged product change

- Main HEAD / product-code commit: `f332730877bf4514dac247760656f5e055ccc67d`.
- PR [#171 — Add customer receivables aging bucket amounts](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/171) was squash-merged as the commit above. PR head before merge: `01aae354caa2e06a005702a3d8e7a98275332bba`.
- The offline Small Business Accounts Receivable & Reconciliation Assistant now includes six cutoff-aware customer outstanding-balance buckets (not due, due today, 1–30, 31–60, 61–90 and over 90 days). Fully settled invoices are excluded; receipts after the selected cutoff do not reduce historical balances; the six buckets must sum to the customer outstanding amount. Multiple customer names under one customer code are surfaced for review.
- No invoice/receipt JSON schema, import/export format, backup format, product ID, production public key, seller private key, or external-service dependency changed. The Chinese manual documents the cutoff and reconciliation rules.
- PR candidate Mainland Windows run [#659](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46635622623): 48/48 jobs succeeded before merge; receivables candidate job `142601212065` reported 190 tests passed; source and frozen EXE self-tests succeeded.

## Main Mainland Windows release #660

- Main run [#660](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599): **48/48 jobs succeeded**, no failed jobs, on commit `f332730877bf4514dac247760656f5e055ccc67d`.
- Receivables assistant job `143174176729`: **190 tests passed**; source self-test succeeded; PyInstaller 6.22.3 build succeeded; frozen EXE self-test succeeded with process exit code 0.
- Single-product artifact [15564304691](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15564304691): 29,605,675 bytes; outer ZIP SHA256 `bbbc3ce4f053f189f266c4afaf056417141320b127f9112f2a884cb12f930533`; ZIP CRC passed. Nested delivery ZIP: 14,796,827 bytes, SHA256 `e8840d59c3ddf538d509636fd67312c73ad4c0f58277f6b56db7a2f4c8542f89`. EXE: 15,079,541 bytes, SHA256 `4e494980032e8bd744f945438dd173518ad7ed4ef2d215f35c4af8298d8fd5d9`. Chinese manual: 7,924 bytes, SHA256 `702d804633c360ae02eb55df6bd82bb05d107b31292b3daee0c960dab3ce304a`.
- Package job `143175498283` logged `MAINLAND_PACKAGE_INSPECTION_OK`, CRC passed, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`, `MAINLAND_PACKAGE_CHUNKING_OK` (37 parts; 774,726,944 bytes; SHA256 match) and `MAINLAND_PACKAGE_CHUNK_GROUPING_OK` (8 groups). GitHub's post-upload re-download inspection matched the inspected inner ZIP byte-for-byte.

## Latest mainland-phase1-customer-package — independently downloaded and verified

- Customer package artifact [15564644173](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15564644173): 774,948,656 bytes; artifact digest `sha256:d63570a11ce4f04a3e15c800a52a8ff392d1ce1d5e6b09d4564c6a386a2dd2ba`.
- Manifest artifact [15563778687](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15563778687): 5,095 bytes; artifact digest `sha256:0645931046d2526d5852a3d908b4e047dfd11af9971ff34f6cdb8b2e9992a6f5`.
- Eight group artifacts were independently downloaded and checked: 01 [15564352708](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15564352708), 02 [15564761860](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15564761860), 03 [15564113259](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15564113259), 04 [15565265284](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15565265284), 05 [15564562318](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15564562318), 06 [15565320527](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15565320527), 07 [15565001012](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15565001012), 08 [15565360412](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211599/artifacts/15565360412). All eight group ZIP CRC checks and archive SHA256 values matched GitHub artifact metadata; all **37** constituent parts matched manifest byte counts and SHA256 values.
- Reassembled inner ZIP: **774,726,944 bytes**, SHA256 `6cb1c493de97c9c44ee9072bfbbb285f4e2ef910a48d44205865ac040f520720`; ZIP CRC passed; 100 entries, 98 files and 2 directories; **47 EXE files and 47 product manuals**. The 50 Markdown files also include the bundle catalog, package README and manual index.
- All archive entries have timestamp `2026-12-02 02:48:04 UTC` (`2026-12-02 10:48:04 Asia/Shanghai`).
- The package README confirms local Windows operation without ChatGPT, VPN or external AI. The manual index, bundle catalog and package descriptions are present.
- Bundle catalog: A Office Efficiency 5 / ¥29.9; B Store Operations 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal Affairs 3 / ¥19.9; F full bundle 46 business apps + launcher / ¥39.9. These are suggested prices, not verified transaction prices.

## Autonomous Business Engine #600

- Run [#600](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211572): build/deploy **2/2 succeeded** on commit `f332730877bf4514dac247760656f5e055ccc67d`.
- Build job `143174175261`: **1,171 tests passed in 6.14s**; market source status `live`, error `null`; business/product/Xianyu factories completed; 12 product pages and 12 Xianyu catalog entries generated.
- Pages artifact [15564626416](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211572/artifacts/15564626416): 46,421 bytes, SHA256 `aabf3e6471f1d9a6bbbda38f9e474d4200e58254e55611cbaf45f78c3d6ca802`; ZIP CRC passed. Independently inspected inner TAR: 198 entries, 152 files, 17 `product.json`, 12 `listing.txt`; catalog contains 12 products.
- General Windows EXE Build [#368](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211534): 2/2 succeeded. Artifact [15563893845](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46797211534/artifacts/15563893845): 11,126,258 bytes; digest `sha256:4396ed1fecae481703373ff9c8aa37554dd0a64a7b26dbe8479a6ac8b58c955a`.

## New Xianyu shipping enhancement — PR #172 (not merged)

- PR [#172 — Add privacy-safe carrier pickup handover export](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/172) is separate from the main #660 release and remains open.
- Adds a UTF-8 BOM CSV handover sheet limited to `待揽收` shipments, sorted by carrier, actual dispatch date, tracking number and order number. It excludes buyer notes and exception details, uses formula-safe text handling and atomic replacement, and has a GUI action, Chinese manual section, regression tests and frozen self-test coverage. No ledger schema, full-ledger import/export format, backup format, product ID or license key changed.
- Candidate run [#663](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46798339374) is in progress at this checkpoint. Shipping job `143178035194`: **162 tests passed**, source self-test succeeded, PyInstaller 6.22.3 build succeeded, frozen EXE self-test exited 0; candidate single-product artifact [15564014875](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46798339374/artifacts/15564014875) was independently downloaded and checked (outer ZIP 29,564,639 bytes, SHA256 `f542e87b24df4a169282ec4c7f93854f10363df40c5c0899672f2d7db1e37b68`; nested ZIP CRC passed; nested SHA256 `835c9055a44cb2705a25c6df766fc012c29977655cd20241db6e34f96733dd44`; EXE SHA256 `3718c27e63a192acde5589be1be4ac15624c6903e04d30271a91d742915a4213`; updated manual SHA256 `f6577af5027a70c5f00baad408503365d6dbec6f82d28062cb44f9d2a4111b49`). The manual includes the new handover instructions.
- Earlier candidate #661 failed one sorting-order assertion; after correction, #662 exposed a second test assertion checking the formula-safe tracking value on the wrong sorted row. Both were test expectation errors, not product-code failures; they were corrected in commits `50ecaa8ce8b9197e182d09d337e81cc746875fd5` and `da81c7ff0d14fc10890b2ac8f8b30cfb2f690256`. The latest #663 is the validating run; **do not merge PR #172 until its full 48-job Windows/package workflow and candidate customer-package checks pass**.

## Remaining release blockers — pending final acceptance

- `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The mismatch remains unresolved. No seller private key was accessed, uploaded, guessed, generated, replaced or rotated.
- The seller must use the original private key on a trusted Windows PC to export only its public PEM or SHA256 fingerprint with `tools/export_license_public_key.py`; do not send the private key. If the original key is unavailable locally, recover its existing secure backup rather than creating a replacement.
- Real Windows seller-key match, license issue/activation, close/restart re-verification and GUI/data workflow acceptance remain incomplete.
- **Release status: PENDING FINAL ACCEPTANCE.** The customer package is technically built and independently verified, but it must not be represented as fully sale-ready or listed as a fully accepted product set until the seller-key and real Windows activation gates pass.

---

# Latest checkpoint — 2026-12-01 (PR #169 merged; Main Windows #658, ABE #597 and Windows EXE Build #366 verified)

> This is the newest release checkpoint. Older sections remain historical records and must not be used as substitutes for this package.

## Repository and merged product change

- Product-code main HEAD: `c6dfa62c01d5a1e237abf82deba48e8b8de4e45c`.
- PR [#169 — Add cutoff-aware receivables collection follow-up worklist](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/169) was squash-merged as the product-code commit above. PR head before merge: `55905c85bb18a503bcdc7bc5f98bc8b40b9063b3`. Open PRs immediately after merge: **0**.
- The offline Small Business Accounts Receivable & Reconciliation Assistant now exports a cutoff-aware collection follow-up CSV. Open invoices receive transparent, deterministic reminder levels/actions from their aging bucket; rows sort by level, outstanding amount, overdue days, due date and customer code. Fully settled invoices are excluded; receipts after the selected cutoff do not reduce the historical balance. CSV export keeps UTF-8 BOM, formula-safe text escaping and atomic replacement.
- The feature adds no JSON schema, invoice/receipt import format, backup format, product ID, production public key, seller private key, or external-service dependency change. The manual explains that suggested actions are internal reminders only, not legal advice, and the tool does not contact customers.
- PR candidate Mainland Windows run [#657](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46563713949): **48/48 jobs succeeded** before merge; receivables job `142357320961` reported **189 tests passed**, source self-test and frozen EXE self-test succeeded. Candidate single-product artifact: [15447830167](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46563713949/artifacts/15447830167).

## Main Mainland Windows release #658

- Main run [#658](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428): **48/48 jobs succeeded**, no failed jobs, on product-code commit `c6dfa62c01d5a1e237abf82deba48e8b8de4e45c`.
- Receivables assistant job `142359921177`: **189 tests passed in 2.73s**; source self-test succeeded; PyInstaller standard EXE build succeeded; frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK`, process exit code 0.
- Single-product artifact [15446268795](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15446268795): 29,606,235 bytes; outer ZIP SHA256 `42463b26ad6ee7a7c8116d97dcffc1b4d3921e9113c8aab380ce10665dbf6dc0`; outer and nested ZIP CRC passed. Nested delivery ZIP: 14,797,244 bytes, SHA256 `d5b05e6a573451fc8f915de7dbf30431680ee32ab000d441ab26719e59d7e952`. EXE: 15,079,736 bytes, SHA256 `5f800e0850672555755621e79232aae9e636497627d8e539f96ecec021126c9f`. Chinese manual: 7,398 bytes, SHA256 `b6edb56f79e6232b4fce9efdd3cc9747c2bb882ba3c0d9182f2fb8a9a86fccb7`.
- Package job `142361229402` logged `MAINLAND_PACKAGE_INSPECTION_OK`, CRC passed, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`, `MAINLAND_PACKAGE_CHUNKING_OK` (37 parts; 774,729,070 bytes; SHA256 match) and `MAINLAND_PACKAGE_CHUNK_GROUPING_OK` (8 groups). The uploaded customer artifact was re-downloaded by the workflow and compared byte-for-byte with the inspected ZIP.

## Latest mainland-phase1-customer-package — independently downloaded and verified

- Customer package artifact [15447058943](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15447058943): 774,948,996 bytes (GitHub artifact archive; direct connector download exceeds its 512 MB limit, so the inner ZIP was reconstructed from the bounded parts below). Artifact archive digest: `sha256:75e59f73e4666b8a201a9ebb77a64a2d635767ffb9f4bb022620986e43ea45eb`.
- Manifest artifact [15447143817](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15447143817): 5,093 bytes; artifact digest `sha256:64fc9a4fe065f3108d305f369c053e0065129c943a6be6efcb11c6261664eef8`.
- Eight group artifacts were independently downloaded: 01 [15447289011](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15447289011), 02 [15446714806](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15446714806), 03 [15446754505](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15446754505), 04 [15446829376](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15446829376), 05 [15446883318](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15446883318), 06 [15447766899](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15447766899), 07 [15446474189](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15446474189), 08 [15447791762](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491428/artifacts/15447791762). All 8 group ZIP CRC checks passed; all **37** extracted parts matched manifest byte counts and SHA256 values.
- Reassembled inner ZIP: **774,729,070 bytes**, SHA256 `631e2d43857b0cc01f3fed04ba1ecc6f43f5de8ab82a2bf03d581ea240dcc660`; ZIP CRC passed; 100 entries, 98 files and 2 directories; **47 EXE files and 47 product manuals**. The archive contains 50 Markdown files in total when the three catalog/README Markdown documents are also counted.
- All archive entries have timestamp `2026-12-01 02:57:46 UTC` (`2026-12-01 10:57:46 Asia/Shanghai`).
- The package README states local Windows operation without ChatGPT, VPN or external AI. The manual index, bundle catalog and package descriptions exist. The updated receivables manual includes the new collection follow-up export and cutoff rules.
- Bundle catalog: A Office Efficiency 5 / ¥29.9; B Store Operations 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal Affairs 3 / ¥19.9; F full bundle 46 business apps + launcher / ¥39.9. These remain suggested prices, not verified transaction prices.

## Autonomous Business Engine #597

- Run [#597](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491375): build/deploy **2/2 succeeded** on commit `c6dfa62c01d5a1e237abf82deba48e8b8de4e45c`.
- Build job `142359918087`: **1,170 tests passed in 15.07s**; business, product and Xianyu factories completed; 12 products and 12 Xianyu catalog entries generated. Market source status was `fallback: HTTPError` with `HTTP Error 502: Bad Gateway`; the engine used its built-in fallback data. This is a non-blocking market-data freshness limitation, not a Windows product build failure.
- Pages artifact [15446583307](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491375/artifacts/15446583307): 46,371 bytes, SHA256 `628a0febfac0afec955c72a7528c78e081ae5e4b41521e25486dbb181f7659f9`; ZIP CRC passed. Internal TAR: 307,200 bytes, SHA256 `41a9326c1dd1057ea0c1df58a2135ead9cef29092f754c6d9c0a67696c255b0c`, 198 entries (17 `product.json`, 12 `listing.txt`, 152 files). Deploy job `142360130129` succeeded.

## General Windows EXE Build #366

- Run [#366](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491366): **2/2 succeeded**.
- Artifact [15447652728](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46564491366/artifacts/15447652728): 11,126,452 bytes; artifact digest `sha256:4b6b6e85b677d6c6e327ae94eaeb74811ce3f5500d29472134a3ee7a4549ee28`.

## Failure-log review

- Earlier Mainland Windows #629 failed in package-catalog tests: the manual index omitted the newest device-warranty manual and the finance series count assertions still expected 15 after the catalog had 16. The stale manual index and series counts were corrected in subsequent package/catalog updates; main #656 and current main #658 both passed 48/48, and current #658 package inspection/re-download passed.
- Earlier ABE #580 failed during test collection because `tests/test_mainland_store_waste.py` imported `src.store_waste` before that module existed on that commit. The module is present on current main, and ABE #596 and #597 passed their full test suites.
- Current main #658, ABE #597 and Windows EXE Build #366 have no failed jobs.

## Remaining release blockers — pending final acceptance

- `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The mismatch remains unresolved. No seller private key was accessed, uploaded, guessed, generated, replaced or rotated.
- The seller must use the original private key on a trusted Windows PC to export only its public PEM or SHA256 fingerprint with `tools/export_license_public_key.py`; do not send the private key. If the original key is unavailable locally, recover its existing secure backup rather than creating a replacement.
- Real Windows GUI/use-flow acceptance, seller-key match, license issue/activation, close/restart re-verification remain incomplete. Frozen EXE self-test is not a substitute for interactive GUI acceptance.
- **Release status: PENDING FINAL ACCEPTANCE.** The current main package is technically built and independently verified, but it must not be represented as fully sale-ready or listed as a fully accepted product set until the seller-key and real Windows activation gates pass.

---

# Latest checkpoint — 2026-11-30 (PR #166 merged; Main Windows #652, ABE #593 and Windows EXE #360 verified)

> This is the newest release checkpoint. Older sections remain historical records and must not be used as substitutes for this package.

## Repository and merged product change

- Product-code main HEAD: `3330e39da26ba5387a28ac39db956c684add31d7`.
- PR [#166 — Let receivables customer summary export choose historical cutoff](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/166) was squash-merged as the product-code commit above. PR head before merge: `df10c21089996de0765c45ec0b41261488f123d0`. Open PRs after merge: **0**.
- The offline Small Business Accounts Receivable & Reconciliation Assistant now asks for a statistical cutoff date (default today) before opening the customer-summary CSV save dialog. It accepts strict `YYYY-MM-DD`, rejects invalid dates before opening the save dialog, and passes the chosen cutoff into the existing historical invoice/receipt aggregation. The Chinese manual explains that invoices and actual receipts after the cutoff are excluded, so a customer balance can be re-exported as of a historical date.
- No JSON schema, product ID, backup format, production public key, seller private key, or external-service dependency changed.
- PR candidate Mainland Windows run [#651](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46413175100): **48/48 jobs succeeded** before merge. The earlier candidate run [#650](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46412801975) was superseded/cancelled after one stale source-assertion failure; the log showed `test_gui_exposes_invoice_receipt_aging_csv_and_backup_actions` still expected the former `_action(...)` call. The assertion was updated to require the cutoff prompt and `export_customer_summary_csv(path, cutoff)`; the new candidate run #651 passed 48/48.

## Main Mainland Windows release #652

- Main run [#652](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549): **48/48 jobs succeeded** on product-code commit `3330e39da26ba5387a28ac39db956c684add31d7`.
- Receivables assistant job `141832170243`: **173 tests passed in 2.40s**; `SELF_TEST_OK`; frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK`; process exit code 0.
- Single-product artifact [15375713476](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15375713476): 29,599,916 bytes; outer ZIP SHA256 `6993c3d7d91a4b76ed66f645d21aaf68ba14d022dc88a6e1edd5e6d5def47257`; nested delivery ZIP CRC passed. EXE: 15,076,909 bytes, SHA256 `a0fb54b6519fa51dd820b87ed12fd734e244c3609620af5a26b91e3a9b32b468`. Chinese manual: 5,935 bytes, SHA256 `a3f19a74dfef8d66d0491d0cd21bf0b3bea349f71e646768f14ad49def3abb4a`.
- Package job `141834097860` logged `MAINLAND_PACKAGE_INSPECTION_OK`, CRC passed, and `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`; the uploaded artifact re-download matched the inspected ZIP byte-for-byte. It also logged `MAINLAND_PACKAGE_CHUNKING_OK` (37 parts; 774,728,487 bytes; SHA256 match) and `MAINLAND_PACKAGE_CHUNK_GROUPING_OK` (8 groups).

## Latest mainland-phase1-customer-package — independently downloaded and verified

- Customer package artifact [15376198366](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15376198366): 774,949,186 bytes (GitHub artifact archive; direct connector download exceeds its 512 MB limit, so the inner ZIP was reconstructed from the bounded parts below).
- Manifest artifact [15376800010](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15376800010): 5,085 bytes.
- Eight group artifacts were downloaded: 01 [15375319624](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15375319624), 02 [15374949921](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15374949921), 03 [15376355587](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15376355587), 04 [15375189645](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15375189645), 05 [15375613536](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15375613536), 06 [15375553789](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15375553789), 07 [15374259971](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15374259971), 08 [15375174005](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073549/artifacts/15375174005). All 8 group ZIP CRC checks passed; all **37** extracted parts matched manifest byte counts and SHA256 values.
- Reassembled inner ZIP: **774,728,487 bytes**, SHA256 `eb2476bde2149e879dcdbe5e4c791e0c8db529cacedce761d7023cb4d9680bd7`; ZIP CRC passed; 100 entries, 98 files and 2 directories; **47 EXE files and 47 product manuals** (46 business tools plus the toolbox launcher, with one manual per EXE).
- All archive entries have timestamp `2026-11-30 12:02:36 UTC` (`2026-11-30 20:02:36 Asia/Shanghai`).
- The package README confirms local Windows operation without ChatGPT, VPN or external AI. The manual index, bundle catalog and package descriptions exist. The updated receivables manual includes the historical cutoff prompt and the invalid-date-before-save-dialog behavior.
- Bundle catalog: A Office Efficiency 5 / ¥29.9; B Store Operations 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal Affairs 3 / ¥19.9; F full bundle 46 business apps + launcher / ¥39.9. These are suggested prices, not verified transaction prices.

## Autonomous Business Engine #593

- Run [#593](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073704): build/deploy **2/2 succeeded** on commit `3330e39da26ba5387a28ac39db956c684add31d7`.
- Build job `141832169728`: **1,154 tests passed in 4.67s**; business, product and Xianyu factories completed. Market source status was `fallback: TimeoutError` with `The read operation timed out`; the engine used its built-in fallback data. This is a non-blocking market-data freshness limitation, not a Windows product build failure.
- Pages artifact [15374993463](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073704/artifacts/15374993463): 48,132 bytes, SHA256 `1d3ae382ef397dfe5592f854404c3be33e789da7c1579baec039375cf685cedf`; ZIP CRC passed. Internal TAR: 307,200 bytes, SHA256 `db00da22d3228c357239d55c9a00cdd3fdec29a204a9f2d714534e85a8083ff7`, 198 entries (17 `product.json`, 12 `listing.txt`, 152 files). Deploy job succeeded.

## General Windows EXE Build #360

- Run [#360](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073552): **2/2 succeeded**. Freelancer toolkit test job: 2 passed.
- Artifact [15375633575](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46414073552/artifacts/15375633575): 11,126,237 bytes; ZIP CRC passed; contains `FreelancerInvoiceKit.exe` (11,392,914 bytes), SHA256 `9e05e652d09347e43c5490c2cbac449d271d811ebf6f2cdde01aa670f3a4eaf1`.

## Failure-log review

- PR candidate #650 had one stale GUI source assertion after the customer-summary export was changed from a direct `_action` callback to a cutoff-date prompt. The exact failing test and assertion were identified in job `141827758521`; test source was corrected in commit `df10c21089996de0765c45ec0b41261488f123d0`. The next candidate run #651 passed **48/48**; merged main #652 also passed **48/48**.
- Earlier Mainland #629 package-catalog failures and the ABE fallback history remain documented in the preceding checkpoints. No failed jobs remain in Main #652, ABE #593 or Windows EXE Build #360.

## Remaining release blockers — pending final acceptance

- `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The mismatch remains unresolved. No seller private key was accessed, uploaded, guessed, generated, replaced or rotated.
- The seller must use the original private key on a trusted Windows PC to export only its public PEM or SHA256 fingerprint with `tools/export_license_public_key.py`; do not send the private key. If the original key is unavailable locally, recover its existing secure backup rather than creating a replacement.
- Real Windows seller-key match, license issue/activation, close/restart re-verification and GUI/data workflow acceptance remain incomplete.
- **Release status: PENDING FINAL ACCEPTANCE.** The customer package is technically built and independently verified, but it must not be represented as fully sale-ready or listed as a fully accepted product set until the seller-key and real Windows activation gates pass.

---

# Latest checkpoint — 2026-11-29 (PR #163 merged; Main Windows #638 and ABE #588 verified)

> This is the current release checkpoint. Older checkpoints below are retained as history; they are not substitutes for the current package.

## Repository and merged change

- Product-code main HEAD: `18e4ff411453fd7869307ec68c4f7fa10c8cccc4`.
- PR [#163 — Add condition filters and filtered report exports](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/163) was squash-merged as the commit above. Open PRs after merge: **0**.
- The Xianyu condition-report app now filters by grade, function-check result and inclusive inspection-date range; keyword search can be combined with those filters. The visible result set can be exported as formula-safe CSV or as a ZIP of per-item PDF reports. Full-ledger CSV export and manually selected batch PDF export remain available.
- No JSON schema, product ID, backup format, production license key, or external-service dependency was changed.
- PR candidate Mainland Windows run [#637](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46256270642): **47/47 jobs succeeded** before merge.

## Main Windows release #638

- Main run [#638](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46256740802): **47/47 jobs succeeded** on product commit `18e4ff411453fd7869307ec68c4f7fa10c8cccc4`.
- Xianyu condition-report job `141326949934`: **147 tests passed in 1.55s**; `SELF_TEST_OK`; `FROZEN_EXE_SELF_TEST_OK`; process exit code 0.
- Single-product artifact [15308860044](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46256740802/artifacts/15308860044): 55,519,236 bytes; outer ZIP SHA256 `e960e9ff5bb7cb3207103c521b2ed80437869868deaee4789cdf056bf5669742`; nested delivery ZIP CRC passed. EXE: 28,075,303 bytes, SHA256 `c6b7011551fcdc33897f6e9497a605a2108027f4bca1d553f90c1a46cdab131a`. Updated Chinese manual: 5,556 bytes.

## Latest mainland-phase1-customer-package — independently downloaded and verified

- Main customer package artifact [15308830037](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46256740802/artifacts/15308830037): 760,150,882 bytes (GitHub artifact archive).
- Manifest artifact [15308905371](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46256740802/artifacts/15308905371): 5,068 bytes.
- The eight bounded package groups were downloaded; all 37 constituent parts matched the manifest byte counts and SHA256 values. The inner customer ZIP was reconstructed and independently checked.
- Inner ZIP: **759,935,073 bytes**, SHA256 `29e489e2fca12feebea0ba69f0791423e95f22fd420328469b41a3f8612961d3`; CRC passed; 98 entries, 96 files and 2 directories.
- Contents: **46 EXE files and 46 Chinese Markdown manuals** (45 business products plus the toolbox launcher; the manual count includes the launcher manual). All expected README, manual index, bundle catalog and package description files exist.
- All archive timestamps: `2026-11-29 11:24:32 UTC` (`2026-11-29 19:24:32 Asia/Shanghai`).
- The updated condition-report manual inside the package includes the grade/function/date filters and both filtered export actions.
- Bundle catalog: A Office Efficiency 5 / ¥29.9; B Store Operations 17 / ¥29.9; C Finance & Transactions 16 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal Affairs 3 / ¥19.9; F complete bundle 45 business apps + launcher / ¥39.9. These are suggested prices, not verified transaction prices.
- GitHub's package workflow also passed ZIP inspection, upload, re-download and re-download verification.

## Autonomous Business Engine #588

- Run [#588](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46256740793): build/deploy **2/2 succeeded**.
- Build job `141326949182`: **1,110 tests passed in 7.15s**; market/source status `live`, error `null`; product and Xianyu factories completed.
- Pages artifact [15307604051](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46256740793/artifacts/15307604051): 46,380 bytes, SHA256 `e98a97384eca1e977753e0779ccf2a56072852999c1709e05ade96b703aaefc1`; ZIP CRC passed. Internal TAR: 307,200 bytes, SHA256 `e39dfde08ffbf2b8af6bc448b0e537d8b6f067b0b06c72a809a183c5b2b94b2a`, 198 entries (17 `product.json`, 12 `listing.txt`). Deploy job succeeded.
- General Windows EXE Build [#349](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46256740809): **2/2 succeeded**; test job reported 2 passed.

## Failure-log review

- Earlier Mainland run [#629](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46219071235) failed 7 package-catalog assertions across the Windows matrix. The concrete mismatch was stale expected counts of 15 versus the actual 16 products in series C, plus the manual index missing the newly added device-warranty manual. Current catalog is A/B/C/D/E = 5/17/16/4/3; the full package contains all 46 manuals. Main #635 and #638 subsequently passed their complete Windows matrices and package inspections. This historical failure is retained here for traceability, not treated as a current failure.
- No failed jobs remain in the latest Main #638, ABE #588 or PR #163 validation runs.

## Remaining release blockers — pending final acceptance

- `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The mismatch remains unresolved. No seller private key was accessed, uploaded, guessed, generated, replaced or rotated.
- The seller must use the original private key on a trusted Windows PC to export only its public PEM or SHA256 fingerprint with `tools/export_license_public_key.py`; do not send the private key. If the original key is unavailable locally, recover its existing secure backup rather than creating a replacement.
- Real Windows seller-key match, license issue/activation, close/restart re-verification and GUI/data workflow acceptance remain incomplete.
- **Release status: PENDING FINAL ACCEPTANCE.** The customer package is technically built and independently verified, but it must not be represented as fully sale-ready or listed as a fully accepted product set until the seller-key and real Windows activation gates pass.

---

# Latest checkpoint — 2026-11-29 (PRs #159–#161 merged; main Windows #635 and latest ABE #585 verified)


## Verified main product release checkpoint — 2026-11-29

### Repository and merged change

- Main HEAD at this release-ledger checkpoint: `d3a7d8134fd32c076aa02911fd5926ead235f1b2` (documentation-only squash merge of PR #161); product-code release commit: `2cdd81762980c8696fc77b383d770aa607f3e9a9`.
- Merged PR [#159 — Add filtered warranty report export to Xianyu device ledger](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/159); PR head `6698b0697bcf608f434bf820541ad43802591fab`; squash merge commit is the product-code release commit above. Open PRs at verification: **0**.
- Merged PR [#160 — Record verified main release #635 and final acceptance blockers](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/160); documentation-only squash merge commit `f8199da767aef4207671a8fd18642f368bfb650e`. It did not change product source or trigger a new Mainland Windows build; the latest product-code Windows release therefore remains run #635 on `2cdd81762980c8696fc77b383d770aa607f3e9a9`. Open PRs after PR #160: **0**.
- Merged PR [#161 — Correct current main HEAD and record ABE run #584](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/161); documentation-only squash merge commit `d3a7d8134fd32c076aa02911fd5926ead235f1b2`. It did not change product source or trigger a new Mainland Windows build; run #635 remains the latest product-code Windows release. Open PRs after PR #161: **0**.
- PR #159 adds a separate filtered report CSV export to the offline device-warranty ledger. It follows the current keyword, device-state and warranty-state filters; includes derived warranty status and remaining warranty days; leaves the raw serial-number column blank; protects spreadsheet formulas; and preserves the original round-trip ledger CSV export unchanged. The Chinese manual distinguishes the filtered report from the re-import template.
- The report feature adds regression coverage for filter selection, formula-injection protection, serial redaction and empty reports. No license key, product ID, JSON persistence schema, backup format or external-service behavior changed.

### Main Mainland Windows release

- [Mainland Windows EXE run #635](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236), run ID `46221525236`, head `2cdd81762980c8696fc77b383d770aa607f3e9a9`: **47/47 jobs succeeded; zero failed jobs**. The 46 product matrix builds and the Phase 1 customer delivery package job all completed successfully.
- Device-warranty job `141217077889`: **159 tests passed in 1.92s**; `SELF_TEST_OK`; PyInstaller 6.22.3; `FROZEN_EXE_SELF_TEST_OK` (process exit code 0).
- Standalone device-warranty artifact [15293557774](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15293557774): 29,604,771 bytes; outer SHA256 `11af93696f322c091a1a5fc99df86def156b37f31ae590a1777c435a01c69017`. The EXE is 15,079,719 bytes, SHA256 `9891a3538d773eaa8d0f0b3c93ce8d151d3251d7746ae6ec3bfb39cb45ca4810`. Nested delivery ZIP and outer ZIP CRC both passed; the nested ZIP contains the EXE, mainland README and the updated Chinese manual. Manual SHA256: `d0cedfa2bb74a69820bac99c3c7594fe6d09d690d4f9a1a287e2692b8d05fbae`.
- Customer package artifact [15294580596](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15294580596): 760,136,950 bytes; GitHub artifact ZIP digest SHA256 `5f765212bdab7732c09b201fa24aaa7aa7622d2ab345ae88b0b61b02b2937e92`.
- Reassembled inner `Phase1-Mainland-Windows-Tools.zip`: **759,919,821 bytes**, SHA256 `9259c9cd214405b0690c4d5e8bf3cea4d627ad9b17c1a91b0280c630e5a4329a`; ZIP CRC passed. It contains 98 entries (96 files and 2 directories), **46 EXEs and 46 product manuals**. There are 47 Markdown files under the manuals directory because it also includes the manual index README. All 98 ZIP entries have timestamp `2026-11-29 03:46:00 UTC`.
- The package job independently re-downloaded the uploaded customer package and logged `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`; its re-inspection matched the inspected ZIP byte-for-byte. The workflow also logged `MAINLAND_PACKAGE_INSPECTION_OK`, `MAINLAND_PACKAGE_CHUNKING_OK` (37 parts; 759,919,821 bytes; matching SHA256) and `MAINLAND_PACKAGE_CHUNK_GROUPING_OK` (8 groups).
- Manifest artifact [15293884222](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15293884222): 5,070 bytes. Group artifacts: 01 [15293699430](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15293699430), 02 [15294462255](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15294462255), 03 [15294700054](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15294700054), 04 [15294472070](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15294472070), 05 [15294377627](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15294377627), 06 [15294650267](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15294650267), 07 [15294467213](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15294467213), 08 [15294650282](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15294650282). Every group ZIP CRC passed; all 37 extracted chunk byte counts and SHA256 values matched the manifest; concatenation reproduced the exact inner ZIP SHA256 and byte count above.
- Independent category-series artifact [15293494826](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525236/artifacts/15293494826): 745,490,328 bytes.
- Bundle catalog in the inspected package: A office efficiency 5 tools / ¥29.9; B store operations 17 / ¥29.9; C finance and transactions 16 / ¥29.9; D contracts, engineering and property 4 / ¥29.9; E customer and personal tasks 3 / ¥19.9; F full series 45 business tools plus toolbox launcher / ¥39.9. These are suggested prices only and remain unvalidated by actual Xianyu sales.

### Autonomous Business Engine and general Windows workflow

- [Autonomous Business Engine run #583](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525259), run ID `46221525259`, same main HEAD: build and deploy **2/2 succeeded**. Build job `141217077107`: **1,107 tests passed in 7.03s**; business engine, product factory and Xianyu factory steps completed. The optional external market-data source reported `fallback: HTTPError`; fallback data was used and the workflow still completed successfully.
- ABE Pages artifact [15293587508](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525259/artifacts/15293587508): 46,395 bytes; ZIP CRC passed; outer SHA256 `3322309f4526b46783aa29bf1b6be33e79873cb67ee7b3f8ec3d946f1e407efd`. Internal TAR: 307,200 bytes; SHA256 `6f924dc2f1b6be241facfc7395275939b7e17c8b1d69cc3aec0ce1e91cc7fa0e`; 198 entries (152 files), including 17 `product.json` and 12 `listing.txt` files.
- Latest ABE run after the documentation-only PR [#160](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/160): [run #584](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46222126182), run ID `46222126182`, head `f8199da767aef4207671a8fd18642f368bfb650e`: build/deploy **2/2 succeeded**; build job `141218977814` reported **1,107 tests passed in 6.51s**, market status `live`, `error: null`. This run is documentation-only relative to product code; Mainland Windows #635 remains the latest product build. Pages artifact [15294710474](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46222126182/artifacts/15294710474): 46,404 bytes; ZIP CRC passed; outer SHA256 `38dbae985a1b8ded212ad09450a9fa778aa870e0f198ff6a125b6fb48a47ee85`; internal TAR 307,200 bytes, SHA256 `800a60a4c85c2fe3b3c6ae0f960aef03ee44b6e7eece7f5ab7a649ecb4efe823`, with 198 entries (152 files), 17 `product.json` and 12 `listing.txt` files.
- Latest ABE run after documentation-only PR [#161](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/161): [run #585](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46222259227), run ID `46222259227`, head `d3a7d8134fd32c076aa02911fd5926ead235f1b2`: build/deploy **2/2 succeeded**; build job `141219396792` reported **1,107 tests passed in 8.97s**, market status `live`, `error: null`. This is a documentation-only follow-up; Mainland Windows #635 remains the latest product build. Pages artifact [15293944795](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46222259227/artifacts/15293944795): 46,394 bytes; ZIP CRC passed; outer SHA256 `befc9be604925cfa65ef7a4e6709aaaeb4792b54d4d0dd0c11f17bdf50f4572e`; internal TAR 307,200 bytes, SHA256 `6e98b100308bc4b9e920e0ed6ff074e80fa692f54811b89ddfb5c273e95a905c`, with 198 entries (152 files), 17 `product.json` and 12 `listing.txt` files.
- [General Windows EXE Build #346](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46221525225), run ID `46221525225`: test and build jobs **2/2 succeeded**; the test job reported 2 passed.

### Failure-log review

- Earlier ABE run #580, run ID `46217489727`, failed during test collection at older commit `2c7ed1a93ad7bc02811ae6fa61f2b2cc32eae9ca`: `ImportError: cannot import name 'store_waste' from 'src'` in `tests/test_mainland_store_waste.py`. This failure is not present on current main: subsequent ABE #582 and #583 passed 1,105 and 1,107 tests respectively; current #583 deploy succeeded.
- Current main Mainland Windows #635 has no failed jobs. No failure was hidden or relabelled as a pass.

### License and final acceptance blockers

- `src/license.py` embedded public-key DER SHA256 remains `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256 remains `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The public-key mismatch remains unresolved. No seller private key was accessed, uploaded, guessed, generated, replaced or rotated. Code-side license-path/product/signature tests remain permitted and the mismatch remains documented.
- Genuine Windows GUI/data-workflow acceptance and seller-side real issue/activate/close/restart re-verification have **not** been completed. A frozen EXE self-test is not a substitute for that genuine GUI/activation test.
- Seller action required: on a trusted Windows PC holding the original seller key, export only the public PEM or SHA256 fingerprint using the existing export procedure; share only that public material/fingerprint, never the private key. Do not create or rotate a replacement key to conceal the mismatch.
- Products remain local/offline and do not require VPN, ChatGPT, external AI, Xianyu API, account integration or cloud runtime.
- **Release status: PENDING FINAL ACCEPTANCE.** The current main Windows build and customer package are verified, but the release is not yet authorized to be represented as fully sale-ready until seller-key match, genuine Windows activation/restart and GUI/use acceptance pass.


## Repository state

- Main product-code commit: `c7a816534ffd5caf0336dc3cfc8581f4d9870f79` (squash merge of PR [#156](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/156)); final PR head: `31bdf0edbe3bb0a2142b56ae1538be25451cc4f0`.
- PR #156 adds atomic multi-select deletion to the offline Xianyu pre-sale condition report utility. `ConditionStore.delete_many()` validates the full ID set before one persistence write; the existing single-delete API delegates to it. The Tkinter UI supports Ctrl/Shift selection and confirms the selected count before deletion. The Chinese manual and frozen-EXE self-test were updated.
- PR #156 commits: `71e5edfe1120b4750e50c8b5e2df274b5f05626e` (feature), `d3045b7d6ad84dc50ca4fb99609c9b4be3d90a90` (align empty-selection validation wording with regression assertion), and `31bdf0edbe3bb0a2142b56ae1538be25451cc4f0` (clarify backup guidance).
- Current main HEAD at this checkpoint: `c7a816534ffd5caf0336dc3cfc8581f4d9870f79`. Open PRs after merge: 0.
- No license key, product ID, JSON schema, backup format, or external-service behavior was changed. No VPN, ChatGPT, external AI, Xianyu API, account integration, or cloud dependency was added to the local Windows product.

## PR candidate validation — Mainland Windows run #613

- [PR candidate Mainland Windows run #613](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46141701350), run ID `46141701350`, head `31bdf0edbe3bb0a2142b56ae1538be25451cc4f0`: **45/45 jobs succeeded**, zero failed jobs.
- Condition-report job [140968893597](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46141701350/job/140968893597): **140 passed in 2.09s**, `SELF_TEST_OK`, PyInstaller 6.22.3, and `FROZEN_EXE_SELF_TEST_OK` with process exit code 0.
- Earlier run #611 had one regression assertion failure (139 passed, 1 failed): the empty-selection error text was `请选择至少一条要删除的质检记录`, while the test expected the contiguous phrase `至少选择一条`. Commit `d3045b7` aligned the message; the latest candidate #613 passed. Run #612 was superseded/cancelled by the next commit, not a product failure.

## Latest main Mainland Windows EXE — run #614

- [Mainland Windows EXE run #614](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749), run ID `46142207749`, event `push`, head `c7a816534ffd5caf0336dc3cfc8581f4d9870f79`: **45/45 jobs succeeded**, zero failed or cancelled jobs.
- Condition-report job [140970406998](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/job/140970406998): **140 passed in 2.05s**, `SELF_TEST_OK`, PyInstaller 6.22.3, and `FROZEN_EXE_SELF_TEST_OK` with process exit code 0.
- Main single-product artifact [15262147074](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15262147074): 55,514,538 bytes; outer ZIP SHA256 `0e32e932ad02634ba02efd7c1aa394263d50c44ac31377782318a5b1077f1568`. Downloaded and checked: outer ZIP CRC passed; nested delivery ZIP 27,746,858 bytes, SHA256 `1f7bbc25b8e1b6c2761509c88962a0f77a2b44a83b36a77dac31af3564dff583`, CRC passed; EXE 28,072,725 bytes, SHA256 `ca0c2ff626a60859976e0e47425a915d5aee07a8a8ddfa32f7f03c12fdd8d7fd`. The embedded Chinese manual documents Ctrl/Shift multi-select and count-confirmed batch deletion.
- Package job [140971094183](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/job/140971094183) completed all package steps successfully: `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK` (uploaded artifact reinspection matched the inspected package), and `MAINLAND_PACKAGE_CHUNKING_OK parts=35 bytes=730335620 sha256=d15a89eee5dd38bcae04020120b7936f18d0058d8a2d6da10961fb1c14335e1e`.
- Main customer-package artifact [15262560899](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15262560899): 730,543,769 bytes; GitHub artifact digest `sha256:b375e1e45940b102f497ed82e09f7c13dae084a1c2948087cbdc5f2e30f079ca`. It exceeds the connector's 512 MiB single-download limit, so the inner customer ZIP was independently reconstructed from all eight bounded chunk-group artifacts and verified against the manifest.
- Manifest artifact [15262685855](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15262685855): 4,902 bytes. Reconstructed inner ZIP: **730,335,620 bytes**, SHA256 `d15a89eee5dd38bcae04020120b7936f18d0058d8a2d6da10961fb1c14335e1e`. All eight group ZIP CRC checks passed; all 35 chunk sizes and SHA256 values matched the manifest; inner ZIP CRC passed.
- Reconstructed package contents: **94 ZIP entries / 92 files / 44 EXEs / 44 product manuals**, plus the `说明书/README.md` index. The 44 EXEs comprise 43 business tools plus the toolbox launcher. All 92 files have timestamp **2026-11-28 12:00:18 UTC**. The new batch-delete instructions are present in `43-闲鱼售前质检与成色报告助手-用户说明书.md`.
- Customer package `套餐说明.txt`, `分类套餐目录.md`, `README-大陆版.md`, and the manual index were inspected. Catalog: A office efficiency 5 tools / suggested ¥29.9; B store operations 16 / ¥29.9; C finance/trading 15 / ¥29.9; D contracts/engineering/property 4 / ¥29.9; E customer/personal 3 / ¥19.9; F full series 43 business tools plus launcher / ¥39.9. Prices are unverified market-test suggestions, not actual transaction prices.
- Chunk-group artifact IDs: group 01 [15261907576](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15261907576); group 02 [15262675866](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15262675866); group 03 [15262900290](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15262900290); group 04 [15261956981](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15261956981); group 05 [15262855569](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15262855569); group 06 [15262790656](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15262790656); group 07 [15262940028](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15262940028); group 08 [15262590992](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15262590992).
- Independent category-series artifact [15262067612](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207749/artifacts/15262067612): 715,897,126 bytes. Package-job log reported `SERIES_PACKAGE_OK` for all five ZIPs and `SERIES_CATALOG_OK`: A 89,154,311 bytes; B 262,419,611; C 247,548,391; D 72,281,918; E 44,282,086. The combined 715 MB series artifact was not independently downloaded; its five package/CRC success markers and catalog were checked in the workflow log, and the catalog text was independently inspected in the customer ZIP.

## Autonomous Business Engine — run #578

- [ABE run #578](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207681), run ID `46142207681`, head `c7a816534ffd5caf0336dc3cfc8581f4d9870f79`: build/deploy **2/2 succeeded**.
- Build job [140970405994](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207681/job/140970405994): **1,054 tests passed in 4.06s**; product factory and Xianyu factory completed.
- HN research source returned `HTTP Error 502: Bad Gateway`; the ABE used its existing fallback dataset. This did not fail the build or deployment, but live-source freshness is limited for this run.
- Deploy job [140970473091](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207681/job/140970473091) reported Pages deployment success.
- Pages artifact [15261987366](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207681/artifacts/15261987366): 46,392 bytes; downloaded ZIP CRC passed; internal TAR 307,200 bytes, SHA256 `8994d686cd8388ef488e5a4b26d6a8021cb82008ff95523de9dc4f435598f996`, with 198 entries (17 `product.json` and 12 `listing.txt` files).

## Windows EXE Build — run #337

- [Windows EXE Build run #337](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207684): test/build **2/2 succeeded**; `tests/test_freelancer_toolkit.py`: **2 passed in 0.30s**.
- Artifact [15262456478](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46142207684/artifacts/15262456478): 11,124,395 bytes; downloaded ZIP CRC passed and contains `FreelancerInvoiceKit.exe`.

## Failure review and remaining blockers

- Latest main Mainland Windows run #614: zero failed jobs. Package inspection, upload, post-upload re-download verification, chunk creation, and all eight chunk-group uploads succeeded.
- The only recent regression failure was in superseded PR run #611: a test expected the empty-selection message to contain `至少选择一条`, but the initial wording was `请选择至少一条要删除的质检记录`. Commit `d3045b7` corrected the wording; candidate run #613 and main run #614 both passed 45/45.
- The embedded public key in `src/license.py` remains different from `config/mainland_license_public_key.pem`. SHA256 fingerprints (DER public-key bytes): embedded `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; config `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. The local-only helper `tools/export_license_public_key.py` reads the seller's private key on the seller's trusted Windows PC and outputs only the corresponding public PEM and SHA256 fingerprint. No seller private key was requested, uploaded, created, guessed, or replaced.
- A CI frozen-EXE self-test is not a substitute for genuine seller-side Windows GUI/use-flow acceptance. Real seller-key match, license issue/activate, close/restart re-verification, and GUI/data workflow acceptance remain incomplete.
- **Release status: PENDING FINAL ACCEPTANCE.** The latest main build and customer package are independently verified, but they must not be listed or represented as fully sale-ready until genuine Windows GUI acceptance and seller-key-matched license activation/restart verification pass.

---

# Latest checkpoint — 2026-11-28 (PR #154 merged; main Mainland Windows run #610 verified)

## Repository state

- Main product-code commit: `670dfa877f89de8c26a5f240ce5f1e25c9f03e9d` (squash merge of PR [#154](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/154)); final PR head: `cfa0cf44f6080a63d04f5f4b5ad525e36a0ca709`.
- PR #154 adds multi-select batch PDF report export to the offline Xianyu pre-sale condition report utility. The ZIP contains one buyer-facing PDF per selected item, a formula-safe UTF-8 BOM CSV index, usage notes, and a SHA256 manifest. Windows-invalid/reserved path components are sanitized; record IDs are capped at 64 characters; ZIP CRC is checked before atomic replacement. The Chinese manual was updated.
- Current main HEAD at this checkpoint: `670dfa877f89de8c26a5f240ce5f1e25c9f03e9d`. Open PRs after merge: 0.
- No VPN, ChatGPT, external AI, Xianyu API, account integration or cloud dependency was added.

## PR candidate validation — Mainland Windows run #609

- [PR candidate Mainland Windows run #609](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46101994286), run ID `46101994286`, head `cfa0cf44f6080a63d04f5f4b5ad525e36a0ca709`: **45/45 jobs succeeded**, zero failed jobs.
- Condition-report job [140846279236](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46101994286/job/140846279236): **139 passed in 1.97s**, `SELF_TEST_OK`, PyInstaller 6.22.3, and `FROZEN_EXE_SELF_TEST_OK` with process exit code 0.
- Candidate single-product artifact [15246555642](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46101994286/artifacts/15246555642): 55,510,632 bytes; artifact SHA256 `b54b16ecf915354e2427d25b312eda042b312dc820e573611b8fc5215b1097ea`. Downloaded and checked: outer and inner ZIP CRC passed; the nested delivery ZIP is 27,744,736 bytes, SHA256 `e5a47e14a5e3eb65f99795303dc47999834b8c8edb1068dee663313fac8b4e2c`; EXE is 28,071,244 bytes, SHA256 `fcc74dbe0a8b7460c94e431e282145a59dfa8f7b1995ada478ca1e74693d3cc1`; the Chinese manual includes the batch-export workflow.
- Candidate customer-package artifact [15246346517](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46101994286/artifacts/15246346517): 730,550,510 bytes; GitHub artifact digest `sha256:9271a819bd82b56e9ac655fd2f50efe3322f03237a0e4aae8f0fa4ac39102a04`. Manifest artifact [15246531118](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46101994286/artifacts/15246531118). Independently reconstructed from 35 chunks across eight groups: inner ZIP 730,342,189 bytes, SHA256 `3d376271daaf2494de7126a3a763b41ebf91ab2aaeb7a55fac259711b08c90be`; ZIP CRC passed; 94 entries / 92 files / 44 EXEs / 44 product manuals (plus one manual index); all manifest file sets, chunk sizes and chunk SHA256 values matched. All 92 files have timestamp 2026-11-28 03:19:56 UTC.

## Latest main Mainland Windows EXE — run #610

- [Mainland Windows EXE run #610](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016), run ID `46102545016`, event `push`, head `670dfa877f89de8c26a5f240ce5f1e25c9f03e9d`: **45/45 jobs succeeded**, zero failed jobs (44 product/launcher builds plus the customer-package job).
- Condition-report job [140848005837](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/job/140848005837): **139 passed in 2.04s**, `SELF_TEST_OK`, PyInstaller 6.22.3, and `FROZEN_EXE_SELF_TEST_OK` with process exit code 0.
- Main single-product artifact [15245912046](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15245912046): 55,512,023 bytes; artifact SHA256 `78b2150267b977591c16a1feeed5708cc360baeb8ebc9ba06605b9a75c5bcd8d`. Downloaded and checked: outer ZIP CRC passed; nested delivery ZIP 27,745,483 bytes, SHA256 `186de3f0587c94181b188771240b95a1986f4d57adc76563e524d9692483a778`, CRC passed; EXE 28,071,190 bytes, SHA256 `583ec36390c9e9cc326c954b32aa829746ae5d76b5ffeee1836ab97ebac0ddb8`; manual contains the batch-export feature.
- Package job [140848810976](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/job/140848810976) logged `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`, and `MAINLAND_PACKAGE_CHUNKING_OK parts=35 bytes=730339427 sha256=73bf604d9af21250ecdae4852cb33b15b41e6025e33bbb45786a6a3eda02649a`. The first post-upload download attempt returned “Artifact not found”; the workflow retry succeeded, the re-downloaded package matched, and no job failed.
- Main customer-package artifact [15246402465](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246402465): 730,547,231 bytes; GitHub artifact digest `sha256:ddb97766fbd3a0dc96ab65cbc79def2f36a12609c1382abaf2524015b6c293ae`. The artifact exceeds the connector's 512 MiB single-download limit, so it was reconstructed from the eight independently downloaded chunk-group artifacts and checked against the manifest. Manifest artifact [15246587003](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246587003): 4,902 bytes; GitHub artifact digest `sha256:fe8889cbbd77363da377f80213a8e73c3f16af4cb6385c10de5f70c3887bf865`.
- Reconstructed inner ZIP: **730,339,427 bytes**, SHA256 `73bf604d9af21250ecdae4852cb33b15b41e6025e33bbb45786a6a3eda02649a`. All eight group ZIP CRC checks passed; all 35 chunk sizes and SHA256 values matched the manifest; inner ZIP CRC passed; manifest EXE/manual file sets matched exactly. Contents: 94 ZIP entries, 92 files, 44 EXEs, 44 product manuals, plus one `说明书/README.md` index. All 92 files have timestamp **2026-11-28 03:26:42 UTC**. The new batch-export manual is present.
- Chunk-group artifact IDs: group 01 [15246437497](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246437497); group 02 [15246587026](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246587026); group 03 [15246472352](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246472352); group 04 [15246616455](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246616455); group 05 [15246502374](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246502374); group 06 [15246626094](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246626094); group 07 [15246502386](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246502386); group 08 [15246641011](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246641011).
- Independent category-series artifact [15246352466](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545016/artifacts/15246352466): 715,898,082 bytes; GitHub artifact digest `sha256:53e2c5fb1a4199d0a8f2f9dccbcafd7bfc46768d79e582ddf4e500e139af5483`. The package job logged `SERIES_PACKAGE_OK` for all five ZIPs and `SERIES_CATALOG_OK`: A office 89,158,259 bytes (5 tools); B store operations 262,413,072 bytes (16); C finance/trading 247,552,067 bytes (15); D contracts/engineering/property 72,284,539 bytes (4); E customer/personal 44,279,231 bytes (3). The separate 715 MB combined series artifact was not independently downloaded because it exceeds the connector's 512 MiB limit; its per-series build/CRC success is recorded in the package-job log. The customer ZIP's `套餐说明.txt`, `分类套餐目录.md`, and manifest catalog were independently inspected.
- Bundle catalog: A office efficiency, 5 tools, suggested ¥29.9; B store operations, 16, suggested ¥29.9; C finance/trading, 15, suggested ¥29.9; D contracts/engineering/property, 4, suggested ¥29.9; E customer/personal, 3, suggested ¥19.9; F full series, 43 business tools plus toolbox launcher, suggested ¥39.9. Prices remain market-test suggestions, not verified transaction prices.

## Autonomous Business Engine — run #575

- [ABE run #575](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545014), run ID `46102545014`, head `670dfa877f89de8c26a5f240ce5f1e25c9f03e9d`: build/deploy **2/2 succeeded**.
- Build job [140848005251](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545014/job/140848005251): **1,053 tests passed in 6.60s**; product factory and Xianyu factory completed.
- HN research source returned `HTTP Error 502: Bad Gateway`; the ABE used its existing fallback dataset. This did not fail the build or deployment, but the source outage is recorded as a non-blocking freshness limitation.
- Deploy job [140848112357](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545014/job/140848112357) reported Pages deployment success.
- Pages artifact [15246401704](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545014/artifacts/15246401704): 46,398 bytes; SHA256 `c4c5a723d1aa56c48ae5349206fe1a1249838908c1774131ca701f941fc4a116`. Downloaded ZIP CRC passed; internal TAR is 307,200 bytes, SHA256 `57003aa0abaecfb37c7a9d2787d6765551ffdd5f5f7b6ce1727bea51fb8021d8`, with 198 entries (17 `product.json` and 12 `listing.txt` files).

## Windows EXE Build — run #335

- [Windows EXE Build run #335](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545035): test/build **2/2 succeeded**; `tests/test_freelancer_toolkit.py`: **2 passed in 0.56s**.
- Artifact [15245464793](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/46102545035/artifacts/15245464793): 11,125,896 bytes; SHA256 `a6781483e255c519e5a3c303844c7b28166840b0ca71beadd1b23e4472bd2ec7`. Downloaded ZIP CRC passed; contains `FreelancerInvoiceKit.exe` (11,392,571 bytes, SHA256 `21ebc3f830e6f196300635dd1fc216e29c765ecc4447d57f907b4232de07726c`).

## Failure review and remaining blockers

- Latest main Mainland Windows run #610: zero failed jobs. The package artifact download had one transient “Artifact not found” response; the configured retry succeeded, re-download verification passed, and the package job completed successfully.
- The latest ABE run completed successfully but used fallback market data after the HN source returned HTTP 502. This is not a Windows EXE packaging blocker, but live-source freshness remains limited for that run.
- The embedded public key in `src/license.py` remains different from `config/mainland_license_public_key.pem`. SHA256 fingerprints (DER public-key bytes): embedded `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; config `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. The mismatch remains documented; no seller private key was requested, uploaded, created, guessed or replaced.
- A CI frozen-EXE self-test is not a substitute for a genuine seller-side Windows GUI/use-flow acceptance. Real seller-key match, license issue/activate, close/restart re-verification and GUI/data workflow acceptance remain incomplete.
- **Release status: PENDING FINAL ACCEPTANCE.** The latest main build and customer package are independently verified, but they must not be listed or represented as fully sale-ready until genuine Windows GUI acceptance and seller-key-matched license activation/restart verification pass.

---

# Latest checkpoint — 2026-11-27 (PR #149 merged; Mainland Windows run #589 and ABE run #569 verified)

## Repository state

- Product-code commit built by the current release: `8e81b66ba680c27446aba02f431deddcf9844b26`.
- PR [#147 Add offline Xianyu inquiry conversion and negotiation review utility](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/147) was squash-merged at `8e81b66ba680c27446aba02f431deddcf9844b26`; final PR head: `86d579517dad3d37fa540d220c2a29b3640f8a71`.
- Current open PRs after merge: 0.
- The new offline Windows utility records inquiries, asking prices, buyer offers, seller counteroffers, deal outcomes, follow-up dates and conversion/discount metrics. It includes local JSON persistence, safe CSV import/export, SHA256 backup/restore, a Tkinter GUI and a Chinese manual. No VPN, ChatGPT, external AI, marketplace API, Xianyu account integration or cloud service is required.

## PR candidate validation — Mainland Windows run #586

- [PR candidate Mainland Windows run #586](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934226374): **43/43 jobs succeeded**, zero failed jobs.
- Negotiation-review job [140293645708](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934226374/job/140293645708): **159 passed in 1.52s**, `SELF_TEST_OK`, PyInstaller 6.22.3, and `FROZEN_EXE_SELF_TEST_OK` with process exit code 0.
- Candidate single-product artifact [15170037835](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934226374/artifacts/15170037835): 29,597,652 bytes; artifact SHA256 `63f1f808a43fe8f3d5849be5789ede21f708265d26e3135ad29466f3360de084`. Downloaded and checked: outer ZIP CRC passed; inner delivery ZIP CRC passed; contains the EXE, mainland README and the Chinese manual. Candidate EXE SHA256 `6ee9c6d1f7860845a8dcf1faacbd596bb9659454a84ed018ba082588d7e68821`.
- Candidate customer-package artifact [15169448006](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934226374/artifacts/15169448006): 675,034,267 bytes; GitHub artifact digest `sha256:af8b7db91cb07f8322b0c199334390ea49bd69f8d6cb3ef3d37fc2e50195a10b`. Manifest artifact [15169214803](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934226374/artifacts/15169214803); inner ZIP 674,842,348 bytes, SHA256 `e5ac7b608a73b7e6b0daa8fc732d9aedb8dea697f6b37bedb8c632c9bde7a957`; 42 EXEs, 42 product manuals, ZIP CRC passed. All 33 chunks across eight groups matched manifest sizes and SHA256 values.

## Latest main Mainland Windows EXE — run #587

- [Mainland Windows EXE run #587](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934942311), run ID `45934942311`, event `push`, head `8e81b66ba680c27446aba02f431deddcf9844b26`, completed success: **43/43 jobs succeeded**, zero failed jobs (41 business-tool builds + toolbox launcher + customer package).
- Negotiation-review job [140295874037](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934942311/job/140295874037): **159 passed in 1.18s**; `SELF_TEST_OK`; PyInstaller 6.22.3; `FROZEN_EXE_SELF_TEST_OK`, process exit code 0.
- Main single-product artifact [15170520203](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934942311/artifacts/15170520203): 29,595,849 bytes; artifact SHA256 `ed3303e434ec7f0ea40c5c4ef7f62df92ab5cf258d1160c2595eeee2c801bba7`. Downloaded outer ZIP CRC passed. EXE: 15,074,952 bytes, SHA256 `2b9af75743bc336c4fd9a8ef32826512a11c7c77143a1ffa80be7538d50ad55b`. Nested delivery ZIP: 14,791,274 bytes, SHA256 `7afdbdef1769b85365e05ed3e2f87161571b66ef7e5f2dc1635cce849905c3c5`, CRC passed; it contains the EXE, mainland README and Chinese manual.
- Package job [140296807113](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934942311/job/140296807113) logged `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK` (uploaded artifact reinspection matched the original package metadata byte-for-byte), and `MAINLAND_PACKAGE_CHUNKING_OK parts=33 bytes=674833603 sha256=35d86eb5f6eee7c791f7d75eb3ac1e510ea78b569ff04b1c6e79a062a8bb47fa`.
- Main customer package artifact [15170466211](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934942311/artifacts/15170466211): 675,026,121 bytes; GitHub artifact digest `sha256:5d8bd87b0f1a6a4c6742a01e4ba7e509b3c9bbec4d73ba252d3f174212a8af0d`. It exceeds the connector's 512 MiB single-download limit, so the customer ZIP was independently reconstructed from the manifest and all eight bounded group artifacts.
- Manifest artifact [15170645529](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934942311/artifacts/15170645529): 4,748 bytes; GitHub artifact digest `sha256:b1c4f4fc61c6513afe22fe97c67dd4720dab79d5bebab117a8f4a38d67cfa6bc`.
- Eight group artifacts: 01 [15170590750], 02 [15169869954], 03 [15170109576], 04 [15170269004], 05 [15170114770], 06 [15170194293], 07 [15170014703], 08 [15170590783]. All eight downloaded group ZIPs passed outer CRC checks. All 33 chunk byte counts and SHA256 values matched `package-chunks/chunk-groups.json`.
- Reassembled inner `Phase1-Mainland-Windows-Tools.zip`: **674,833,603 bytes**, SHA256 `35d86eb5f6eee7c791f7d75eb3ac1e510ea78b569ff04b1c6e79a062a8bb47fa`; inner ZIP CRC passed. It contains 90 entries (88 files, 2 directories), **42 EXEs** (41 business tools + 1 toolbox launcher), and **42 product/launcher manuals** (41 business-tool manuals + launcher manual; the manual-index README is separate). Every inner ZIP file entry timestamp is `2026-11-27 03:38:08 UTC`.
- Verified bundle descriptions and actual embedded catalog:
  - A — Office efficiency: 5 tools, suggested ¥29.9.
  - B — Store operations: 15 tools, suggested ¥29.9.
  - C — Finance and transactions: 14 tools, suggested ¥29.9.
  - D — Contracts, construction and property: 4 tools, suggested ¥29.9.
  - E — Customer and personal affairs: 3 tools, suggested ¥19.9.
  - F — All 41 business tools + toolbox launcher, suggested ¥39.9.
- The separate `mainland-phase1-series-packages` artifact [15170620517] (660,370,182 bytes; digest `sha256:5e5277f2512fb28b4e38bb257122270847ab394c8e80b7027fb5d41434867e9e`) was generated successfully but not independently downloaded/CRC-checked in this checkpoint. The combined customer ZIP's catalog and bundle descriptions were verified. Prices remain unvalidated suggestions, not actual Xianyu sales.

## Latest Autonomous Business Engine — run #565

- [Autonomous Business Engine run #565](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934942341), run ID `45934942341`, event `push`, head `8e81b66ba680c27446aba02f431deddcf9844b26`, build/deploy **2/2 success**.
- Build job [140295873564](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934942341/job/140295873564): **1,023 passed in 6.09s**; generated 12 product pages and 12 Xianyu listing files. The optional Hacker News opportunity source timed out with `URLError`; the configured fallback path completed. This is a non-blocking live-source limitation, not a successful live-source fetch.
- Pages artifact [15170263364](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934942341/artifacts/15170263364): 46,399 bytes; SHA256 `6d0fb234342086bb506e5112b477e0472e5a51551e4e3f78504b45f024d6746b`. Downloaded and checked: outer ZIP CRC passed; inner `artifact.tar` is 307,200 bytes, SHA256 `b6d05baeabdcf3310290f79a03695b81501784921f401ff502713c978e9e680e`; 198 TAR entries (152 files), including 17 `product.json` and 12 `listing.txt`. Deploy job [140296096081](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45934942341) succeeded.

## Failure-log review and corrections

- Historical PR run #581 failed in package chunk grouping: the configured group limit was 80 MiB while the first group contained 100 MiB. The grouping limit was raised to 120 MiB; candidate runs #584 and #586 and main run #587 then passed package inspection and chunking.
- PR run #585's new regression test expected leading whitespace to survive import, but the existing `normalize_row` deliberately trims surrounding whitespace. The test was corrected to verify the formula-safe helper's exact round trip and the store's documented normalized round trip. Latest candidate #586 and main run #587 both passed **159 tests** for the negotiation-review utility.
- Runs #582, #583 and #585 were cancelled by newer commits/concurrency; they are not current acceptance runs. Run #581's package failure and #585's test failure were inspected and corrected.
- Main run #587 had 43 jobs and zero failed jobs. ABE #565 had 2/2 successful jobs. Successful workflows emitted upstream Node.js 20 deprecation warnings; no job failed because of them.

## Authorization and final acceptance — still blocked

- Current `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- Current `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. They still differ.
- No seller private key was read, requested, uploaded, guessed, created, replaced or rotated. No production public key was changed.
- Code-side license path, product-ID and signature-verification tests continue. **All releases remain 待最终验收; this successful main CI build is not approval for commercial Xianyu listing.** CI frozen-EXE self-tests do not prove genuine Windows GUI/data-flow acceptance or production issue/activate/exit/restart/re-verify.
- Required seller-side operation: on the trusted Windows PC that already holds the seller signing key, export only the public key PEM or SHA256 fingerprint and provide that public value for comparison. Never send or upload the private key.

---
---

# Latest checkpoint — 2026-11-25 (PR #137 merged; Mainland Windows run #554 and ABE #554 verified)

## Repository state

- Verified product-code commit for main run #554: `6d11c8c17a2abb4b842c7bcf4bbce341f7cacb25`. Subsequent main commits are documentation-only release-ledger updates; no product source changed after this verified build.
- PR [#137 Add offline Xianyu order picking and packing checklist utility](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/137) merged by squash at the main commit above. PR head: `2c5e527c8e512b7f0e4da054209a5c07b00b6c89`.
- No product PRs remained open after PR #137 merged.
- Product remains local/offline for Mainland Windows. No VPN, ChatGPT, external AI, Xianyu account integration, marketplace API, or cloud service is required by this utility.

## Product change — Xianyu order picking and packing checklist

- Added `src/xianyu_pick_pack.py` and the Tkinter GUI `apps/闲鱼订单拣货与打包清单助手.py`.
- Supports manual order-line entry, SKU/variant picking aggregation across orders, per-line picked/packed quantities, parcel number and derived processing status.
- Local JSON atomic persistence; CSV import accepts UTF-8, UTF-8 BOM and GB18030, validates the entire batch and rejects duplicate line IDs; exports order detail, SKU picking summary and packing list with spreadsheet-formula protection.
- SHA256 backup/restore rejects malformed or tampered backup payloads without replacing current data. Added strict JSON-root/item-shape validation so malformed local JSON or backups produce a controlled ValueError rather than an unhandled AttributeError.
- Updated toolbox launcher, series C catalog, package inspector defaults, 37-product manual index and Chinese product manual.
- Added regression coverage for quantity boundaries, SKU/variant grouping, status/progress, persistence, CSV encodings and formula safety, all-or-nothing import, duplicate IDs, three exports, backup integrity, malformed JSON structures and self-test.
- PR candidate Mainland run [#553](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45603080614): 39/39 jobs succeeded. The pick-pack job reported 132 passed, `SELF_TEST_OK`, PyInstaller 6.22.3, and frozen EXE self-test exit code 0.
- Authoritative main pick-pack job [139169679309](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45603914036/job/139169679309): 132 passed in 1.66s; source self-test passed; standard EXE build succeeded; frozen EXE self-test logged `FROZEN_EXE_SELF_TEST_OK` and exited 0.
- Main pick-pack artifact [15016454134](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45603914036/artifacts/15016454134): 29,589,527 bytes; outer SHA256 `eb37fe949cc2d02d4660a6ebb8271142a5d7d1ebd294182779367dddaab18d43`; outer ZIP CRC passed. Inner delivery ZIP: 14,787,830 bytes, SHA256 `2d510be2475f59e07916c12fd686a2db4c0dfba054baf2fc914a925b5968e7b4`; inner ZIP CRC passed. EXE: 15,071,562 bytes, SHA256 `ff2dfa1d934f0d2c24a2b75c4a64ba9cb9db9648058a597f2c4b1b0f516a1c26`. Product manual: 3,423 bytes, SHA256 `9de097fbc29d96df519d886bef9bdb32dc5d9300cf304ee6fc116dd1ce048134`.

## Latest main Mainland Windows EXE — run #554

- [Mainland Windows EXE run #554](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45603914036), run ID `45603914036`, push head `6d11c8c17a2abb4b842c7bcf4bbce341f7cacb25`, completed success: **39/39 jobs**, zero failed jobs (38 Windows product/launcher builds + customer package).
- Package job `139171486617` passed catalog creation, ZIP inspection, upload, post-upload re-download verification, chunking and grouping. Log confirmed `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK` and `MAINLAND_PACKAGE_CHUNKING_OK parts=30 bytes=615658663 sha256=b8233ddd7984d3468a11b822a1d7ba3d6298c7910f4e48e5b9f0d0932bdcc591`.
- Customer artifact [15017002974](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45603914036/artifacts/15017002974): 615,834,701 bytes; GitHub artifact digest `sha256:31b0941dcc0d1c03a8e45a89b34ea138b3551c288d0fbb50162d0160266aaaa6`. Workflow re-downloaded the uploaded artifact and verified byte-for-byte equality with the inspected ZIP.
- Manifest artifact [15017695297](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45603914036/artifacts/15017695297): 4,477 bytes; digest `sha256:d3a5e4f7808e09f18bb2f5d3abda97957ab429eba4e0af990063392a9ae88a9d`.
- Eight part-group artifacts: 01 [15016204418], 02 [15017555693], 03 [15016003723], 04 [15017152200], 05 [15017301930], 06 [15017356711], 07 [15016073555], 08 [15017262033]. All eight downloaded group ZIPs passed CRC. All 30 chunk sizes and SHA256 values matched the manifest.
- Reassembled inner `Phase1-Mainland-Windows-Tools.zip`: 615,658,663 bytes; SHA256 `b8233ddd7984d3468a11b822a1d7ba3d6298c7910f4e48e5b9f0d0932bdcc591`; ZIP CRC passed. It contains 82 entries (80 files, 2 directories), **38 EXEs** (37 business tools + 1 efficiency-toolbox launcher), and **38 product/launcher manuals** (37 product manuals + launcher manual; the manual-index README is separate). All EXE and manual paths match the inspection manifest. Every ZIP entry timestamp is `2026-11-25 11:27:10 UTC` (19:27:10 China time).
- Verified catalog: A office efficiency 5 tools / suggested ¥29.9; B store operations 14 / ¥29.9; C finance and transactions 11 / ¥29.9; D contracts/construction/property 4 / ¥29.9; E customer and personal affairs 3 / ¥19.9; F all 37 business tools + launcher / ¥39.9. The new pick-pack utility is in series C. Prices remain unvalidated suggestions, not actual Xianyu sales.
- The separate `mainland-phase1-series-packages` artifact [15016893213] (601,173,652 bytes) was generated but was not independently downloaded/CRC-checked in this checkpoint; do not claim separate category-package verification.

## Latest Autonomous Business Engine — run #554

- [ABE run #554](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45603914044), run ID `45603914044`, push head `6d11c8c17a2abb4b842c7bcf4bbce341f7cacb25`, build/deploy **2/2 success**.
- Build job `139169677402`: `879 passed in 5.71s`; opportunity-source output reported `error: null`; generated 12 product pages with live Stripe checkout links and 12 Xianyu listing files.
- Pages artifact [15016127807](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45603914044/artifacts/15016127807): 46,374 bytes; SHA256 `34adbe5345ed5e788eac51b312e78de5e4d9dfb8f65f3e5d24c28345d9b7471b`. Downloaded and checked: outer ZIP CRC passed; inner TAR has 198 entries, including 17 `product.json` and 12 `listing.txt`. Deploy job `139169930243` succeeded.

## Failure-log review

- Historical Mainland run #517 [45312641424](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45312641424) failed in package-inspection tests because old fixtures still expected 36 EXEs while the package actually contained 37; the same stale expected count caused downstream assertion mismatches (e.g. 4 failed / 103 passed in one job and 4 failed / 144 passed in another).
- PR #137 updated the package inspector, test fixtures, workflow expected counts, launcher and series catalog to 38 EXEs/manuals. Candidate run #553 and main run #554 then passed all 39 jobs. This historical count failure is resolved.
- Mainland runs #550 and #551 were cancelled by concurrency when newer PR heads superseded them; they were not build failures.
- Only upstream GitHub Actions Node.js 20 deprecation warnings were observed in successful jobs.

## Authorization and final acceptance — still blocked

- Current `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- Current `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. They still differ.
- No seller private key was read, requested, uploaded, guessed, created, replaced, or rotated. No production public key was changed.
- Code-side license path, product-ID and signature-verification tests continue. **The release remains 待最终验收 and is not approved as a fully accepted commercial Xianyu release.** CI frozen-EXE self-tests are not a substitute for real Windows GUI/data-flow acceptance and real production issue/activate/exit/restart/re-verify.
- Required seller-side operation: on the trusted Windows PC that already holds the seller signing key, export only the public key PEM or SHA256 fingerprint and provide that public value for comparison. Never send or upload the private key.

---

# Latest checkpoint — 2026-11-25 (PR #134 merged; main Mainland Windows run #546 and ABE #550 verified)

## Repository state

- Product-code commit used by verified main run #546: `96efb94cb21ccc9358f51b68d42a4a81251612f0`; the release artifacts below were built from this exact code commit. This documentation-only PR records that release checkpoint and may move the `main` HEAD without changing the product-code commit.
- PR [#134 Add counterparty-level contract cash-flow aging summary](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/134) merged at `96efb94cb21ccc9358f51b68d42a4a81251612f0`. The contract ledger now shows a counterparty summary grouped by contract, counterparty and direction, with aging buckets and a formula-safe atomic CSV export.
- Current open PR: [#135 Add overdue priority metrics to contract cash-flow aging summary](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/135), current head `81f43c61995e83415edc2f404cc58e493f2afa21`. It adds overdue-node count, earliest overdue date and maximum overdue days. The current PR Mainland run #548 is still queued/in progress; do not merge until the latest-head run and full customer package pass.
- PR #135 run #547 (older head `60c59b3c7cf54468c9070c842e3a297040af25af`) was cancelled when the GUI window width was reduced to keep the report usable on common laptop displays. Its contract-ledger job had passed 176 tests and frozen-EXE self-test, but that run is superseded by #548 and is not the current PR acceptance result.
- Products remain local/offline. No VPN, ChatGPT, external AI, marketplace API, or cloud service is required by the Windows utilities.

## Latest main Mainland Windows EXE — run #546

- [Mainland Windows EXE run #546](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45541507070), run ID `45541507070`, event `push`, head `96efb94cb21ccc9358f51b68d42a4a81251612f0`, completed success: **38/38 jobs** (37 Windows product builds + customer package), zero failed jobs.
- Contract-ledger job [138960885233](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45541507070/job/138960885233): `175 passed in 4.90s`; PyInstaller 6.22.3; frozen EXE self-test logged `FROZEN_EXE_SELF_TEST_OK` and exited 0.
- Main contract-ledger artifact [14989731593](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45541507070/artifacts/14989731593), 55,656,447 bytes; outer SHA256 `132562796ef64a44496c3fe302a32e55f8ea4d1c1a1050b610e56420707a7933`; outer ZIP CRC passed. Inner delivery ZIP: 27,819,439 bytes, SHA256 `2d10ee9cd24966e74de9ded795faa0afc6537bab5dddd02b3af99ffbcf7b076f`; inner ZIP CRC passed. EXE: 28,142,101 bytes, SHA256 `d1d621d9d36412e7833f2eec723e8f530209ec33bf637e91d3046b206b76bdf6`. The inner ZIP contains the updated Chinese contract-ledger manual.

## Latest main customer package — run #546

- Customer artifact [14989846803](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45541507070/artifacts/14989846803): 601,046,075 bytes; GitHub artifact digest `sha256:7205f8be9192bdb6fa19e3f9d87d0597edc4fd566ca961bd6c8f3cf5ace08b89`.
- The outer artifact exceeds the connector's 512 MiB direct-download limit. The workflow itself successfully re-downloaded the uploaded artifact and logged `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`; its reinspection matched the original inspected ZIP byte-for-byte. The package was independently reconstructed from all eight bounded chunk-group artifacts and the manifest.
- Manifest artifact [14988829467](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45541507070/artifacts/14988829467), 4,405 bytes; GitHub artifact digest `sha256:b3363e9731976006fc443c3725e1530440373a6f8713b3bb94f162af834bd852`.
- Chunk-group artifacts: 01 [14988859433], 02 [14990295101], 03 [14989412501], 04 [14989452410], 05 [14989337767], 06 [14990210377], 07 [14988709820], 08 [14990120881]. All nine downloaded group/manifest ZIP files passed outer ZIP CRC checks. All 29 chunk byte counts and SHA256 values matched `package-chunks/chunk-groups.json`.
- Reassembled inner `Phase1-Mainland-Windows-Tools.zip`: 600,874,945 bytes; SHA256 `5ce7d052629b8c90bb646276e1cf974fcfe12e517e74ea679cffb79fddc266fd`; inner ZIP CRC passed. It has 80 entries (78 files, 2 directories), **37 EXEs** (36 business tools + 1 efficiency-toolbox launcher), and **37 product manuals** plus the manual-index README. All 37 executable paths and 37 product-manual paths exactly match the inspection manifest.
- All inner ZIP entries have timestamp `2026-11-25 03:43:40 UTC` (11:43:40 China time). The workflow package job [138962056632](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45541507070/job/138962056632) logged `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`, and `MAINLAND_PACKAGE_CHUNKING_OK parts=29 bytes=600874945` with the same SHA256.
- Bundle catalog read from the reconstructed ZIP:
  - A — Office efficiency: 5 tools, suggested ¥29.9.
  - B — Store operations: 14 tools, suggested ¥29.9.
  - C — Finance and transactions: 10 tools, suggested ¥29.9.
  - D — Contracts, construction and property: 4 tools, suggested ¥29.9.
  - E — Customer and personal affairs: 3 tools, suggested ¥19.9.
  - F — All 36 business tools + toolbox launcher, suggested ¥39.9.
- Prices remain unvalidated suggestions, not actual Xianyu sales. The separate series-package artifact [14989586987] (586,384,534 bytes) was not independently downloaded/CRC-checked in this checkpoint; only the combined customer ZIP's bundle descriptions/catalog were verified.

## Latest Autonomous Business Engine — run #550

- [ABE run #550](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45541507048), run ID `45541507048`, event `push`, head `96efb94cb21ccc9358f51b68d42a4a81251612f0`, build/deploy **2/2 success**.
- Build job [138960884106](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45541507048/job/138960884106): `854 passed in 5.58s`; opportunity-source output reported `"error": null`; generated 12 product pages and 12 Xianyu listing files.
- Pages artifact [14989039298](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45541507048/artifacts/14989039298), 46,411 bytes; SHA256 `29bf099222b937f13362394c1aed1342fc8eda75069f4b2979fe08b0717b99e8`. Downloaded and checked: outer ZIP CRC passed; inner TAR has 198 entries, including 17 `product.json` and 12 `listing.txt`. Deploy job [138961498952](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45541507048/job/138961498952) succeeded.

## Failure-log review

- Main Mainland run #546: all 38 jobs succeeded; no failed job logs were present to remediate.
- Main ABE run #550: build/deploy 2/2 succeeded; 854 tests passed; opportunity-source result was `error: null`, with no HTTPError/fallback in the inspected log.
- The only non-blocking workflow warnings observed were upstream Node.js 20 deprecation notices from GitHub Actions dependencies.

## Authorization and final acceptance — still blocked

- Current `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- Current `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. They still differ.
- No seller private key was read, requested, uploaded, guessed, created, replaced, or rotated. No production public key was changed.
- Code-side license path, product-ID and signature-verification tests continue. **The release remains 待最终验收 and is not approved as a fully accepted commercial Xianyu release.** Genuine Windows GUI/data-flow acceptance and seller-key match followed by real issue/activate/exit/restart/re-verify remain incomplete.
- Required seller-side operation: on the trusted Windows PC that already holds the seller signing key, export only the public key PEM or SHA256 fingerprint and provide that public value for comparison. Never send or upload the private key.

---

# Latest checkpoint — 2026-11-24 (PR #129 merged; main Mainland run #536 and ABE #546 verified)

## Repository state

- Product-code HEAD for verified Mainland run #536: `08473fc0926bda4a17fd5efa6fd221303cdd75ce` (PR #129). Subsequent commits on `main` are release-ledger-only updates and do not change the product source used by run #536.
- PR [#129 Preserve contract ledger CSV round trips](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/129) merged by squash; PR head `2474e9883ae450c07b90086eaa2a2dbfed8d7093`; merge commit `08473fc0926bda4a17fd5efa6fd221303cdd75ce`.
- PR #130 (release-ledger update) merged at `a45bc567fc1936bf8b3dcb73511bf3ea8d19b42f`; PR #131 (ABE #547 note) merged at `7f2b2f9b52663bdf251a043cfa782cf3ca41d5cd`; PR #132 corrected the main/product-code HEAD distinction. These are documentation-only updates.
- Open PRs after merge: 0.
- Product remains local/offline for Mainland Windows. No VPN, ChatGPT, external AI, marketplace API, or cloud service is required.

## Product change — reversible contract CSV round trips

- Added a shared reversible spreadsheet-safety restore helper in `src/contract_review.py`.
- Contract register, fulfillment milestone, and review-history CSV imports now restore the export safety prefix before normalization. Literal user text beginning with an apostrophe followed by `=`, `+`, `-`, or `@` is preserved through export/import rather than losing or gaining an apostrophe.
- Added regression coverage for formula-like cells and literal apostrophe-prefixed cells in all three CSV paths.
- Updated `docs/manuals/16-合同台账与到期提醒助手-用户说明书.md`.
- No JSON schema, backup format, product ID, license path, seller key, production public key, or external dependency changed.

## PR #129 candidate validation

- [Mainland Windows EXE PR run #535](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45389025030), run ID `45389025030`, completed success; all 38 jobs passed (37 Windows product builds + customer package).
- Contract-ledger job `138427497558`: 170 passed in 3.11s; source self-test passed; standard EXE build succeeded; frozen EXE self-test exited 0.
- Candidate contract-ledger artifact `14917828379` (55,640,365 bytes) was generated. The authoritative release is the post-merge main run below.

## Latest main-push Mainland Windows EXE — run #536

- [Mainland Windows EXE run #536](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45390360467), run ID `45390360467`, head `08473fc0926bda4a17fd5efa6fd221303cdd75ce`, completed success: 38/38 jobs (37 Windows product builds + customer package), zero failed jobs.
- Contract-ledger job `138432123074`: 170 passed in 3.77s; PyInstaller 6.22.3; frozen EXE self-test logged `FROZEN_EXE_SELF_TEST_OK` and exited 0.
- Main-push contract-ledger artifact [14917954497](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45390360467/artifacts/14917954497), 55,637,841 bytes. Downloaded outer ZIP CRC passed; outer SHA256 `5eb40c1056b3b520c8c47dab42a8861769892c3aae1eed4efda3f39a8d80dbef`. Inner delivery ZIP: 27,809,172 bytes, SHA256 `029c1e9d24e20e24be070dc0f036fa820e49eca037bf35e43148e5dae6b689d0`, CRC passed. EXE: 28,133,277 bytes, SHA256 `7b706ff81c813fbf1548daddd975781d83dc604e9ccfe389010892687d73fef4`. The package contains the updated Chinese manual explaining reversible CSV round trips.

## Latest main customer package — run #536

- Customer artifact [14917169848](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45390360467/artifacts/14917169848): outer Actions artifact ZIP 601,030,142 bytes; GitHub artifact digest `sha256:35239d193744d9b885dba632f9c4f5f6e0d985cecb56da6c43197ae2b5a7eabe`.
- The outer artifact is larger than the single-file download limit. The workflow successfully re-downloaded the uploaded customer artifact and logged `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`. The manifest and all eight bounded part-group artifacts were downloaded independently; all 29 chunk byte counts and SHA256 values matched the manifest.
- Manifest artifact [14918432754](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45390360467/artifacts/14918432754): 4,407 bytes.
- Part-group artifacts: 01 [14918467581] (83,886,798 bytes); 02 [14919495188] (83,886,798); 03 [14918587127] (83,886,798); 04 [14917694735] (83,886,798); 05 [14918133821] (83,886,798); 06 [14918537503] (83,886,798); 07 [14918602118] (83,886,798); 08 [14918527455] (13,656,158). Each is under 100 MiB.
- Reassembled inner `Phase1-Mainland-Windows-Tools.zip`: 600,858,522 bytes; SHA256 `a61a3e07bebadb040bec03a0ba3d86e0ef07f0be9689bd75cfcbcaaf69269ce2`; ZIP CRC passed. It has 80 entries (78 files, 2 directories), 37 EXEs (36 business tools + 1 efficiency-toolbox launcher), and 37 product manuals plus the manual-index README. All 37 EXE paths and 37 manual paths exactly match the manifest.
- Package file timestamps span 2026-11-24 12:10:00–12:10:02 UTC (20:10:00–20:10:02 China time). The package inspection report and reassembled archive agree on size, SHA256, CRC, counts, names, and timestamps.
- Bundle catalog verified from `套餐说明.txt` and `分类套餐目录.md`: A office efficiency 5 tools / suggested ¥29.9; B store operations 14 / ¥29.9; C finance and transactions 10 / ¥29.9; D contracts/construction/property 4 / ¥29.9; E customer and personal affairs 3 / ¥19.9; F all 36 business tools + launcher / ¥39.9. Prices are unvalidated suggestions, not actual Xianyu sales.
- The separate `mainland-phase1-series-packages` artifact [14918252367](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45390360467/artifacts/14918252367) is 586,366,077 bytes and was not independently downloaded/CRC-checked in this run. Do not claim separate series-package verification.

## Latest ABE push after the release-ledger update — run #547

- [ABE run #547](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45391752102) was triggered by the documentation-only PR #130 merge commit `a45bc567fc1936bf8b3dcb73511bf3ea8d19b42f`; it did not change product source or the run #536 customer package.
- Build job `138436982133`: 849 passed in 4.73s; 12 product pages and 12 Xianyu listings generated; the log's opportunity-source result reported `error: null`.
- Deploy job `138437186371`: success. Pages artifact [14919700900](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45391752102/artifacts/14919700900), 46,391 bytes; downloaded and checked, outer ZIP CRC passed; TAR has 198 entries, including 17 `product.json` and 12 `listing.txt`.
- This is a documentation-triggered ABE refresh. Run #546 remains the ABE run on the product-code commit `08473fc0926bda4a17fd5efa6fd221303cdd75ce`.

## Latest Autonomous Business Engine — run #546

- [ABE run #546](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45390360631), head `08473fc0926bda4a17fd5efa6fd221303cdd75ce`, build/deploy 2/2 success.
- Build job `138432122805`: 849 passed in 5.46s; generated 12 product pages and 12 Xianyu listings.
- Pages artifact [14918067974](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45390360631/artifacts/14918067974), 46,407 bytes; downloaded and checked. Outer ZIP CRC passed; TAR has 198 entries, including 17 `product.json` and 12 `listing.txt`.
- The general Windows EXE Build run [#301](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45390360548) on the same head also completed successfully.

## Failure-log review

- Historical Mainland run #517 (run ID `45312641424`) failed multiple matrix jobs in the shared package-inspection tests. The logs show the inspector expected 36 EXEs/manuals while the test ZIP contained 37; this was a stale package-count expectation, not a runtime failure in each product. Current `tools/inspect_mainland_package.py` and its tests expect 37, and the latest main run #536 passed all 38 jobs plus package inspection and re-download verification.
- Earlier run #481 backup-reference failure remains covered by the canonical JSON-copy fix and subsequent successful Windows builds.

## Authorization and final acceptance — still blocked

- Current `src/license.py` embedded Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- Current `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. They still differ.
- No seller private key was read, requested, uploaded, guessed, created, replaced, or rotated. No production public key was changed.
- Code-side license-path, product-ID, signature verification, and rejection tests continue. Real Windows GUI/data-flow acceptance and genuine seller-key license issue, activation, exit/restart, and re-verification are incomplete. **The package remains 待最终验收; it is not approved as a fully accepted commercial Xianyu release.**
- Required seller-side operation: on the trusted Windows PC that already holds the seller private key, run `python tools/export_license_public_key.py --private-key "C:\\实际私钥路径\\seller-private.pem"` and provide only `PUBLIC_KEY_PEM` or the SHA256 fingerprint. Never upload `seller-private.pem`.

---

# Historical checkpoint — 2026-11-23 (PR #120 merged; main run #516 and ABE #534 verified)

## Repository state

- Product-code HEAD for the run #516 release: `1cae517ec3eef541b739e743e707ec83ecb340be`, squash merge of PR #120. Subsequent main commits in this checkpoint only update `docs/RELEASE_STATUS.md`; no product source changed after run #516.
- PR [#120 Add category summary CSV export to inventory valuation](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/120) merged after the candidate Windows matrix and customer-package job passed. PR head: `a64829e0d4b3327be6979ad7a8adecb533311479`; merge commit: `1cae517ec3eef541b739e743e707ec83ecb340be`.
- PR #121, a documentation-only release-ledger update, merged at `a5a0ee7f41cb55f3a5bcc24a3dd647e823dd6c8c`. No product source changed in PR #121.
- Product remains local/offline for Mainland Windows; no VPN, ChatGPT, external AI, marketplace API, or cloud service is required.

## Product change — small-shop inventory valuation

- Added a separate category-level CSV export beside the existing SKU-level valuation detail export in `apps/小店库存盘点助手.py`.
- Category CSV columns: category, SKU count, total inventory quantity, estimated inventory cost, zero-stock SKU count, and low-stock SKU count. Categories sort by estimated inventory cost descending.
- The export uses UTF-8 BOM, spreadsheet-formula protection for category text, and atomic replacement. A failed export preserves the previous file.
- Added regression tests for category aggregation/order, formula-injection protection, empty inventory header-only output, and atomic replacement failure. Frozen EXE self-test now exercises category CSV generation.
- Updated `docs/manuals/10-小店库存盘点助手-用户说明书.md`.
- No changes to product ID, license path, seller keys, inventory JSON schema, normal inventory CSV import/export schema, backup format, or existing SKU-level valuation export.

## PR #120 candidate validation

- [Mainland Windows EXE PR run #515](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45163300157), run ID `45163300157`, completed success, 37/37 jobs.
- Inventory job `137653894151`: 131 passed in 1.75s; source self-test succeeded; standard EXE build succeeded; frozen EXE self-test exited 0.
- Standalone candidate artifact [14814670386](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45163300157/artifacts/14814670386), 29,532,961 bytes, downloaded and checked. Outer ZIP CRC passed; inner delivery ZIP 14,759,420 bytes, SHA256 `8d5dfcc2f5e7f4d6ed1d2659228538193cb06becb349c22a27b14c2d4db66167`, CRC passed. It contains the inventory EXE, README, and updated Chinese manual with the category export instructions.
- PR candidate customer package job also succeeded, but release authority is the post-merge main run below.

## Latest main-push Mainland Windows EXE — run #516

- [Mainland Windows EXE run #516](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45164045703), run ID `45164045703`, head `1cae517ec3eef541b739e743e707ec83ecb340be`, completed success, 37/37 jobs, no failed jobs.
- Inventory job `137656332588`: 131 passed in 1.94s; source self-test succeeded; PyInstaller build succeeded; frozen EXE self-test exited 0.
- Main-push standalone inventory artifact [14813986330](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45164045703/artifacts/14813986330), 29,534,281 bytes, downloaded and checked. Outer ZIP CRC passed; inner delivery ZIP 14,760,208 bytes, SHA256 `911ef61021ff623ef116c124ec23c009d8a6fbdcff7ac37a77bfef2a2aa3c512`, CRC passed. EXE size 15,044,441 bytes, SHA256 `74f8d4060041d11c5c524c943b7307aae70d73505f8863bae2adb8268748a56c`. The included Chinese manual contains the new category-summary CSV instructions.

## Latest main customer package — run #516

- Customer artifact [14814726235](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45164045703/artifacts/14814726235): outer artifact ZIP 586,243,594 bytes; GitHub artifact digest `sha256:c9da67382618d4086898e608c72b38652ed341d3ec2459727ca40fc3f16e0d80`.
- The outer ZIP exceeds the single-file connector download limit. The main package job re-downloaded the uploaded artifact and logged `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`, confirming byte-for-byte equality with the inspected package. The manifest and both bounded part-group artifacts were downloaded separately and independently verified.
- Manifest [14814221357](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45164045703/artifacts/14814221357): 4,292 bytes. Part group 01 [14814236376](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45164045703/artifacts/14814236376): 293,603,738 bytes. Part group 02 [14814116375](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45164045703/artifacts/14814116375): 292,477,545 bytes.
- All 28 parts passed individual byte-count and SHA256 checks. Reassembled inner `Phase1-Mainland-Windows-Tools.zip`: 586,076,367 bytes; SHA256 `1016b3bc52f83ed8da6716fdd1ad8f22e6528304171b94893dc21ca0f6dc6fbd`; manifest size/hash match and ZIP CRC passed.
- Inner ZIP: 78 entries / 76 files / 36 EXEs / 36 product manuals. This is 35 business tools plus the efficiency-toolbox launcher. The manual index README is an additional Markdown file and is not included in the 36 product-manual count. All package files have timestamp `2026-11-23 11:21:54 UTC` (19:21:54 China time).
- The updated inventory manual in the customer ZIP includes the new category-summary CSV export.
- Bundle catalog: A office efficiency 5 tools / suggested ¥29.9; B store operations 13 / ¥29.9; C finance and transactions 10 / ¥29.9; D contracts/construction/property 4 / ¥29.9; E customer/personal 3 / ¥19.9; F all 35 business tools plus launcher / ¥39.9. Prices remain unvalidated suggestions, not actual Xianyu sales.
- The ZIP includes `套餐说明.txt` and `分类套餐目录.md`; both were read and checked. Separate series-packages artifact [14814766676](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45164045703/artifacts/14814766676) is 571,579,647 bytes and was not independently downloaded/CRC-checked in this run. Do not claim separate series-package verification.

## Latest Autonomous Business Engine — run #534

- [ABE run #534](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45164046263), head `1cae517ec3eef541b739e743e707ec83ecb340be`, build/deploy 2/2 success.
- Build job `137656333967`: 809 passed in 5.41s; generated 12 product pages and 12 Xianyu listings.
- Opportunity data retrieval returned `fallback: URLError` with `<urlopen error timed out>`; deployment completed using fallback data. Workflow success does not mean the live opportunity source responded.
- Pages artifact [14813806741](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45164046263/artifacts/14813806741): 46,394 bytes; downloaded and checked. Outer ZIP CRC passed; TAR has 198 entries, including 17 `product.json` and 12 `listing.txt`. Deploy succeeded.

## Historical failure-log review

- Mainland run #481, job `136707279108`, failed `test_corrupt_backup_does_not_replace_current_data`: deliberate backup tampering changed the in-memory object because an earlier payload shared live list references. Current main contains the canonical JSON copy fix; main run #513 replenishment job `137461398226` subsequently passed 131 tests, source self-test and frozen EXE self-test.
- Mainland run #474, representative job `136071514066`, failed two packaging assertions because tests still expected 32 business tools plus launcher after the product count increased. These were stale package-count assertions, not independent product failures. Current main run #516 is 37/37 success and the current customer package inspection verifies 36 EXEs and 36 product manuals.

## Authorization and final acceptance — still blocked

- Embedded `src/license.py` Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. They still differ.
- No seller private key was read, requested, uploaded, guessed, created, replaced or rotated. No production public key was changed.
- Code-side license-path, product-ID, signature verification and rejection tests continue. Real Windows GUI/data-flow acceptance and genuine seller-key license issue, activation, exit/restart and re-verification are incomplete. **The package remains 待最终验收; it is not approved as a fully accepted commercial Xianyu release.**
- Required seller-side operation: on the trusted Windows PC that already holds the seller private key, run `python tools/export_license_public_key.py --private-key "C:\\实际私钥路径\\seller-private.pem"` and provide only `PUBLIC_KEY_PEM` or the SHA256 fingerprint. Never upload `seller-private.pem`.

---

# 2026-11-23 PR #118 合并、main run #513 客户包验收与 ABE run #531

### 当前 main 与产品变更
- 当前产品代码 main HEAD：`dce6fcd9ec711c4910e84b29b8ae552adc04595f`。
- PR [#118 Add inventory valuation analysis to small-shop inventory assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/118) 已 squash 合并；PR head `b20e9b45b01f6a92858235f8e6470a649b351f97`，合并提交即当前 main HEAD。当前 open PR：0。
- 小店库存盘点助手新增只读库存估值分析：按分类汇总商品种类、库存数量、库存成本估值、零库存及预警数量；估值按当前库存数量 × 已记录进货单价逐 SKU 四舍五入到分，不声称是移动加权平均或先进先出会计计价。
- 新增逐 SKU 估值 CSV 导出，保留录入进货单价精度，金额列按分输出；文本字段公式注入防护、UTF-8 BOM、原子替换。增加超出 Decimal 货币计算精度的拒绝路径；不改变原 JSON/CSV 数据结构、备份格式、产品 ID 或授权路径。
- 中文说明书已补充估值口径、限制和导出说明。产品仍为本地离线运行，无 VPN、ChatGPT、外部 AI、网络 API 或云端数据依赖。

### PR #118 Windows 候选构建（已通过，候选包不代替 main）
- [Mainland Windows EXE run #512](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45103438426)，PR head `b20e9b45b01f6a92858235f8e6470a649b351f97`，37/37 jobs success。
- 库存工具 job #137459283463：`128 passed in 2.40s`；源码自检成功；PyInstaller 6.22.3；冻结 EXE 自检 `FROZEN_EXE_SELF_TEST_OK`，进程退出码 0。
- 候选客户包 artifact ID `14786346975`，586,239,707 bytes；候选内层 ZIP SHA256 `78463f0243ac2aa2996f6038941f3cfec9a59571008422ddd0faf20dd0435de1`。该候选仅作 PR 验证记录，正式交付以合并后的 main run #513 为准。

### 合并后 main Mainland Windows EXE run #513（当前 main 客户包来源）
- [Mainland Windows EXE run #513](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45104126871)，head SHA `dce6fcd9ec711c4910e84b29b8ae552adc04595f`，37/37 jobs success（36 个 Windows 产品构建 job + 1 个客户交付包 job），无失败 job。
- 库存工具 job #137461398182：`128 passed in 2.18s`；源码自检成功；PyInstaller 6.22.3；冻结 EXE 自检 `FROZEN_EXE_SELF_TEST_OK`，进程退出码 0。独立 Windows artifact ID `14787165936`，29,529,014 bytes；下载后外层 ZIP SHA256 `69b61897c306656e063e84f14451b27684ff1bf57df974bdb23e1b96c5e158d2`，CRC 通过；内层单品 ZIP 含 EXE、README 和中文说明书，内层 CRC 通过，说明书已包含“库存估值分析”章节。
- 客户包 job #137462185304：36 个产品构建产物下载成功；五个分类套餐生成、客户包生成、预上传检查、上传、上传后重下载、复检、分片与分组全部 success；无需触发下载重试。
- 最新 main 客户包 artifact `mainland-phase1-customer-package` ID `14787096749`，586,230,439 bytes；外层 Actions artifact ZIP SHA256 `5f25ed6ff6de8512efbdadb57512b7d4e0503982c3d0be7662625206cab1a998`。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：586,063,461 bytes；SHA256 `c386f5ec76bceff76a149aa9b91a72dd49a40bf07e1b81f4684f15e75fe1a06c`；CRC passed；78 entries（76 files、2 directories），36 个 EXE（35 款业务软件 + 工具箱启动器）、36 份逐款中文说明书，另有说明书索引等目录文件。所有内层文件时间戳统一为 2026-11-23 03:11:10 UTC（北京时间 11:11:10）。
- Manifest artifact ID `14787210746`，4,292 bytes；声明内层 ZIP 586,063,461 bytes、SHA256 `c386f5ec76bceff76a149aa9b91a72dd49a40bf07e1b81f4684f15e75fe1a06c`、CRC passed、78 entries、36 EXE、36 manuals，与本轮下载的 manifest 和实际重组 ZIP 一致。
- 分片 artifact ID `14787091064`（293,603,738 bytes）及 `14786512484`（292,464,639 bytes）；已下载两个分片组并重组 28 个内层分片，得到 586,063,461 bytes；SHA256 与 manifest 完全一致，ZIP CRC 通过。
- 分类套餐 artifact ID `14786971799`，571,566,234 bytes。客户包内的 A–F 目录/说明明确为：A 办公效率 5 款 / ¥29.9；B 门店经营 13 款 / ¥29.9；C 财务与交易 10 款 / ¥29.9；D 合同工程物业 4 款 / ¥29.9；E 客户与个人事务 3 款 / ¥19.9；F 全系列 35 款业务软件 + 工具箱启动器 / ¥39.9（待成交验证）。套餐目录与包内产品清单一致；价格均为建议价，不是成交数据。
- 本轮通过两个分片组重组并独立检查内层 ZIP；未把 PR 候选包当成 main 发行包。外层客户包本身由 Actions 在上传后重下载并以 artifact digest 复核；模型侧实际下载的是 manifest、两个分片组和单品 artifact。

### 最新 Autonomous Business Engine run #531
- [ABE run #531](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45104126834)，head SHA 与 main 一致，build/deploy 2/2 success。
- build job #137461396935：`806 passed in 5.36s`；业务引擎、产品工厂和闲鱼工厂步骤成功。可选市场机会数据源返回 HTTP 502，日志记录 `fallback: HTTPError`，引擎使用内置 fallback 数据继续生成；该 fallback 不影响本地 Windows 产品运行。
- Pages artifact ID `14786567813`，46,404 bytes；已下载检查，外层 ZIP CRC 通过，内部 TAR 198 entries，其中 12 个 `listing.txt`、12 个产品 ZIP、17 个 `product.json`。

### 授权与最终销售验收（仍未解除）
- 当前 main 的 `src/license.py` 内嵌 Ed25519 公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。两者仍不一致，本轮未改动密钥。
- 未读取、上传、猜测、生成、替换或轮换任何卖家/生产私钥或公钥。
- **本轮 main 包仍标记“待最终验收”，不可宣称已正式可上架。**CI 冻结 EXE 自检不等同于可信真实 Windows 电脑上的 GUI 全流程；真实卖家公钥匹配、真实签发/激活、退出重启后再次验证和逐款数据流程仍未完成。必须先由卖家在可信 Windows 电脑上本地导出公钥 PEM 或 SHA256 指纹供比对；绝不发送私钥。
- 当前发布 blocker：卖家公钥指纹不匹配；真实 Windows GUI/use flow 未验收；真实授权签发、激活和重启复验未完成。


# Latest checkpoint — 2026-11-22 (PR #115 merged; main run #509 customer package verified)

## Repository state

- Current main HEAD: `0770086ee3b13cad9355c93b4f9016e4af2e40e6`, documentation-only squash merge of PR #116.
- Product-code HEAD: `8da4b506afc7ecdaeb8e309c507f972f6e5c8990`, squash merge of PR #115.
- Open PRs after PR #116 merge: 0.
- PR [#116 Record PR #115 and verified main run #509 release package](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/116) merged at `0770086ee3b13cad9355c93b4f9016e4af2e40e6`; it changes only this release ledger.

## Product-code changes

- PR [#114 Add local PDF supplier statements to store receiving assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/114), merge commit `8a5bc4bcfaa9ae4e1c3f994fbabe676a734ed4f9`. Added a fully local Chinese supplier PDF statement to the store receiving assistant: supplier selection, inclusive arrival-date range, summary and line details, landscape A4 pagination with repeated table header, local CJK CID font, read-only export, and PDF generation in the frozen EXE self-test. ReportLab submodules are collected in the Windows build.
- PR [#115 Show discrepancy quantity totals in supplier PDF statements](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/115), merged 2026-11-22 12:36:13 UTC; merge commit `8da4b506afc7ecdaeb8e309c507f972f6e5c8990`. The PDF summary now includes shortage, over-delivery, damaged and rejected quantities, plus the calculation basis for accepted amount, total discrepancy amount and pending discrepancy amount. The Chinese manual was updated.
- Both changes preserve JSON and CSV schemas, backup/restore formats, product ID, license path and production keys. They require no VPN, ChatGPT, external AI, network API or cloud service.

## PR #115 candidate validation

- Mainland Windows EXE PR run [#508](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45022567724), run ID `45022567724`, completed success, 37/37 jobs.
- Store receiving job `137208506726`: 147 passed in 3.05s, `SELF_TEST_OK`, PyInstaller build succeeded, `FROZEN_EXE_SELF_TEST_OK` exit code 0.
- Candidate standalone artifact [14753973103](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45022567724/artifacts/14753973103), 55,512,096 bytes, downloaded and checked. Outer ZIP CRC passed; inner delivery ZIP 27,745,728 bytes, SHA256 `9e77505a23d0fbac30eae0bcbb68206192784bb17ce7995b25020e9e848c10ce`, CRC passed. EXE 28,071,364 bytes, SHA256 `6a8d92a45aeb364d632dd5614f2ba10ecaec2e19c483ca3ebdfe0017acc16a4e`. The included Chinese manual contains the new quantity totals and calculation-basis section.
- PR candidate customer artifact was not used as the release source; the following main-push run is authoritative.

## Latest main-push Mainland Windows EXE — run #509

- [Mainland Windows EXE run #509](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45023143664), run ID `45023143664`, head `8da4b506afc7ecdaeb8e309c507f972f6e5c8990`, completed success, 37/37 jobs, no failed jobs.
- Store receiving job `137210237974`: 147 passed in 4.24s, `SELF_TEST_OK`, PyInstaller succeeded, `FROZEN_EXE_SELF_TEST_OK` exit code 0.
- Store replenishment job `137210237954`: 131 passed in 1.93s, source and frozen EXE self-tests succeeded.
- Customer package job `137210843814`: category packages, customer ZIP inspection, upload, re-download, re-verification, manifest and 28 bounded parts all succeeded. The job logged `MAINLAND_PACKAGE_INSPECTION_OK` twice and `MAINLAND_PACKAGE_CHUNKING_OK parts=28 bytes=586054000`.
- Main-push store receiving standalone artifact [14754164917](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45023143664/artifacts/14754164917), 55,507,945 bytes, downloaded and checked. Outer ZIP CRC passed; inner delivery ZIP 27,743,586 bytes, SHA256 `7d5be41883b3e92a71f5f7241ac0aa1d1cfb613c120742d53513ccc9e5d22cc4`, CRC passed. EXE 28,069,902 bytes, SHA256 `f39601f9f61bc9a27a2eede29d9ef4b4fe29736207e52ca3d38fe3fb36173530`. The manual contains the updated PDF summary section.

## Latest main customer package — run #509

- Customer artifact [14754334659](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45023143664/artifacts/14754334659): outer artifact ZIP 586,220,908 bytes; GitHub artifact digest `sha256:a258833ddba629dc87d917707af697f0f28f183a3063a592c85d62caf6d6a54e`.
- The outer artifact exceeds the connector's 536,870,912-byte single-file download limit, so it was not directly downloaded. The manifest and both bounded part-group artifacts were separately downloaded; the workflow also re-downloaded and inspected the uploaded customer artifact successfully.
- Manifest [14753839351](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45023143664/artifacts/14753839351), 4,293 bytes. Part group 01 [14754586498](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45023143664/artifacts/14754586498), 293,603,738 bytes; part group 02 [14753749565](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45023143664/artifacts/14753749565), 292,455,178 bytes.
- All 28 parts passed individual byte-count and SHA256 checks. Reassembled inner `Phase1-Mainland-Windows-Tools.zip`: 586,054,000 bytes; SHA256 `7f453541f4243437c80bd09b8037ec59176be55514db4e11a78a181912596c26`; manifest size/hash match and ZIP CRC passed.
- Inner ZIP: 78 entries / 76 files / 36 EXEs / 36 product manuals. This is 35 business tools plus the efficiency-toolbox launcher. The manual count excludes the manual-index README. All inner files have timestamp `2026-11-22 12:39:22 UTC` (20:39:22 China time).
- The updated store receiving manual in the customer ZIP includes the PDF summary quantity totals and calculation basis.
- Bundle catalog: A office efficiency 5 tools / suggested ¥29.9; B store operations 13 / ¥29.9; C finance and transactions 10 / ¥29.9; D contracts/construction/property 4 / ¥29.9; E customer/personal 3 / ¥19.9; F all 35 business tools plus launcher / ¥39.9. These remain unvalidated suggested prices, not actual Xianyu sales.
- The full customer ZIP contains `套餐说明.txt` and `分类套餐目录.md`; both were read and checked. Separate series-packages artifact [14754865397](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45023143664/artifacts/14754865397) is 571,558,440 bytes and exceeds the same direct-download limit; its individual category ZIPs were not independently downloaded or CRC-checked in this run.

## Latest Autonomous Business Engine — run #528

- [ABE run #528](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45024021076), head `0770086ee3b13cad9355c93b4f9016e4af2e40e6`, build/deploy 2/2 success.
- Build job `137212958646`: 800 passed in 5.20s; generated 12 product pages and 12 Xianyu listings. Opportunity data retrieval returned `fallback: HTTPError`; deployment completed using fallback data, so workflow success does not mean the live opportunity source responded.
- Pages artifact [14755560385](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45024021076/artifacts/14755560385), 46,403 bytes, downloaded and checked. Outer ZIP CRC passed; inner TAR has 198 entries, including 17 `product.json` and 12 `listing.txt`. Deploy succeeded.

## Previous Autonomous Business Engine — run #527

- [ABE run #527](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45023143668), head `8da4b506afc7ecdaeb8e309c507f972f6e5c8990`, build/deploy 2/2 success.
- Build job `137210237173`: 800 passed in 5.29s; generated 12 product pages and 12 Xianyu listings; opportunity-data status `error: null`.
- Pages artifact [14754184604](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45023143668/artifacts/14754184604), 46,382 bytes, downloaded and checked. Outer ZIP CRC passed; inner TAR has 198 entries, including 17 `product.json` and 12 `listing.txt`. Deploy job `137210347707` succeeded.

## Historical failure-log review

- Mainland run #481, job `136707279108`, failed `test_corrupt_backup_does_not_replace_current_data`: the old replenishment payload returned references to live item/sales lists, so deliberate backup tampering altered in-memory state before restore. Current main uses a canonical JSON copy; run #509 replenishment now passes 131 tests and frozen EXE self-test.
- Mainland run #474, representative job `136071514066`, failed two packaging assertions that still expected 32 business tools plus launcher after products were added. The same stale packaging assertions affected the product matrix; this was not 33 independent product defects. Run #474 had no artifacts. Current main run #509 is 37/37 success and package inspection confirms 36 EXEs and 36 manuals.
- Run #481 retained partial standalone artifacts for other successful product jobs, but no complete customer package was produced from the failed matrix; those partial artifacts are not a release.

## Authorization and final acceptance — still blocked

- Embedded `src/license.py` Ed25519 public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. They still differ.
- No seller private key was read, requested, uploaded, guessed, created, replaced or rotated. No production public key was changed.
- Real Windows GUI/data-flow acceptance and genuine seller-key license issue, activation, exit/restart and re-verification are incomplete. **The package remains 待最终验收; it is not approved as a fully accepted commercial Xianyu release.**
- Required seller-side operation: on the trusted Windows PC that already holds the seller private key, run `python tools/export_license_public_key.py --private-key "C:\\实际私钥路径\\seller-private.pem"` and provide only `PUBLIC_KEY_PEM` or the SHA256 fingerprint. Never upload `seller-private.pem`.

---

# Latest checkpoint — 2026-11-22 (PR #112 merged; main customer package re-verified)

## Latest product-code checkpoint — PR #112

- Product-code HEAD on main at the time of run #501: `b2b50203cf6451434309151d0c315d97197f035a`, squash merge of [PR #112 Add pending-only supplier SKU discrepancy export](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/112).
- PR #112 branch: `feat/store-receiving-pending-sku-filter-20261122`; candidate head `9accbdfd75f0a438fb0f5b8f35abea058ab1bdd2`; merged 2026-11-22 11:42:04 UTC.
- Added an optional pending-only filter to supplier/SKU discrepancy analysis. Filtering is by pending discrepancy line count, not amount, so a zero-priced shortage remains visible. The Tkinter export dialog asks whether to export only pending groups or all groups and suggests an explicit filename.
- Existing CSV columns/date metadata, JSON format, backup/restore, product ID, license path and production keys are unchanged. The Chinese manual explains the filter and zero-price behavior. No external API, VPN, ChatGPT or external AI is required.

### PR #112 candidate validation

- Mainland Windows EXE PR run [#500](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018055825), run ID `45018055825`, completed **success**, 37/37 jobs.
- Store receiving job `137194588976`: 142 passed, source self-test passed, PyInstaller 6.22.3 succeeded, frozen EXE self-test exited 0.
- Standalone candidate artifact [14752591703](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018055825/artifacts/14752591703): 29,606,453 bytes; downloaded and checked. Outer and inner ZIP CRC passed; it contains the EXE, README and updated Chinese manual.
- Candidate customer artifact [14752512392](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018055825/artifacts/14752512392), manifest [14751729308](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018055825/artifacts/14751729308), part groups [14752616910](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018055825/artifacts/14752616910) and [14751903961](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018055825/artifacts/14751903961). The two groups were downloaded and reassembled; 28/28 part size/SHA256 checks passed, inner ZIP CRC passed, and its SHA256 matched the manifest. This is candidate evidence; the following main-push package is authoritative.

### Latest main-push Mainland Windows EXE — run #501

- [Mainland Windows EXE run #501](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018605092), run ID `45018605092`, head `b2b50203cf6451434309151d0c315d97197f035a`, completed **success**, 37/37 jobs; no failed jobs.
- Store receiving job `137196282236`: 142 passed in 1.57s, `SELF_TEST_OK`, PyInstaller 6.22.3, `FROZEN_EXE_SELF_TEST_OK` exit 0.
- Store replenishment job `137196282024`: 126 passed in 0.93s; PyInstaller 6.22.3 and frozen EXE self-test succeeded.
- Main-push store receiving standalone artifact [14752104156](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018605092/artifacts/14752104156): 29,607,793 bytes; downloaded and checked. Outer ZIP CRC passed; inner delivery ZIP is 14,797,427 bytes with SHA256 `038aa3457fbceab03fc0dc551056133831efb47e094e37239b3aa8ae29ee44f1`, CRC passed, and contains the EXE, README and updated Chinese manual.

### Latest main customer package — run #501

- Customer artifact [14753086404](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018605092/artifacts/14753086404): outer artifact ZIP 573,267,728 bytes; outer artifact digest `7d2a94595c24d048c04e610a1d667e309ebbb66fcb83905de33e7f4022dee29a`.
- The direct artifact download exceeds the connector's 536,870,912-byte single-file limit. The workflow itself re-downloaded the uploaded customer artifact and logged `MAINLAND_PACKAGE_INSPECTION_OK`. The manifest and both bounded part-group artifacts were separately downloaded and checked.
- Manifest [14753300636](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018605092/artifacts/14753300636): 4,286 bytes. Part groups [14753290617](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018605092/artifacts/14753290617) (293,603,738 bytes) and [14753211068](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018605092/artifacts/14753211068) (279,505,723 bytes).
- All 28 parts passed individual byte-count and SHA256 checks. Reassembled inner `Phase1-Mainland-Windows-Tools.zip`: 573,104,545 bytes; SHA256 `3128ceae7bef64bd24498155e8c48aa648c5038651954ea32c44aa8550ba53a3`; manifest match and ZIP CRC passed.
- Inner ZIP: 78 entries / 76 files / 36 EXEs / 36 product manuals. This is 35 business tools plus the efficiency-toolbox launcher. All product files have timestamp `2026-11-22 11:45:12 UTC` (19:45:12 China time). The updated supplier/SKU pending-only filter is present in the store receiving manual.
- Bundle catalog: A office efficiency 5 tools / suggested ¥29.9; B store operations 13 / ¥29.9; C finance and transactions 10 / ¥29.9; D contracts/construction/property 4 / ¥29.9; E customer/personal 3 / ¥19.9; F all 35 business tools plus launcher / ¥39.9. Prices remain unvalidated suggestions, not actual Xianyu sales.
- The customer ZIP includes the bundle descriptions and category catalog. The separate series-packages artifact [14753081368](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018605092/artifacts/14753081368) is 558,603,302 bytes and exceeds the same direct-download limit; its individual ZIPs were not independently downloaded in this run. Do not claim separate series-package CRC verification.

### Latest Autonomous Business Engine — run #524

- [ABE run #524](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018605132), head `b2b50203cf6451434309151d0c315d97197f035a`, build/deploy 2/2 success.
- Build job `137196281315`: 795 passed in 3.30s; generated 12 product pages and 12 Xianyu listings.
- Opportunity data retrieval used `fallback: TimeoutError` with `The read operation timed out`; deployment succeeded using fallback data, so workflow success does not mean the live opportunity source responded.
- Pages artifact [14752767313](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45018605132/artifacts/14752767313): 47,248 bytes; downloaded, outer ZIP CRC passed, TAR has 198 entries including 17 `product.json` and 12 `listing.txt`. Deploy job `137196485703` reported Pages success.

### Historical failure-log review

- Mainland run #481, job `136707279108`, failed `test_corrupt_backup_does_not_replace_current_data`: the old replenishment `_payload` returned references to the live item/sales lists. The test's deliberate backup tampering therefore mutated in-memory state before restore. Current main deep-copies through canonical JSON serialization in `_payload`; the main run #501 replenishment matrix now passes 126 tests and frozen EXE self-test. This historical failure is fixed in current main.
- Mainland run #474, job `136071514066`, failed two packaging assertions that still expected 32 business tools plus launcher after new products raised the count. This was stale test expectations, not individual product failures. Current main package inspection expects and verifies 36 EXEs and 36 manuals; run #501 is 37/37 success.
- Earlier chunk-limit failures #460/#462 were addressed by the 48-part cap and tests reading the workflow configuration; current run #501 generated 28 parts in two groups successfully.

### Authorization and release decision — still blocked

- Embedded `src/license.py` public-key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. They still differ.
- No seller private key was read, requested, uploaded, guessed, created, replaced or rotated. No production public key was changed.
- Real Windows GUI/data-flow acceptance and genuine seller-key license issue, activation, exit/restart and re-verification are incomplete. **The package remains 待最终验收; it is not approved as a fully accepted commercial Xianyu release.**
- Required seller-side operation: on the trusted Windows PC that already holds the seller private key, run `python tools/export_license_public_key.py --private-key "C:\实际私钥路径\seller-private.pem"` and provide only `PUBLIC_KEY_PEM` or the SHA256 fingerprint. Never upload `seller-private.pem`.

---


## Historical checkpoint — PR #109
- Product-code HEAD after PR #109: `045eb614fb6643520006fd34257ee9586e8a2281`, squash merge of [PR #109 Add supplier SKU discrepancy analysis to store receiving](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/109).
- Release-ledger-only [PR #110](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/110) merged at `69bef49fa08eac601608841e7030b4360030bed0`; it records PR #109 candidate evidence and does not change product source.
- Product-code changes: supplier/SKU-level discrepancy analysis in the existing offline receiving assistant. The report groups by case-insensitive supplier + SKU, counts distinct receipts (not lines) for discrepancy receipt rate, flags inconsistent product names, supports inclusive arrival-date filters, and exports formula-safe UTF-8-BOM CSV sorted by pending discrepancy amount. Existing local JSON, CSV import, backup/restore, SHA256 integrity, product ID, launcher and license path are unchanged.
- PR #109 candidate head: `033e9bb8230d11595725aa0809adc4824e1ed611`; merged at `045eb614fb6643520006fd34257ee9586e8a2281`. No open PRs after merge.
- No new external dependency, network call, marketplace API, VPN, ChatGPT, external AI, or cloud requirement.

## PR #109 — Windows candidate validation (not a main-push release)
- Mainland Windows EXE PR run [#497](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44974902771), run ID `44974902771`, candidate head `033e9bb8230d11595725aa0809adc4824e1ed611`, completed with conclusion **success**.
- The workflow-run result is success. The jobs connector exposes only the first 30 jobs; those returned no failed or cancelled jobs. Store receiving job `137062524157` completed successfully: `140 passed in 1.66s`, `SELF_TEST_OK`, PyInstaller 6.22.3 succeeded, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` exited 0.
- Standalone receiving artifact [14734839751](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44974902771/artifacts/14734839751): 29,605,737 bytes; uploaded-artifact SHA256 `5c65835e0a7371b17389ed8924295c134598ca268664e67d6db0a8b487f5715c`.
- Candidate customer artifact [14734849926](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44974902771/artifacts/14734849926): 573,261,686 bytes; outer artifact digest `8c376464b69ccacb33827ae00d616a8b3620a076851219fab1b6edae4fbef8cc`. The single artifact exceeds the connector's 536,870,912-byte download limit.
- Candidate manifest artifact [14735556158](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44974902771/artifacts/14735556158): 4,292 bytes; artifact digest `3243b4838087e68a523099b52cdf95e37da4357b5c3321e6d83864d40b271358`.
- Candidate package part groups [14735102977](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44974902771/artifacts/14735102977) (293,603,738 bytes; digest `c75235d3edd637c22a74ca0322697e88b8981614a0abf294daef80d3d4b483d0`) and [14735880379](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44974902771/artifacts/14735880379) (279,500,573 bytes; digest `aa988c56aaca3bce3fdea620fc0fb1766e6d446004519e2f030fa1fb102898a6`) were downloaded. Series package artifact [14735167423](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44974902771/artifacts/14735167423): 558,598,958 bytes; digest `9a4521b1e873949809afe8342f429eecec39dbc668048ba8b4919ca686681f55`.
- **Important verification limit:** the customer ZIP is a PR candidate, not a main release. The two part-group downloads and manifest were obtained, but this run's container file-inspection runtime was unavailable, so their ZIP listings, CRC, reconstructed inner ZIP SHA256, timestamps, EXE/manual counts, and bundle descriptions were not independently rechecked in this session. Do not represent this candidate as a fully inspected main release. The workflow run itself completed successfully; retain the package-level independent reinspection as a release follow-up.

## Latest directly verifiable main Windows and ABE evidence
- The latest directly verifiable main-push Mainland Windows run remains [#490](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071920), built from product commit `d3d9a81a82037165290b227a1b6489eb703d98f3`. It predates PRs #106, #107 and #109 and is **not the current main product package**.
- Main run #490 customer artifact [14705752438](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071920/artifacts/14705752438), 573,262,528 bytes; outer artifact digest `15835b398b7ff5417809c9dc36468993865df5c490c40727eb30d8dd8baa6e87`. Its pre-upload and re-downloaded package inspection logged `MAINLAND_PACKAGE_INSPECTION_OK` and `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`. Reconstructed inner ZIP: 573,099,587 bytes, SHA256 `2cf8e90afbab33ccb17821b0bcde133fdc1b2613f221710cb7ef4b9fafd2fe96`, CRC passed; 78 entries / 76 files / 36 EXEs (35 business tools + launcher) / 36 manuals. ZIP timestamps: `2026-11-21 11:41:40–11:41:42 UTC`. Bundles: A office 5, B store 13, C finance/transactions 10, D contracts/construction/property 4, E customer/personal 3, F 35 business tools + launcher. Suggested prices A–D ¥29.9, E ¥19.9, F ¥39.9 remain unvalidated.
- The latest directly verifiable ABE run remains [#513](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900640516): build/deploy 2/2 success; build job `136835598140` reported `784 passed in 4.56s`, generated 12 product pages and 12 Xianyu listings. Optional opportunity-data retrieval used fallback after HTTPError. Pages artifact [14706275025](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900640516/artifacts/14706275025), 46,385 bytes; ZIP CRC passed, TAR has 198 entries including 17 `product.json` and 12 `listing.txt`.
- The available workflow-run connector enumerates PR-triggered runs only; it did not expose post-merge main-push or scheduled ABE runs for the new main HEAD. No newer main/ABE run ID or artifact is asserted here. Re-verify the post-merge main Windows customer package and ABE before any release approval.

## Authorization and release decision
- Embedded `src/license.py` public-key DER SHA256 remains `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256 remains `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. The production public keys still differ.
- No seller private key was requested, read, created, uploaded, guessed, replaced, or rotated.
- Real Windows GUI/use acceptance, seller public-key match, genuine license issue/activation, and exit/restart/re-verify remain incomplete. **Release remains 待最终验收 and is not approved for commercial Xianyu listing.**
- Required seller-side step: on the trusted Windows PC that already holds the private key, export the matching public PEM or SHA256 fingerprint locally and provide only that public material/fingerprint. Never send or upload the private key.

---

# Latest checkpoint — 2026-11-21 (PR #107 merged; main package re-verification pending)

## Repository and pull requests
- Product-code HEAD after PR #107: `0ecbcf1b2af7c64f2389c15c3ea22c9ca6fc7802`, squash merge of PR [#107 Preserve legacy all-time supplier summary CSV schema](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/107). The release-ledger-only merge commit for this checkpoint is `35c16b1c32fb5845346a55f31fbf0b4920decc80` (PR #108); it does not change product source.
- PR [#106 Add arrival-date range to supplier summaries](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/106) merged at `c90d84e2a873dbab79cdfbf524bcac256c92bc08`.
- PR #107 restores the original all-time supplier-summary CSV field order and keeps date-filtered period export in a separate method/header. The period export includes explicit start/end metadata, including “不限” for open boundaries. Added regression coverage for the legacy header and unbounded period metadata; updated the Chinese manual.
- Open PRs after PR #107 merge: **0**.
- No JSON schema/version, product ID, license path, backup format, production public key, or external dependency changes.

## PR #106 — supplier arrival-date range candidate
- Mainland Windows PR run [#492](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44901595221), run ID `44901595221`, head `299ed73777166ba9cdda87203c7c1ddd3972fd0c`, completed success.
- Store receiving job `136838488119`: `134 passed in 1.33s`; `SELF_TEST_OK`; PyInstaller build succeeded; frozen EXE self-test exited 0.
- Standalone product artifact [14705678526](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44901595221/artifacts/14705678526), 29,597,389 bytes; downloaded and inspected. Outer ZIP CRC passed; inner single-product ZIP contains the EXE, mainland README, and updated Chinese manual.
- Candidate customer artifact [14706371506](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44901595221/artifacts/14706371506), 573,264,772 bytes, exceeds the connector's 536,870,912-byte single-artifact download limit and was not downloaded as one file.
- Manifest [14706237672](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44901595221/artifacts/14706237672) and two bounded part groups [14706416435](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44901595221/artifacts/14706416435) / [14706436339](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44901595221/artifacts/14706436339) were downloaded. Both group ZIP CRC checks passed. All 28 ordered parts were reassembled.
- Reconstructed inner `Phase1-Mainland-Windows-Tools.zip`: 573,101,689 bytes; SHA256 `3accc7c82b082730217579efaecd6013e8b398eef4747f87a4fda1457a0e9fb2`, exactly matching the manifest and inspection JSON; inner ZIP CRC passed.
- Candidate contents: 78 entries / 76 files / 36 EXEs (35 business tools + toolbox launcher) / 36 product manuals, plus a separate manual-index README. All inner entries timestamped `2026-11-21 12:01:30 UTC`.
- Candidate bundle catalog: A 办公效率 5; B 门店经营 13; C 财务与交易 10; D 合同工程物业 4; E 客户与个人事务 3; F 全系列 35 business tools + toolbox launcher. Suggested prices A–D ¥29.9, E ¥19.9, F ¥39.9; these are unvalidated suggestions, not verified sales.

## PR #107 — all-time CSV compatibility candidate
- Mainland Windows PR run [#494](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44903155001), run ID `44903155001`, completed success. The workflow-run lookup reports conclusion `success`; the jobs endpoint exposes its first page (30 jobs), all successful, with no failed job reported.
- Standalone receiving-tool artifact [14706652938](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44903155001/artifacts/14706652938), 29,601,012 bytes; downloaded and inspected. Outer ZIP CRC passed; inner product ZIP CRC passed and contains the EXE, README and updated Chinese manual.
- Candidate customer artifact [14706563858](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44903155001/artifacts/14706563858), 573,266,244 bytes, exceeds the single-artifact download limit. Manifest [14707035926](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44903155001/artifacts/14707035926) and bounded part groups [14706826636](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44903155001/artifacts/14706826636) / [14707145637](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44903155001/artifacts/14707145637) were downloaded; both group ZIP CRC checks passed.
- All 28 ordered parts were reassembled into a 573,102,916-byte inner ZIP with SHA256 `e1ca0a884b6426abcc76d2038fd341a13ea48024c1132e62df9cc89a35165221`, exactly matching manifest and inspection JSON; inner ZIP CRC passed.
- Candidate contents: 78 entries / 76 files / 36 EXEs / 36 product manuals plus manual index. Inner ZIP timestamps: `2026-11-21 12:20:32 UTC`. Bundle catalog unchanged: A 5, B 13, C 10, D 4, E 3, F 35 business tools + launcher; suggested prices remain unvalidated.
- Series artifact [14707345330](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44903155001/artifacts/14707345330), 558,600,426 bytes, exceeds the single-artifact download limit and was not independently downloaded or CRC-checked.

## Main-push release and ABE enumeration limitation
- The last independently verified **main-push** Mainland Windows package remains run #490, artifact [14705752438](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071920/artifacts/14705752438), built from product commit `d3d9a81a82037165290b227a1b6489eb703d98f3`. It predates PR #106 and PR #107, so it is **not** the current product-code package.
- PR #106 and PR #107 candidate packages above match their respective source revisions, but neither is mislabeled as a post-merge main-push release. The available `fetch_commit_workflow_runs` connector returns PR-triggered runs only; it did not expose a post-merge main-push Mainland run for `c90d84e` or `0ecbcf1`. Therefore a current main-push customer package ID is not asserted here.
- Latest directly verified ABE remains run [#513](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900640516), build/deploy 2/2 success; build job `136835598140` reported `784 passed in 4.56s`, generated 12 product pages and 12 Xianyu listings. Optional opportunity-data retrieval used fallback after HTTP 502; workflow success does not mean the optional live source succeeded.
- Pages artifact [14706275025](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900640516/artifacts/14706275025), 46,385 bytes, downloaded and inspected; SHA256 `73210b89bcad646e5a376e391a53df5936682203ed4bb6cf5a72d7a684022598`; ZIP CRC passed; TAR contains 198 entries, including 17 `product.json` and 12 `listing.txt`; deploy succeeded. A newer post-merge ABE run was not enumerable through the available workflow-run lookup and is not invented.

## Authorization and release decision
- Embedded `src/license.py` public-key DER SHA256 remains `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256 remains `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The production public keys still differ. No seller private key was requested, read, created, uploaded, guessed, replaced, or rotated.
- **Release remains 待最终验收; not approved for commercial Xianyu listing.** Real Windows GUI/data workflow, seller public-key match, genuine production license issue/activation, and exit/restart/re-verify remain incomplete. The only seller-side step is to export the public PEM or SHA256 fingerprint locally on the trusted Windows PC that already holds the private key; never send or upload the private key.


---

# Release status — 2026-11-21 (main run #490 verified; PR #102 merged; final acceptance pending)

## Latest verified main checkpoint — Mainland run #490 and ABE run #512

### Repository and product change
- Product-code main commit validated by run #490: `d3d9a81a82037165290b227a1b6489eb703d98f3`, squash merge of PR [#102 Add supplier-level receiving discrepancy summary export](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/102). PR #102 merged only after its PR Windows run #489 completed successfully. Subsequent main commits in this checkpoint are release-ledger documentation only; no product source changed after `d3d9a81`. Open PRs after merge: **0**.
- The offline store receiving assistant now exports a supplier-level summary CSV: distinct receipt count, line count, discrepancy count, pending discrepancy count, shortage/overage/damage/rejection quantities, accepted amount, total discrepancy amount, and pending-only discrepancy amount. Resolved discrepancies remain in the historical total but are excluded from pending-only amounts.
- Added Tkinter export action and Chinese manual instructions. Added regression tests for multi-receipt aggregation, pending vs. resolved amounts, UTF-8 BOM, and formula-injection safety. No JSON schema/version change, product ID/license path change, external dependency, network call, VPN, ChatGPT, or external AI.

### PR #102 candidate validation
- Mainland Windows PR run [#489](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44899547471), run ID `44899547471`, head `e2bf5b51ef52a397a88cd9d5aadeb287281b539d`, completed success. Complete jobs endpoint: 37 jobs (36 product/launcher builds + customer delivery job), no failed jobs.
- Store receiving job `136832411165`: `131 passed in 1.26s`; `SELF_TEST_OK`; PyInstaller build succeeded; frozen EXE self-test exit code 0.
- Candidate customer package artifact `14705307863` was reconstructed from group artifacts `14705078670` and `14705009128`; 28 ordered parts, inner ZIP 573,105,751 bytes, SHA256 `04a816088315003888ec48306828ebc2e023c27ac75797a17c186b1b920a4065`, CRC passed, 36 EXEs, 36 product manuals. Candidate package is recorded for PR validation only, not as the main release.

### Main-push Mainland Windows EXE run #490
- [Mainland Windows EXE run #490](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071920), run ID `44900071920`, event `push`, head SHA `d3d9a81a82037165290b227a1b6489eb703d98f3`, completed with conclusion **success**.
- Complete jobs endpoint: 37 jobs — 36 Windows product/launcher builds plus the Phase 1 customer delivery job; all 37 completed successfully, no failed job.
- Store receiving job `136833911698`: `131 passed in 1.01s`; `SELF_TEST_OK`; PyInstaller succeeded; frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK`, exit code 0.
- Main single-product artifact [14705248437](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071920/artifacts/14705248437), 29,597,870 bytes; downloaded and inspected. Outer ZIP CRC and inner product ZIP CRC passed. Inner ZIP contains the EXE, mainland README, and `35-门店收货验收与差异处理助手-用户说明书.md`; the manual includes the supplier-summary export instructions.
- Customer delivery job `136834461000`: both pre-upload and re-downloaded package inspections emitted `MAINLAND_PACKAGE_INSPECTION_OK`; chunking emitted `MAINLAND_PACKAGE_CHUNKING_OK parts=28 bytes=573099587 sha256=2cf8e90afbab33ccb17821b0bcde133fdc1b2613f221710cb7ef4b9fafd2fe96`; grouping emitted `MAINLAND_PACKAGE_CHUNK_GROUPING_OK groups=2 parts=28 bytes=[293601280, 279498307]`.

### Main customer package — independently reconstructed and verified
- Main customer artifact [`mainland-phase1-customer-package` ID 14705752438](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071920/artifacts/14705752438): 573,262,528 bytes. It exceeds the connector's 536,870,912-byte single-artifact download limit, so the complete outer artifact was not downloaded as one file.
- Manifest artifact [14706051522](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071920/artifacts/14706051522): 4,288 bytes; downloaded and inspected.
- Group 01 [14705777405](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071920/artifacts/14705777405): 293,603,738 bytes; group 02 [14705388648](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071920/artifacts/14705388648): 279,500,765 bytes. Both group ZIPs were downloaded locally and passed CRC checks.
- All 28 ordered parts (14 per group) were concatenated. Reconstructed inner `Phase1-Mainland-Windows-Tools.zip`: 573,099,587 bytes; SHA256 `2cf8e90afbab33ccb17821b0bcde133fdc1b2613f221710cb7ef4b9fafd2fe96`, exactly matching manifest and inspection JSON. Inner ZIP CRC passed.
- Inner archive: 78 entries / 76 files / 2 directories; 36 EXEs (35 business tools + toolbox launcher); 36 product manuals plus a separate manual-index README. The new receiving manual contains the supplier-summary feature. Inspection JSON: `exe_count=36`, `manual_count=36`, `entry_count=78`, `crc=passed`.
- ZIP entry timestamps range from `2026-11-21 11:41:40 UTC` to `11:41:42 UTC` (19:41:40–19:41:42 China Standard Time).
- Bundle catalog: A 办公效率 5; B 门店经营 13; C 财务与交易 10; D 合同工程物业 4; E 客户与个人事务 3; F 全系列 35 business tools + toolbox launcher. Suggested prices A–D ¥29.9, E ¥19.9, F ¥39.9; all are unvalidated suggested prices, not verified sales.
- Aggregate series artifact [14705687452](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071920/artifacts/14705687452), 558,597,560 bytes, exceeds the single-artifact download limit and was not independently downloaded. Bundle descriptions/catalog in the reconstructed customer ZIP were inspected; do not claim the aggregate series artifact itself was independently CRC-checked.

### Documentation-only main ABE run #513
- [ABE run #513](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900640516) was triggered by the release-ledger documentation commit `836930dc426159e9ce23c07488304d78a4c34d24`; build/deploy 2/2 success.
- Build job `136835598140`: `784 passed in 4.56s`; generated 12 product pages with live Stripe checkout links and 12 Xianyu catalog entries. Optional opportunity-data retrieval used fallback after HTTPError.
- Pages artifact [14706275025](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900640516/artifacts/14706275025), 46,385 bytes, downloaded and inspected; ZIP CRC passed, TAR has 198 entries including 17 `product.json` and 12 `listing.txt`; deploy job `136835756126` succeeded.

### Latest Autonomous Business Engine run #512
- [ABE run #512](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071896), run ID `44900071896`, main head `d3d9a81a82037165290b227a1b6489eb703d98f3`; build/deploy 2/2 success.
- Build job `136833911118`: `784 passed in 4.62s`; generated 12 product pages with live Stripe checkout links and 12 Xianyu catalog entries. Optional opportunity-data retrieval used fallback after HTTPError; workflow success does not mean that optional live data source succeeded.
- Pages artifact [14705323302](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44900071896/artifacts/14705323302), 46,381 bytes, downloaded and inspected. ZIP CRC passed; TAR contains 198 entries, including 17 `product.json` and 12 `listing.txt`; deploy job `136834116385` succeeded.

### Authorization and release decision
- Production key mismatch remains unchanged: embedded `src/license.py` key DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; `config/mainland_license_public_key.pem` DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- No seller private key was requested, read, created, uploaded, guessed, replaced or rotated.
- **Release remains 待最终验收 and is not approved for commercial Xianyu listing.** Real Windows GUI/use, seller public-key match, genuine license issue/activation, and exit/restart/re-verify remain incomplete. The only seller-side step is to export the public PEM or SHA256 fingerprint locally on the trusted Windows PC that already holds the private key; never send or upload the private key.


## Previous verified main checkpoint — Mainland run #487 and ABE run #510 (superseded by run #490 below)

### Repository, PRs and build state
- Current main HEAD: `14ac5bab648e7e805313a9edd182e1e8ea330456`. This is the release-ledger documentation commit whose parent is the PR #100 product merge `6685754208e5c2d11486c11cf8c4477b2fc09761`; no product source changed after that merge.
- PR #100 is merged. The only open PR at this checkpoint is [#102 Add supplier-level receiving discrepancy summary export](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/102), which is pending its Windows validation and has not been merged.
- Main Mainland Windows EXE [run #487](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861655363), run ID `44861655363`, event `push`, head SHA `6685754208e5c2d11486c11cf8c4477b2fc09761`, completed with conclusion **success**. The complete jobs endpoint returned 37 jobs: 36 Windows product/launcher builds plus the Phase 1 customer delivery job; all 37 completed successfully.
- Store receiving product job `136716169014`: `129 passed in 1.49s`; `SELF_TEST_OK`; PyInstaller build succeeded; frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK`, exit code 0. Standalone artifact `14689902524` (`mainland-store-receiving-windows`) is 29,596,073 bytes.
- Customer delivery job `136716856064`: five category series packages built; pre-upload and re-downloaded customer ZIP inspections both emitted `MAINLAND_PACKAGE_INSPECTION_OK`; chunking emitted `MAINLAND_PACKAGE_CHUNKING_OK parts=28 bytes=573093821 sha256=13b5f576e27b60fc0ce64cb0a1b3ebd869ce9cea8d18194df19914a0b042736e`; grouping emitted `MAINLAND_PACKAGE_CHUNK_GROUPING_OK groups=2 parts=28 bytes=[293601280, 279492541]`.

### Main customer package — reconstructed from the two bounded group artifacts
- Main customer artifact [`mainland-phase1-customer-package` ID 14690146062](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861655363/artifacts/14690146062): 573,257,061 bytes. It exceeds the connector's 536,870,912-byte single-artifact download limit, so the customer artifact was not downloaded as one file.
- Manifest artifact [14689089878](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861655363/artifacts/14689089878): 4,289 bytes; downloaded and inspected.
- Group 01 [14690380831](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861655363/artifacts/14690380831): 293,603,738 bytes; group 02 [14690475629](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861655363/artifacts/14690475629): 279,494,999 bytes. Both group ZIPs were downloaded locally and passed ZIP CRC checks.
- All 28 ordered parts (14 per group) were extracted and concatenated. The reconstructed inner `Phase1-Mainland-Windows-Tools.zip` is 573,093,821 bytes with SHA256 `13b5f576e27b60fc0ce64cb0a1b3ebd869ce9cea8d18194df19914a0b042736e`, exactly matching the manifest and inspection JSON. The inner ZIP passed CRC validation.
- Inner archive: 78 entries / 76 files / 2 directories; 36 EXEs (35 business tools + the toolbox launcher); 36 product manuals, plus the separate manual-index README. The inspection JSON reports `exe_count=36`, `manual_count=36`, `entry_count=78`, `crc=passed`. The new `MainlandStoreReceivingDiscrepancy.exe` and `35-门店收货验收与差异处理助手-用户说明书.md` are present. The 36 EXEs and 36 manuals are enumerated in `Phase1-Mainland-Windows-Tools.inspection.json`.
- All inner ZIP entries have timestamp `2026-11-21 03:35:54 UTC` (11:35:54 China Standard Time).
- Verified bundle catalog: A 办公效率 5; B 门店经营 13; C 财务与交易 10; D 合同工程物业 4; E 客户与个人事务 3; F 全系列 35 business tools + toolbox launcher. Suggested prices: A–D ¥29.9, E ¥19.9, F ¥39.9. These remain unvalidated suggested prices, not verified sales.
- Separate aggregate series artifact [14689774625](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861655363/artifacts/14689774625) is 558,592,949 bytes and exceeds the single-artifact download limit; it was not independently downloaded. The bundle catalog/descriptions inside the reconstructed customer ZIP were inspected. Do not claim that the aggregate series artifact itself was independently CRC-checked.

### Latest Autonomous Business Engine
- [ABE run #510](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44879095992), run ID `44879095992`, scheduled on main HEAD `14ac5bab648e7e805313a9edd182e1e8ea330456`; build/deploy 2/2 success.
- Build job `136770225745`: `782 passed in 5.58s`; generated 12 product pages with live Stripe checkout links and 12 Xianyu catalog entries.
- Pages artifact [14697063792](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44879095992/artifacts/14697063792), 46,394 bytes, was downloaded. Outer ZIP CRC passed; its TAR contains 198 entries, including 17 `product.json` and 12 `listing.txt`; deployment job `136770314757` succeeded.
- ABE run #509 [Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861787592) on the same main head also completed build/deploy 2/2 success, with 782 tests passed and Pages artifact `14690215835`.

### Historical failure review and current blockers
- PR #99 replenishment planner run #481 failed one test: job `136707279108`, `test_corrupt_backup_does_not_replace_current_data`. The failure exposed that a corrupt backup could mutate in-memory data before the restore was rejected. The restore path was corrected to decode/validate the SHA256 before committing state; PR #99 final run #482 succeeded, with the replenishment job `136707978699` reporting `124 passed`, `SELF_TEST_OK`, and frozen EXE self-test exit 0. The fix is present in current main.
- Earlier PR #97 run #474 failed shared packaging assertions that still expected the pre-coupon business-tool counts. Those stale expected counts were corrected before the successful PR candidate/main builds (#478/#479); current main run #487 has no failed jobs.
- The production public-key mismatch remains unchanged: embedded `src/license.py` key DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; `config/mainland_license_public_key.pem` DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- No seller private key was requested, read, created, uploaded, guessed, replaced or rotated. **Release status remains 待最终验收; not approved for commercial Xianyu listing.** Real Windows GUI/use, seller public-key match, genuine license issue/activation, and exit/restart/re-verify remain incomplete. The only seller-side step is to export the public PEM or SHA256 fingerprint locally on the trusted Windows PC that already holds the private key; never send or upload the private key.


## Current checkpoint after PR #100 merge

- Repository: Ldc-12/Chatgpt-business-automatic.
- Product main HEAD immediately after PR #100 and before this documentation-only PR: 6685754208e5c2d11486c11cf8c4477b2fc09761 (squash merge of PR #100).
- Product PR [#100 Add offline store receiving and supplier discrepancy assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/100) merged successfully. Candidate head: 5341ff49a4c7a1dac988e4d8b095790f693b72f2.
- Open PRs at this check: 0.
- Release decision remains **待最终验收**. PR-triggered Windows build #486 and its candidate customer ZIP were verified, but the post-merge main-push Windows artifact and post-merge ABE run are not independently exposed by the current connector. The PR candidate is not represented as a main-push release.

### PR #100 Windows candidate build (not a main-push release)

- Mainland Windows EXE PR run [#486](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861168596), run ID 44861168596, head 5341ff49a4c7a1dac988e4d8b095790f693b72f2, completed with conclusion **success**.
- The Windows matrix contains 36 build entries: 35 business tools plus the toolbox launcher. The run produced 36 standalone Windows artifacts and the customer-package job completed successfully. The jobs endpoint exposes only its first page: all 30 returned jobs were successful; the overall workflow conclusion was success.
- The new receiving utility suite contains 20 regression tests; the new chunk-group suite contains 5 tests. Both were included in the workflow's shared regression command. The overall run completed successfully.
- New receiving EXE artifact [14690305393](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861168596/artifacts/14690305393), 29,593,910 bytes. It was downloaded and inspected: outer and nested ZIP CRC checks passed; it contains MainlandStoreReceivingDiscrepancy.exe, its mainland README, and 35-门店收货验收与差异处理助手-用户说明书.md.
- Earlier PR run #484 exposed two shared-test defects across 20 matrix jobs: a stale assertion still expected 34 business tools, and a chunk-group test expected Traditional Chinese wording while the tool emitted Simplified Chinese. All 20 failed job logs were inspected; both assertions were corrected. Run #485 was cancelled by the subsequent commit and is not a validation result. Run #486 is the successful final candidate run.

### PR #100 customer-package candidate (reconstructed and independently inspected)

- Customer-package artifact [14689684343](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861168596/artifacts/14689684343): 573,260,879 bytes. It exceeds the GitHub connector's 536,870,912-byte single-artifact download limit, so the outer artifact was not downloaded as one file.
- Manifest artifact [14690080427](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861168596/artifacts/14690080427): 4,293 bytes. It was downloaded and inspected.
- Bounded part artifacts were downloaded separately: group 01 [14688924738](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861168596/artifacts/14688924738), 293,603,738 bytes; group 02 [14690315207](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861168596/artifacts/14690315207), 279,499,604 bytes.
- The two artifact ZIPs passed CRC checks. Their 28 ordered parts (14 per group) were reassembled locally. The reconstructed inner Phase1-Mainland-Windows-Tools.zip is 573,098,426 bytes and its SHA256 is 6c3679853643cd8753782a19ebcdb76b078ad9b375d6c05af12adf7c8a6d9372, exactly matching both the manifest and inspection JSON.
- The reconstructed customer ZIP passed CRC validation: 78 ZIP entries / 76 files, 36 EXEs, 36 product manuals plus the manual-index README, all ZIP entries timestamped 2026-11-21 03:30:06. The new MainlandStoreReceivingDiscrepancy.exe and its 35-numbered Chinese manual are both present.
- Bundle descriptions A–F were extracted and checked. Catalog counts: A 5, B 13, C 10, D 4, E 3, F 35 business tools plus the toolbox launcher. Suggested prices remain A–D ¥29.9, E ¥19.9 and F ¥39.9; these are unvalidated market suggestions, not verified sales.
- Aggregate category-series artifact [14689528485](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44861168596/artifacts/14689528485) is 558,597,939 bytes and also exceeds the connector's single-artifact limit. It was not independently downloaded in this run. The customer ZIP's bundle descriptions/catalog were independently inspected; the series builder's ZIP CRC and expected-entry checks ran within the successful workflow.

### Main-push and Autonomous Business Engine status

- PR #100's merge commit is the current main HEAD, but the GitHub connector's fetch_commit_workflow_runs wrapper returns PR-triggered runs only. For merge commit 6685754208e5c2d11486c11cf8c4477b2fc09761 it returned no workflow runs, and the combined-status query returned no status entries. Therefore no post-merge main Windows run ID, main artifact ID or main-push SHA is invented here.
- The last main-push package recorded in the previous ledger was run #473, before PR #97 and PR #100; it is stale and must not be distributed as the current main package.
- The latest directly recorded ABE run remains [#501](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44667169717), run ID 44667169717: build/deploy 2/2 success and 688 tests passed. Optional opportunity-data retrieval used fallback after HTTP 502. This run predates PR #100; the current connector cannot enumerate post-merge push/scheduled ABE runs, so #501 is the last directly verifiable record, not a claim that no newer run exists.

### Authorization and final acceptance

- The public-key mismatch remains unchanged: src/license.py embedded key SHA256 B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741; config/mainland_license_public_key.pem SHA256 7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961.
- No seller private key was requested, read, created, uploaded, guessed, replaced or rotated.
- CI frozen-EXE self-tests and package inspection do not establish genuine interactive Windows GUI/use acceptance. Seller-key match, genuine license issue/activation, and exit/restart/re-verify remain incomplete.
- All releases remain **待最终验收** and are not approved for commercial Xianyu listing.
- The only required seller-side action is to run the existing public-key export process on the trusted Windows PC that already holds the seller key, then provide only the public PEM or its SHA256 fingerprint. Never upload or send seller-private.pem.

---

# Release status — 2026-11-20 (PR #97 merged; post-merge main package verification pending)

## Current checkpoint after PR #97 merge

- Repository: `Ldc-12/Chatgpt-business-automatic`.
- Current main HEAD: `fc420c1dfb64c522f4c559d53a6728f2a4c42de4` (merge commit for PR #97).
- Product PR [#97 Add offline store coupon campaign and redemption assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/97) merged at `fc420c1dfb64c522f4c559d53a6728f2a4c42de4`.
- Open PRs at this check: **0**.
- Release decision remains **待最终验收**. The PR-triggered Windows build succeeded, but the post-merge main-push package and real Windows activation have not yet been independently verified.

### PR #97 Windows candidate build (not a main-push release)

- Mainland Windows EXE PR run [#478](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44732267316), run ID `44732267316`, head `0e69a6c350f141990e40c9e9e2f411b46262ab8f`, completed with conclusion **success**.
- The workflow matrix contains 34 Windows product builds (33 business tools plus the toolbox launcher) followed by the customer-package job. The run concluded successfully with no failed jobs.
- Coupon product job `136274832753`: **120 passed** in 1.81s; `SELF_TEST_OK`; PyInstaller 6.22.3 succeeded; frozen EXE self-test printed `FROZEN_EXE_SELF_TEST_OK` and exited 0.
- Standalone coupon EXE artifact [`14626837082`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44732267316/artifacts/14626837082): 29,618,607 bytes; uploaded artifact ZIP SHA256 `11dafa183399e84cafa903d634530d9b7da0bc4500e6a1e3098babdb5d61f886`. It was downloaded through the connector and materialized at 29,618,607 bytes.
- PR candidate customer artifact [`14627535997`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44732267316/artifacts/14627535997): 543,678,635 bytes. Candidate manifest artifact `14626159973` (2,676 bytes), package-parts artifact `14627485878` (543,528,174 bytes), and category-series artifact `14627935133` (529,015,574 bytes).
- The candidate package workflow is configured to require **34 EXEs and 34 manuals**, with 33 business tools plus the launcher. Bundle A–F: A 5, B 11, C 10, D 4, E 3, F 33 business tools plus launcher. Suggested prices remain A–D ¥29.9, E ¥19.9, F ¥39.9; these are unvalidated market suggestions.
- The customer artifact exceeds the GitHub connector's 536,870,912-byte download limit by 6,807,723 bytes. The connector therefore could not download the candidate customer ZIP for a second local extraction. The PR workflow itself completed successfully and published the package, manifest, parts and series artifacts; this candidate is **not** represented as an independently unpacked main release.

### Main-push package status

- The last main-push package that could be fully inspected through its workflow report is run [#473](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44667169892), artifact [`14598790968`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44667169892/artifacts/14598790968).
- That pre-PR-#97 package contained 33 EXEs and 33 manuals (32 business tools plus launcher), inner ZIP 528,721,981 bytes, SHA256 `6d63e40768f4eb4ced0804abea53558e7d9a560e8412ef6076bb9aca4cb42f50`, CRC passed, 72 entries / 70 files, timestamp `2026-11-20 03:25:02 UTC`. It does **not** contain the new coupon assistant and is superseded by the PR #97 merge.
- The artifact was downloaded by the connector. Local materialization was refused because it exceeded the Files 100 MiB materialization limit; the Windows package job independently re-downloaded the uploaded artifact, reran the ZIP inspector, and reported byte-for-byte match, CRC pass, 33 EXEs and 33 manuals.
- The post-merge main-push run is not exposed by the current GitHub workflow-run connector: `fetch_commit_workflow_runs` returns PR-triggered runs only, and the combined-status query for merge commit `fc420c1...` returned no status entries. Therefore no post-merge main artifact ID, job log or package SHA is invented here. The next accessible main-push artifact must be checked before calling the 34-EXE package the current main release.

### Autonomous Business Engine status

- Latest directly verifiable ABE run remains #501, run ID `44667169717`, with 688 tests passed; it used fallback data after an HTTP 502 source error. Pages artifact `14598705462` was previously recorded.
- `.github/workflows/business-engine.yml` triggers on pushes to main and on a six-hour schedule. The connector cannot enumerate main-push/scheduled runs, so the ABE run triggered by the PR #97 merge cannot currently be identified or certified from this connection.

### Authorization and final acceptance

- The production public-key mismatch remains unchanged: `src/license.py` embedded key SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; `config/mainland_license_public_key.pem` SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- No seller private key was accessed, uploaded, guessed, generated or replaced.
- Real Windows GUI acceptance and production license issue/activation/restart verification remain **待最终验收**. CI frozen self-test is not a substitute for interactive Windows acceptance.
- The only required seller-side action is to run `tools/export_license_public_key.py` on the trusted Windows machine that already holds the seller private key, then provide only `PUBLIC_KEY_PEM` or its SHA256 fingerprint. Never upload `seller-private.pem`.

---



## Historical checkpoint before PR #97 merge

- Repository: `Ldc-12/Chatgpt-business-automatic`.
- Current main HEAD: `e1af9b509462b3bf3b47b4154866577920963da1`.
- Product PR [#95 Add offline store membership stored-value and points ledger](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/95) merged at `e1af9b509462b3bf3b47b4154866577920963da1`; candidate head was `5434afdcaf9cc60c1a3df7646ebd26a101d8ef94`.
- At this check there were no open pull requests.
- Release decision remains **待最终验收 / pending final acceptance**. The current main Windows package is now CI-verified for content and integrity, but real Windows GUI/use acceptance and production authorization acceptance are not complete.

## Main Windows package verified before PR #97 merge (historical)

- Latest Mainland Windows EXE main-push run [#473](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44667169892), run ID `44667169892`, head `e1af9b509462b3bf3b47b4154866577920963da1`, completed 2026-11-20 03:25:56 UTC; conclusion **success**. The full Jobs API returned 34/34 jobs successful (33 Windows EXE build jobs, including the toolbox launcher, plus the customer-package job); no failed or cancelled jobs.
- Store membership job `136059171314`: 115 regression tests passed; `SELF_TEST_OK`; PyInstaller 6.22.3 build succeeded; frozen EXE self-test printed `FROZEN_EXE_SELF_TEST_OK` and exited with code 0.
- Customer delivery job `136060187999` completed successfully. Customer artifact [`14598790968`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44667169892/artifacts/14598790968), created 2026-11-20 03:25:32 UTC, outer artifact size 528,872,239 bytes, outer artifact SHA256 `195ad02a341e8a0488369d4e74cd5b9584d1c1ca6b64ba9b26da5ecbda551c32`.
- Inner `Phase1-Mainland-Windows-Tools.zip`: 528,721,981 bytes; SHA256 `6d63e40768f4eb4ced0804abea53558e7d9a560e8412ef6076bb9aca4cb42f50`; ZIP CRC **passed**; 72 entries / 70 files; 33 EXEs (32 business tools + launcher) and 33 product manuals. All files share timestamp `2026-11-20 03:25:02 UTC`.
- The package inspector lists all 33 EXEs and all 33 manuals, including `MainlandStoreMembershipLedger.exe` and `32-门店会员储值与积分台账助手-用户说明书.md`.
- Bundle descriptions A–F are all present: A Office Efficiency ¥29.9; B Store Operations ¥29.9; C Finance & Trading ¥29.9; D Contracts/Projects/Property ¥29.9; E Customer & Personal Affairs ¥19.9; F Full Collection ¥39.9. These are proposed prices, not verified transaction prices. The catalog reports A/B/C/D/E counts 5/10/10/4/3 and F as 32 business tools + launcher.
- Manifest artifact [`14598446832`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44667169892/artifacts/14598446832), 2,638 bytes. Package-parts artifact [`14599420009`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44667169892/artifacts/14599420009), 528,726,527 bytes. The splitter log reports 26 parts for a 528,721,981-byte inner ZIP and the same inner SHA256.
- Series-package artifact [`14598990722`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44667169892/artifacts/14598990722), 514,205,741 bytes. The series builder validates required EXEs/manuals, CRC and per-series file counts before upload.
- The customer artifact was downloaded by the GitHub artifact connector. More importantly, the workflow itself re-downloaded the uploaded artifact, verified the downloaded outer digest against the expected digest, reran `tools/inspect_mainland_package.py`, and emitted `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`. Its reinspection compares ZIP size, inner SHA256, CRC, entry count, EXE/manual lists, bundle descriptions/catalog and timestamps against the original inspection JSON. This run's local container extractor was unavailable, so no separate local ZIP re-extraction is claimed beyond the successful workflow re-download/reinspection.
- The latest generic Windows EXE workflow run [#257](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44667169787), run ID `44667169787`, head `e1af9b509462b3bf3b47b4154866577920963da1`, completed successfully with 2/2 jobs; it builds the standalone FreelancerInvoiceKit sample, not the full mainland matrix.

## Latest Autonomous Business Engine run

- ABE run [#501](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44667169717), run ID `44667169717`, head `e1af9b509462b3bf3b47b4154866577920963da1`, completed successfully with build/deploy 2/2 jobs.
- Build job `136059168355`: 688 tests passed in 4.09 seconds; product factory and Xianyu factory steps succeeded; Pages artifact `14598705462` uploaded successfully.
- Optional opportunity-data retrieval returned `fallback: HTTPError` with HTTP 502; the engine used its fallback and completed. This is not a failure of the offline Windows products.

## Authorization and real-device acceptance blockers

- Embedded Ed25519 public key in `src/license.py`: DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- Configured public key in `config/mainland_license_public_key.pem`: DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. They do not match.
- No seller private key was read, requested, created, uploaded, guessed, replaced or rotated. The mismatch remains documented; code-side license path/product/signature tests may continue.
- Real Windows GUI/use-flow acceptance, seller-key match, genuine issue/activate test, and exit/restart/re-verify test remain incomplete. CI frozen-EXE self-test is not a substitute.
- All releases remain **待最终验收**. Do not advertise this package as production-ready until those blockers are closed.

---

## Current main, open PRs and release decision

- Repository: `Ldc-12/Chatgpt-business-automatic`.
- Current product-source commit: `fae787fd984a09e2e346680cf42f8bc9e413f63a`, squash-merged through PR [#88 Add offline Xianyu return and refund follow-up assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/88). PR #88's verified candidate head was `7e7dfaa921aed89bc7c2264237c4f29e595abd92`. Docs-only release-ledger corrections were merged through PRs #90 and #91; they do not change this product-source tree.
- PR #88 merged only after its Windows candidate workflow #463 succeeded and the candidate customer ZIP, manifest, 25-part reassembly and all A–E series ZIPs were downloaded and independently inspected. The candidate is not a main-branch release.
- Docs-only PR #89 was closed as superseded; PRs #90 and #91 merged release-ledger corrections. No product-code PR is open.
- No post-merge main-push Mainland Windows EXE run, ABE run or main artifact has yet been independently verified in this status. The last verified main Windows run #455 and ABE run #492 below predate PR #88 and are stale relative to current main. Do not distribute their package as current.
- Release decision: **待最终验收 / pending final acceptance**. The PR #88 candidate package is fully inspected but must not be passed off as a main release. A new main-push Windows build/package and a post-merge ABE run still need independent verification.

## PR #88 candidate validation (not a main release)

- Candidate Windows run [#463](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44453201935), head `7e7dfaa921aed89bc7c2264237c4f29e595abd92`, workflow conclusion **success**.
- Return/refund Windows job `135321900888`: 116 tests passed; `SELF_TEST_OK`; PyInstaller 6.22.3 build succeeded; frozen EXE self-test exited with code 0. Other returned matrix jobs completed successfully; the package job produced all expected artifacts.
- A previous candidate run #462 failed because `tests/test_mainland_packaging.py` hard-coded `--max-chunks 24` while the tested splitter/workflow had moved to 48. All 29 failed matrix-job logs showed that same stale assertion at line 78; the product-specific tests themselves were passing. Commit `7e7dfaa921aed89bc7c2264237c4f29e595abd92` replaced the duplicated numeric assertions with a regression check that reads `MAX_CHUNKS` from the splitter and verifies the workflow uses that same value. Run #463 then passed.
- Candidate customer-package artifact `14497071248`: downloaded outer ZIP 514,071,338 bytes; SHA256 `0e4c00f69e52129123325875ea2e927e1d955619ca7709b1c1cac6d2c708e8e8`; outer CRC passed.
- Inner `Phase1-Mainland-Windows-Tools.zip`: 513,924,766 bytes; SHA256 `387c04964a92da08c98c6233df3e754fb547a2748fe3530f1e703808bc5567b0`; CRC passed; 70 entries / 68 files; 32 EXEs (31 business tools + launcher) and 32 product manuals; all 68 files timestamped `2026-11-19 03:44:30 UTC`. Inspection JSON counts and SHA256 match the downloaded inner ZIP.
- Manifest artifact `14496383377` (2,610 bytes) declares the same inner ZIP size and SHA256. Parts artifact `14496134018` contains 25 parts; reassembly produced 513,924,766 bytes and matched the inner ZIP byte-for-byte and SHA256.
- Series artifact `14497021309`: outer ZIP CRC passed; A 5 EXEs/5 manuals, B 9/9, C 10/10, D 4/4, E 3/3; every nested series ZIP CRC passed. Series C includes the new return/refund assistant. Bundle F is described as 31 business tools + launcher, with proposed ¥39.9 pricing still unvalidated.
- Standalone return/refund artifact `14497031199`: ZIP CRC passed; includes `MainlandXianyuReturnFollowup.exe` and a nested ZIP containing the EXE, mainland README and Chinese manual.
- The new product uses local JSON persistence with atomic writes, strict all-or-nothing CSV import, formula-safe CSV exports, SHA256 backup/restore, case amount/date/status validation, and no platform/API/cloud/AI dependency. The Chinese manual documents that seller-entered deadlines are not official platform deadlines.

## Main and ABE evidence before PR #88 (historical; stale relative to current main)

- Last verified main Windows run [#455](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44310088984), product source head `2bc415985720a7b5793390dda8f7c368cc1bebb4`, completed successfully with 32/32 jobs. Its customer artifact `14430640820` is the 30-business-tool package, not the current 31-business-tool source.
- Last verified ABE run [#492](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44392425122), head `c76ac76a13f10f1db2170b3c2180f2f832e6f8be`, build/deploy 2/2 success, 627 tests passed. Optional opportunity-data retrieval used `fallback: HTTPError`; the engine continued with fallback data. This is pre-PR #88 and not post-merge ABE evidence.

## Authorization and real-device acceptance blockers

- Embedded Ed25519 public key in `src/license.py`: DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- Configured public key in `config/mainland_license_public_key.pem`: DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. These fingerprints do not match.
- No seller private key was read, requested, created, uploaded, guessed, replaced or rotated. The mismatch remains documented; code-side license/product/signature tests may continue.
- Real Windows GUI/use-flow acceptance, seller-key match, genuine issue/activate test, and exit/restart/re-verify test have not been completed. CI frozen-EXE self-test is not a substitute.
- All releases remain **待最终验收**. The PR candidate package is not approved for commercial Xianyu listing.

---

# Historical snapshot before PR #88 merge

# Release status — 2026-11-19 (pre-PR #88 merge; historical snapshot)

## Current main and pull requests

- Repository: `Ldc-12/Chatgpt-business-automatic`.
- Current main HEAD: `c76ac76a13f10f1db2170b3c2180f2f832e6f8be`. This commit changes only `docs/RELEASE_STATUS.md`; its parent is `91a6e010f873f32780276e31b04f3e4d802ff7d7`. It does not change the product source tree built by the latest main Windows run.
- Current product-code main commit: `2bc415985720a7b5793390dda8f7c368cc1bebb4`, merged through PR [#86 Show waiting-for-pickup age in Xianyu follow-up export](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/86). PR #87 added the preceding release-status update; commit `c76ac76` is a later docs-only correction.
- Current open PR at this check: [#88 Add offline Xianyu return and refund follow-up assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/88), draft, not merged. Latest observed head: `9178ffd2406f8043f1379c19986f57f6b8f7ea33`. This candidate adds a 31st business tool and has not produced a successful full Windows/customer-package run yet.
- Releases remain **待最终验收 / pending final acceptance**. The main package below is the latest verified main build, not a claim that real-world GUI and production licensing acceptance are complete.

## Latest main Mainland Windows EXE build and customer package

### Main Windows run #455

- [Main push run #455](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44310088984), run ID `44310088984`, product source head `2bc415985720a7b5793390dda8f7c368cc1bebb4`; completed 2026-11-18 13:08:56 UTC; conclusion **success**.
- The complete Jobs API returned 32/32 jobs success: 30 product/launcher build jobs plus the phase-1 customer delivery package job; no failed or cancelled jobs in this run.
- Xianyu shipping job `134821675538`: 115 regression tests passed; `SELF_TEST_OK`; PyInstaller 6.22.3 build succeeded; frozen EXE self-test exited with code 0. Standalone shipping artifact: `14430137003`.
- Customer package job `134823026174`: five independent series packages, customer ZIP inspection, upload, re-download, re-inspection, chunk creation and manifest upload all succeeded. Log markers: `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`, and `MAINLAND_PACKAGE_CHUNKING_OK parts=24`.
- Latest main customer package artifact [`14430640820`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44310088984/artifacts/14430640820), created 2026-11-18 13:08:30 UTC, 499,296,236 bytes. Downloaded outer ZIP SHA256: `cdb0dec3707e6d0d0296a2439094f8efab54d883a915a92718fd6796f6271ce7`; outer ZIP CRC passed.
- Inner `Phase1-Mainland-Windows-Tools.zip`: 499,153,897 bytes; SHA256 `d9dfe03bdfe6e4e23f9b88dab91bcfe02328d2f186e91a029751dc047d403010`; inner ZIP CRC passed. It contains 68 entries (66 files, 2 directories), 31 EXEs (30 business tools + toolbox launcher), and 31 product manuals (30 business-tool manuals + toolbox manual). The separate `说明书/README.md` index is included but is not counted as a product manual. Also present: mainland README, bundle description TXT, static bundle catalog and inspection JSON.
- All 66 inner files have the same ZIP timestamp: `2026-11-18 13:08:00 UTC` (21:08 China time). Inspection JSON reports `entry_count=68`, `file_count=66`, `exe_count=31`, `manual_count=31`, `crc=passed`.
- The six bundle descriptions are present: A Office Efficiency ¥29.9; B Store Operations ¥29.9; C Finance & Trading ¥29.9; D Contracts/Projects/Property ¥29.9; E Customer & Personal Affairs ¥19.9; F Full Collection ¥39.9. These remain proposed test prices, not verified transaction prices. The static bundle catalog describes F as 30 business tools + launcher.
- Series artifact [`14429947247`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44310088984/artifacts/14429947247), 484,624,693 bytes; outer CRC passed. Each nested series ZIP was independently opened and CRC-checked: A 5 EXEs/5 manuals, B 9/9, C 9/9, D 4/4, E 3/3. The bundle descriptions and series counts match the current 30-business-tool package.
- Manifest artifact [`14430740309`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44310088984/artifacts/14430740309), 2,577 bytes. Its `.bytes` and `.sha256` entries declare 499,153,897 bytes and SHA256 `d9dfe03bdfe6e4e23f9b88dab91bcfe02328d2f186e91a029751dc047d403010`, matching the downloaded inner ZIP exactly.
- Parts artifact [`14429013819`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44310088984/artifacts/14429013819), 499,158,095 bytes. All 24 parts were downloaded and reassembled; the 499,153,897-byte result matches the inner ZIP byte-for-byte and SHA256.
- The customer artifact was downloaded and independently inspected; the workflow also downloaded its own uploaded artifact and confirmed byte-for-byte equality with the inspected source ZIP. This is the current main package for the 30-business-tool source tree. It does not include PR #88's unmerged return/refund tool.

## Latest Autonomous Business Engine run

- [ABE run #492](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44392425122), run ID `44392425122`, head `c76ac76a13f10f1db2170b3c2180f2f832e6f8be`; build/deploy 2/2 success.
- Build job `135113323721`: 627 tests passed in 3.88s; generated 12 products with live Stripe checkout links and 12 Xianyu catalog entries. The optional external opportunity-data request returned `fallback: HTTPError`; the engine used its fallback data and continued. This is an ABE data-source warning, not a dependency of the offline Windows utilities.
- Pages artifact [`14469017265`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44392425122/artifacts/14469017265), 47,770 bytes; outer ZIP SHA256 `6ca6951c1193619099ed047c3b9eb2851d26d6c9a00eca2e760df2efb308ed85`; ZIP CRC passed. Its `artifact.tar` is 307,200 bytes, SHA256 `37c5b4485ce4d0eb9978788e436b7f0d8f41734ceb04155bae06b9d614af25d1`; TAR contains 198 entries, including 17 `product.json` and 12 `listing.txt` files.

## Current PR #88 candidate status (not a release)

- PR [#88](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/88) adds the offline Xianyu return/refund follow-up assistant, with local JSON persistence, atomic writes, strict CSV import, formula-safe full/action CSV export, SHA256 backup/restore, status-transition and amount/date validation, Tkinter GUI, Chinese manual, toolbox/series/build-matrix entries, and listing-copy draft.
- The new tool is added to finance series C. If accepted, the catalogue will become 31 business tools + launcher (32 EXEs), and package inspection expectations are updated to 32 EXEs and 32 product manuals. The current main package above remains 30 business tools + launcher until PR #88 is merged and a new main build passes.
- Earlier candidate run #456 failed in the new product test because the invalid-state fixture retained a return date while asserting a status error; this was corrected. Run #459 new-product job `135315997340` failed 1 test / passed 115 because a completed-refund fixture omitted `退款完成日期`; the test fixture was corrected in commit `9178ffd2406f8043f1379c19986f57f6b8f7ea33`.
- Latest observed candidate Windows run #460: [Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44451660129), head `9178ffd2406f8043f1379c19986f57f6b8f7ea33`, pending at last check. No candidate artifact is accepted or advertised as current until the full Windows matrix, package job, downloaded ZIP inspection and re-download verification pass.
- Do not merge PR #88 until the new product's regression suite, every required Windows matrix job, frozen EXE self-test, 32-EXE/32-manual customer package and series ZIP checks all pass. After merge, a new main-push build must be inspected independently; do not reuse this main package or any PR artifact as the post-merge release.

## Historical failures reviewed in this cycle

- PR #88 run #456: new-product test fixture failed; 114 other tests passed in that product job. The fixture was corrected in later commits.
- PR #88 run #459: job `135315997340` failed 1 test / 115 passed because the completed-refund action-list fixture omitted the newly required refund completion date. The fixture was corrected in `9178ffd`; run #460 is the next validation attempt.
- Main Windows run #455 and ABE run #492 had no failed jobs. The ABE HTTPError fallback is documented above.

## Authorization and final acceptance blockers

- Embedded Ed25519 public key in `src/license.py`: DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- Configured public key in `config/mainland_license_public_key.pem`: DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. These fingerprints do not match.
- No seller private key was read, requested, created, uploaded, guessed, replaced or rotated. The mismatch remains documented; code-side product/license-path/signature tests may continue.
- Real Windows GUI/use-flow acceptance, seller-key match, genuine issue/activate test, and exit/restart/re-verify test have not been completed. CI frozen-EXE self-test is not a substitute for those real-device checks.
- All releases remain **待最终验收**. The current main package is verified as a build artifact, but is not yet approved for commercial Xianyu listing.


---

# 2026-11-18 main 419d8a66：闲鱼发货历史日期补录修复与最新主线客户包验收

## 本轮产品修复与合并
- PR [#83 Fix historical date handling in Xianyu shipping status transitions](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/83) 已通过全部 Windows 矩阵与客户包构建检查后 squash 合并；产品代码提交为 `419d8a66bf2f8c56fab6b78789d13a8374629a15`。本节 Windows/ABE 结果均对应该产品代码提交。
- 修复 ShippingStore.update 忽略 transition_status(changed_on=...) 的问题：状态流转自动补记实际发货、揽收确认、签收日期时，现在会尊重调用方传入的日期；未传入时仍使用系统当天，不改变 GUI 默认行为。
- 新增回归测试 test_transition_status_respects_backdated_change_dates，覆盖历史发货、揽收、签收日期和重新加载后的持久化一致性；更新 30 号中文说明书，明确补录历史订单应先填真实日期再保存状态。
- PR #83 未修改生产公钥、私钥、授权路径或产品 ID。

## PR #83 Windows 候选构建（仅作为合并前验证）
- PR run #448：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44299563582)，32/32 jobs success，0 failed。闲鱼发货工具 job 134785449630：112 passed in 1.30s；SELF_TEST_OK；PyInstaller 6.22.3；FROZEN_EXE_SELF_TEST_OK，退出码 0。
- PR 候选客户包 artifact ID 14425980304 已下载核验：外层 ZIP 499,291,010 bytes，SHA256 d16f691b73ec4dba09d870902f8ccb0395b9127ee187f41c7f04bd203cb428d8；内层 ZIP 499,148,397 bytes，SHA256 cbebf204550b08fa9998990145ab384293bb4419f408278fe7c6095434db60f1；68 entries、31 EXE、31 份逐款说明书，CRC 通过。24 个分片重组后与内层 ZIP 完全一致。该候选包不是主线正式构建，以下使用合并后的 main run #449。

## 最新 Mainland Windows EXE 主线构建 #449
- [main push run #449](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44300473507)，head 419d8a66，32/32 jobs success，0 failed。31 个单品/启动器构建 job 全部成功，客户包 job 134789903775 成功。
- 闲鱼发货工具 job 134788583253：112 passed in 0.90s；SELF_TEST_OK；PyInstaller 6.22.3 构建成功；FROZEN_EXE_SELF_TEST_OK，进程退出码 0。单品构建 artifact ID 14426350228。
- 最新主线客户包 artifact [14426765444](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44300473507/artifacts/14426765444)，外层 ZIP 499,296,194 bytes，SHA256 6dc0d7231e4bb3fabb5f76947c86a2fc6327ebc0d2e564cd7af0f8304e295d8e；外层 CRC 通过。内层 Phase1-Mainland-Windows-Tools.zip 为 499,153,986 bytes，SHA256 fd00ce49ac9c960079678dd22bd8cd56e898cbe528cdc99cb9ac3fff0ed26082；内层 CRC 通过。
- 内层 ZIP 共 68 entries（66 个文件、2 个目录），包含 31 个 EXE（30 款业务软件 + 1 个工具箱启动器）、31 份逐款中文说明书，另有说明书索引 README、包级 README、分类套餐目录、套餐说明和 inspection JSON。逐款说明书数量不把说明书索引 README 重复计入。所有文件时间戳统一为 2026-11-18 12:07:46 UTC（北京时间 20:07:46）。
- 客户包实际包含闲鱼定价、订单利润、商品发布、发货物流四款工具；30 号发货工具说明书已包含历史日期补录指引。README 声明软件数据默认位于当前 Windows 用户的 %LOCALAPPDATA%/MainlandBusinessTools，本地运行，不依赖 VPN、ChatGPT 或外部 AI。
- 套餐说明与分类目录均已核验：A 办公效率 5 款/29.9 元；B 门店经营 9 款/29.9 元；C 财务与交易 9 款/29.9 元；D 合同工程物业 4 款/29.9 元；E 客户与个人事务 3 款/19.9 元；F 全系列 30 款业务软件 + 工具箱启动器/39.9 元。均为待市场验证建议价，不是实际成交价。
- 分类套餐 artifact [14425613019](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44300473507/artifacts/14425613019)，484,626,190 bytes，外层 CRC 通过；A 5 EXE/5 说明书、B 9/9、C 9/9、D 4/4、E 3/3，五个内层 ZIP CRC 全部通过。
- Manifest artifact [14426356076](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44300473507/artifacts/14426356076)，2,575 bytes；声明内层 ZIP 为 499,153,986 bytes、SHA256 fd00ce49ac9c960079678dd22bd8cd56e898cbe528cdc99cb9ac3fff0ed26082，与下载文件一致。
- 分片 artifact [14426375991](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44300473507/artifacts/14426375991)，499,158,184 bytes，包含 24 个分片；已全部下载、重组，重组文件为 499,153,986 bytes，SHA256 与内层 ZIP 完全一致。
- 工作流检查标记：MAINLAND_PACKAGE_INSPECTION_OK、POST_UPLOAD_PACKAGE_REDOWNLOAD_OK、MAINLAND_PACKAGE_CHUNKING_OK parts=24；上传后重新下载的客户包与原始检查包逐字节一致。

## 最新 Autonomous Business Engine run #486
- [ABE run #486](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44300473455)，main push head 419d8a66，build/deploy 2/2 success。
- build job 134788581491：624 passed in 5.77s；数据状态 live；生成 12 个产品页及 12 个闲鱼目录条目，包含 live Stripe checkout links。deploy job 134788837322 成功，Pages 地址：https://ldc-12.github.io/Chatgpt-business-automatic/。
- Pages artifact [14426585090](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44300473455/artifacts/14426585090)，47,809 bytes，SHA256 85a138fa5f6c05c0b922f18adfb220b154f7ab6217a0aeeb5d8b3516134f1732；下载后 ZIP CRC 通过，内部 TAR 198 项（17 个 product.json、12 个 listing.txt）。

## 历史失败 job 日志复核
- Mainland Windows run #431：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44075064607)，代表 job 134010848071 的失败点是打包测试把逐款说明书数量预期写成 28，实际为 29；该测试 1 failed、79 passed。当前主线检查器已按 31 份逐款说明书验收，run #449 32/32 通过。
- run #427：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44010461941)，job 133795967770 为 6 failed、94 passed；日志显示定价测试预期 671.00、当前计算为 670.00，同时旧打包夹具预期 28 EXE、实际 26。后续定价/包装测试与产品目录继续迭代，最新 run #449 全部通过。
- run #425：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44008942912)，job 133791043420 为 1 failed、96 passed；重复 SKU 行测试的历史断言期望净收入 60.00，日志实际为 40.00。当前 main 对应测试在 run #449 通过。
- run #407：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43798989422)，job 133075070190 的分片步骤因旧上限 20 × 20 MiB 无法容纳约 499 MB 客户包而失败。当前工作流使用 24 片上限，run #449 已成功生成并独立重组验证 24 片。
- 当前 main 未完成 PR：0。历史失败均不是当前 run #449 的失败；本次 main Windows 和 ABE 均成功。

## 授权与真实 Windows 最终验收（仍然阻塞正式销售）
- 当前 main src/license.py 内嵌 Ed25519 公钥 DER SHA256：B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741；config/mainland_license_public_key.pem DER SHA256：7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961。两者仍不一致。
- 未读取、上传、猜测、生成、替换或轮换任何生产卖家私钥/公钥。代码侧仍有临时测试密钥签发/验签、设备绑定、产品 ID/路径、错误签名、篡改签名、过期授权和卖家密钥不匹配测试；CI 冻结 EXE 自检通过不等于真实卖家电脑激活成功。
- 仍未完成可信 Windows 电脑上的真实 GUI 流程、生产公钥匹配、真实签发/激活、退出重启后复验。所有产品继续标记为“待最终验收”，不能宣称已经正式可销售。
- 唯一需要用户配合的授权动作：在持有原始卖家私钥的可信 Windows 电脑本地运行 tools/export_license_public_key.py，导出 PUBLIC_KEY_PEM 或 SHA256 指纹，只提供公钥/指纹用于比对；绝不上传 seller-private.pem 或任何私钥。

---

# 2026-11-18 产品合并记录 41a877：闲鱼发货承运商分析与候选包复核

## 当前主线与产品 PR
- 产品合并提交：PR [#80 Add carrier delivery performance analysis to Xianyu shipping ledger](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/80) 已 squash 合并，merge commit 为 `41a87725db4336d09af01b006b07a4e19f95ac24`。随后发布状态记录 PR #81 以 docs-only commit `faa344e3f53e5182da220542c5dd68036420fd73` 合并；本节中的 PR #80 候选包和产品合并数据以 `41a877...` 为准，不把该产品 merge SHA 误称为后续 docs-only 更新后的 main HEAD。
- PR #80 为「闲鱼发货与物流管理助手」增加离线承运商履约分析：按承运商汇总发货记录、签收、准时/逾期、缺少预计送达日期、揽收到签收平均天数及运费；准时率只统计已签收且填写预计送达日期的记录，缺失 ETA 单独计数、不进入分母。
- 新增独立 UTF-8 BOM 分析 CSV 导出；承运商文本经过公式注入防护，文件使用原子写入；增加 GUI 查看/导出入口、中文说明书和产品 README。未增加闲鱼/快递 API、VPN、ChatGPT、外部 AI、云端依赖；未修改授权逻辑、公钥或私钥。

## PR #80 Windows 候选构建（不是主线构建）
- PR run #446：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44228064103)，head `49ba243e3af62febf65df57e9d7e6b48258d9e13`，工作流结论 success。工作流 run artifact 列表包含 31 个单品/启动器 Windows 构建 artifact；jobs 接口首页面返回的 30 个 job 全部 success、0 failed。产品专属 job `134546027974` 成功。
- 闲鱼发货工具 job `134546027974`：111 passed in 1.48s；源码自检 `SELF_TEST_OK`；PyInstaller 6.22.3 构建成功；冻结 EXE 自检 `FROZEN_EXE_SELF_TEST_OK`，进程退出码 0。单品候选 artifact ID `14393786418`，下载后外层 ZIP CRC 通过，包含 EXE 和单品 ZIP；单品 ZIP CRC 通过，含 EXE、README 和 30 号中文说明书。
- 客户包候选 artifact ID `14393861607`（499,294,298 bytes），外层 SHA256 `3d071752cd6825046c4bbb6dabfed72ca231a2de291941c9369832fe59946ca7`；外层 ZIP CRC 通过。内层 `Phase1-Mainland-Windows-Tools.zip` 为 499,151,936 bytes，SHA256 `c6bdd5f0a6c27223fbb1164b8bb64968c7fd0fdbf8b3627c14bfd34148c1b9b7`；内层 CRC 通过，68 个条目（66 个文件、2 个目录），31 个 EXE、31 份逐款中文说明书，另有说明书索引 README。独立清单复核与 inspection JSON 一致；文件时间戳统一为 `2026-11-18 03:10:10 UTC`。
- 客户包 A–F 套餐说明齐全：A 办公效率 5 款/29.9 元；B 门店经营 9 款/29.9 元；C 财务与交易 9 款/29.9 元；D 合同工程物业 4 款/29.9 元；E 客户与个人事务 3 款/19.9 元；F 全系列 30 款业务软件 + 工具箱启动器/39.9 元。均为待市场验证建议价，不代表已成交。
- 内层 ZIP 实际包含闲鱼定价、订单利润、商品发布、发货物流 4 款 EXE；30 号发货工具说明书存在。A–E 系列 ZIP artifact ID `14394191366`（484,620,832 bytes），外层 CRC 通过；独立解压检查：A 5 EXE/5 说明书、B 9/9、C 9/9、D 4/4、E 3/3，五个 ZIP CRC 全部通过。
- Manifest artifact ID `14392994540`（2,577 bytes），外层 SHA256 `225173a27acd6addbbe7def984db6e4f7adba32c3751c9714124ddd672ae19cf`；其中 `Phase1-Mainland-Windows-Tools.zip.sha256` 声明的 SHA256 为 `c6bdd5f0a6c27223fbb1164b8bb64968c7fd0fdbf8b3627c14bfd34148c1b9b7`，与实际下载内层 ZIP 完全一致。分片 artifact ID `14394580305` 已生成；本次未单独下载并重组所有分片，不把分片重组记为本轮独立验证。
- PR #80 候选客户包不是 main 正式包；上述构建/包检查只证明该 PR 候选提交。不能将其称为当前 main 发布 artifact。

## main push 与 Autonomous Business Engine 的可核实范围
- PR #80 合并后，GitHub connector 的 `fetch_commit_workflow_runs` 对 main push/scheduled runs 不返回结果（该接口只返回 pull-request-triggered runs）。因此，PR #80 合并后的 main push Windows EXE run 和 ABE run 的 ID、job 日志及 artifact 尚无法通过当前连接器核实；不将 PR #80 的 #446 候选构建冒充为 main build，也不猜测 run ID。
- 最近仍可直接检查的 main Windows run 是旧 run #439：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44082046996)，head `17bcb568e017b41d2afb7a514c432143e9f36db3`，早于本次 main HEAD。其 customer-package artifact `14327608229` 实际只有 29 EXE/29 份逐款说明书（28 款业务软件 + 启动器），缺少后来加入的闲鱼商品发布与发货工具；虽 CRC 和旧 manifest SHA256 均通过，但明确不是当前 main 包，禁止用于本次上架。
- 最近仍可直接检查的 ABE run 是旧 run #478：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44082046909)，head 同为旧 `17bcb...`；build/deploy 2/2 success，build job `134034824368` 为 570 passed，生成 12 个产品页和 12 个闲鱼目录条目，`error: null`。Pages artifact ID `14327112332`，47,266 bytes，SHA256 `fc03a163fb62d18eab79f44950072bf7950576141ef913f429182d8165052df2`；下载后 ZIP CRC 通过，内部 TAR 198 项（17 个 `product.json`、12 个 `listing.txt`）。该 run 不是本次 main HEAD 的 ABE 结果。
- 上述旧 main run #439 和 ABE #478 未发现失败 job；PR #80 run #446 总体 success。由于当前连接器对 push/scheduled runs 的可见性限制，不能断言它们是最新 main runs，也不能声称本次 main push 构建已通过。

## 授权与最终上架阻塞
- 当前 main `src/license.py` 内嵌 Ed25519 公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不一致。
- PR #80 未改动授权路径、公钥或私钥；本轮没有请求、生成、上传、猜测或替换卖家私钥。
- Windows CI 的冻结 EXE 自检不等于卖家电脑上的真实 GUI 使用验收。真实 GUI 全流程、卖家公钥匹配、真实签发/激活、退出重启后持续有效性仍未完成；所有产品继续标记为待最终验收，不得宣称正式可销售。
- 唯一需要用户配合的授权动作：在可信 Windows 电脑上本地导出卖家公钥 PEM 或 SHA256 指纹，只提供公钥/指纹，绝不提供私钥。

---

# 2026-11-17 main 产品提交 17bcb568：闲鱼定价分析导出与主线客户包复核

## 当前主线与 PR
- 本次产品代码复核基线：main merge commit `17bcb568e017b41d2afb7a514c432143e9f36db3`；PR [#77 Add bulk pricing analysis CSV export to Xianyu assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/77) 已 squash 合并；本次检查 open PR=0。
- PR #77 为“闲鱼二手商品定价与议价助手”增加“导出分析 CSV”：保留原始 CSV 导入模板不变，另行导出折旧模型估值、估值基准、建议标价、最低接受价、预计净利润和净利率；UTF-8 BOM；对商品名称、备注、估值口径等文本做表格公式注入防护。报告包含卖家成本和最低接受价，说明书明确提示不得直接发给买家。
- PR #77 Windows 候选 run #438：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44081251744)，30/30 jobs success；新产品 job `134032119190`：106 passed、`SELF_TEST_OK`、`FROZEN_EXE_SELF_TEST_OK`。候选客户包 artifact `14326658176` 已下载核验，包含 29 EXE、29 份逐款说明书，新说明书已包含批量分析导出章节。该包仅为 PR 候选包，不作为主线正式包。

## 最新 Mainland Windows EXE 主线构建
- main push run #439：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44082046996)，head SHA 与产品代码 merge commit 一致，30/30 jobs success、0 failed（29 个 Windows EXE 构建 job + 1 个客户包 job）。
- 闲鱼定价工具 job `134034826656`：106 passed in 2.05s；源码自检 `SELF_TEST_OK`；PyInstaller 构建成功；冻结 EXE 自检 `FROZEN_EXE_SELF_TEST_OK`，进程退出码 0。
- 客户包 job `134036153673`：系列 ZIP 构建、客户 ZIP 检查、上传、重新下载复检、分片与 manifest 全部 success；日志明确记录两次 `MAINLAND_PACKAGE_INSPECTION_OK`、`POST_UPLOAD_PACKAGE_REDOWNLOAD_OK` 和 `MAINLAND_PACKAGE_CHUNKING_OK parts=23`。上传后重新下载包与已检查 ZIP 字节一致。

## 最新 main 正式客户包：run #439，已下载并独立核验
- `mainland-phase1-customer-package` artifact ID `14327608229`，469,755,677 bytes；外层 SHA256 `4013da4ba169896c2301f64d920e82eb9ea436d876159d96dd144527841b7a7c`；外层 ZIP CRC passed。外层仅 3 项：内层客户 ZIP、inspection JSON、`README-大陆版.md`。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：469,621,546 bytes；SHA256 `03a79ef455da3b017d0cba0f14d5846df35e4ce3cef12b18a583df31ddb22d5d`；CRC passed；64 个条目（62 个文件、2 个目录），29 个 EXE（28 款业务软件 + 工具箱启动器），29 份逐款中文说明书，另含说明书索引 README、主 README、套餐说明和分类套餐目录。内层文件时间戳统一为 `2026-11-17 12:22:28 UTC`（北京时间 20:22:28）。
- 实际文件清单已逐项读取；确认包含 `MainlandXianyuUsedPricingAssistant.exe`（15,054,143 bytes）及 `28-闲鱼二手商品定价与议价助手-用户说明书.md`。说明书已写入批量分析 CSV 的用途、字段、公式注入防护和“最低接受价/成本数据不可直接发送给买家”的提醒。
- A–F 套餐说明已核对：A 办公效率 5 款/29.9 元；B 门店经营 9 款/29.9 元；C 财务与交易 7 款/29.9 元；D 合同工程物业 4 款/29.9 元；E 客户与个人事务 3 款/19.9 元；F 全系列 28 款业务软件 + 工具箱启动器/39.9 元。以上均为待市场验证建议价，不是实际成交价。
- `mainland-phase1-series-packages` artifact ID `14326924070`，455,079,457 bytes；外层 CRC passed。A–E 五个独立 ZIP 均已解压并检查 CRC：A 5 EXE/5 说明书、B 9/9、C 7/7、D 4/4、E 3/3。
- Manifest artifact ID `14328117198`，2,530 bytes；ZIP CRC passed。其声明内层 ZIP 大小 469,621,546 bytes、SHA256 `03a79ef455da3b017d0cba0f14d5846df35e4ce3cef12b18a583df31ddb22d5d`，与实际下载内层 ZIP 完全一致。
- 分片 artifact ID `14326974394`，469,625,570 bytes；23 个分片、单片最大 20 MiB。已逐片下载、按文件名排序重组，重组结果与内层 ZIP 字节完全一致，SHA256 也一致。

## 最新 Autonomous Business Engine
- main push run #478：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44082046909)，head SHA `17bcb568e017b41d2afb7a514c432143e9f36db3`，build/deploy 2/2 success。
- build job `134034824368`：570 passed in 3.12s；生成 12 个产品页和 12 个闲鱼目录条目；生成结果 `error: null`。deploy job `134035116408` 成功。
- Pages artifact ID `14327112332`，47,266 bytes，SHA256 `fc03a163fb62d18eab79f44950072bf7950576141ef913f429182d8165052df2`；已下载核验，外层 ZIP CRC passed，内部 TAR 198 个条目（17 个 `product.json`、12 个 `listing.txt`）。

## 失败日志复盘与修复状态
- 旧 run #431 的代表性失败日志位于 job `134010848071`：`tests/test_mainland_packaging.py::test_every_standalone_delivery_zip_has_its_matching_chinese_manual`，断言仍期望 28，实际已有 29 份逐款说明书。PR #76 已更新数量和索引顺序；后续 run #436、#438、#439 均通过。
- 旧 run #427 的代表性失败日志位于 job `133795967770`：定价测试期望 `671.00`，实际规则结果为 `670.00`；另有旧客户包夹具仍期望 28 个 EXE、实际 26 个，导致后续断言被前置数量错误遮蔽。PR #75 更新了定价预期及包装测试夹具；PR #75/#76 合并后的 run #437、#438、#439 均成功。
- 本次 run #439 未发现失败 job；没有把旧失败记录误报为当前仍失败。

## 授权与最终销售验收（仍阻塞）
- 当前 main `src/license.py` 内嵌 Ed25519 公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不一致。
- PR #77 未改动任何授权密钥；本轮也未猜测、生成、替换、轮换或上传生产私钥/公钥。现有 `tests/test_mainland_license.py` 继续覆盖临时测试密钥签发/客户端验签、签名篡改、过期、产品 ID/授权路径和公钥导出指纹。
- 真实 Windows GUI 全流程、卖家公钥匹配、真实授权签发/激活、退出重启后持续有效性仍待最终验收。最终只需用户在可信 Windows 电脑使用本地原有私钥导出公钥 PEM 或 SHA256 指纹；绝不上传私钥。未完成前所有软件仍标记为待最终验收，不得宣称正式可销售。

---
# 2026-11-16 main HEAD 3c821e5：供应商应付账龄历史口径修复与发布复核

## 当前主线与 PR 状态
- 本次读取到的 main HEAD：`3c821e519a473ab7b3930129d360d3230e4ee64c`。
- PR [#65 Add offline supplier AP aging and reconciliation assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/65) 已合并，main 产品提交：`7aca117efed14016c6fd219e26162954b3a3a212`。新增供应商应付单据、分笔付款、账龄、到期清单、供应商对账、CSV、备份恢复和中文说明书。
- PR [#66 Fix customer package chunk capacity for growing EXE bundles](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/66) 已合并到 PR #65 的产品分支；把分片改为准确的 20 MiB 二进制块，最多 24 块（480 MiB），加入容量边界、哈希、manifest 和过期分片回归测试。
- PR [#67 Prevent silent no-op when deleting missing inventory items](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/67) 已合并，main commit：`106ed8c58201ecb9ca2cdb292fa2640c057fd0d0`。库存删除现在拒绝空白/不存在的商品编码，失败时不重写磁盘文件；新增删除成功持久化及无效编码不改数据测试。
- PR [#68 Fix historical supplier AP aging cutoff](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/68) 已在全部检查通过后合并，merge commit：`3c821e519a473ab7b3930129d360d3230e4ee64c`。历史账龄只计入付款日期不晚于统计日期的付款；新增统计日期前/当日/之后的付款边界及供应商汇总回归测试，并更新中文说明书。

## 最近 Mainland Windows EXE 工作流
- PR run #409：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43799991711)，27 个 job 全部 success；属于 PR #66 分片修复验证。
- PR run #410：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43860715864)，27/27 jobs success。供应商 AP 产品 job `133276487859`：101 passed in 3.28s、`SELF_TEST_OK`、PyInstaller 6.22.3 build 成功、`FROZEN_EXE_SELF_TEST_OK`；客户包 job `133277571782` 成功并记录 `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`。
- PR run #411：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43861061559)，26/26 jobs success。库存产品 job `133277699901`：84 passed in 2.32s、源码自检及冻结 EXE 自检成功；客户包 job `133278847641` 成功。
- PR run #414：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43865690835)，PR #68 的 27/27 jobs success。供应商 AP job `133293519949`：102 passed in 5.91s、`SELF_TEST_OK`、PyInstaller 6.22.3 构建成功、`FROZEN_EXE_SELF_TEST_OK`；客户包 job `133294660698` 成功，日志包含 `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`，分片检查为 21 parts。
- run #411 虽然编号晚于 #410，但 PR #67 分支创建时基于 PR #65 合并前的 main（base SHA `bf0bf7a775105a8e6aa50ce65c99eba00b48e8e9`），其包没有供应商 AP 产品。因此它是较旧产品基线的 PR 候选包，不可作为当前 main 发布包。

## PR #65 候选客户包 #410：已下载并本地核验，不是 main 正式包
- Artifact `mainland-phase1-customer-package` ID `14223217493`，425,382,873 bytes；外层 SHA256：`87aae1b63ca61615670742adec923a8e917f0713a2ad75f4989d6fac0791e9e0`；外层 ZIP CRC passed。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：425,261,362 bytes；SHA256：`32d0cebffd5b7e86925c508870a37b71ac86b0683e50edf601204308131504dd`；CRC passed；58 个 ZIP 条目（56 个文件），26 个 EXE（25 款业务软件 + 工具箱启动器），26 份逐款中文说明书。内层 ZIP 时间戳：2026-11-16 11:49:32 UTC（北京时间 19:49:32）。
- 实际文件清单包含 `package/MainlandSupplierAPAging.exe` 和 `package/说明书/25-供应商对账与应付账龄管理助手-用户说明书.md`。
- 套餐说明 A–F 六类完整：A 办公效率 5 款/29.9 元建议价；B 门店经营 9 款/29.9 元；C 财务与交易 5 款/29.9 元；D 合同工程物业 3 款/29.9 元；E 客户与个人事务 3 款/19.9 元；F 全系列 25 款业务软件 + 启动器/39.9 元。所有价格均为待成交验证建议价，不是成交数据。
- 分类套餐 artifact ID `14223317270`，410,704,032 bytes；已下载，外层 ZIP CRC passed。A–E 五个内层 ZIP CRC 均通过，EXE/说明书数量分别为 5/5、9/9、5/5、3/3、3/3。分类目录说明 F 由主客户包提供，不重复生成。
- Manifest artifact ID `14222004610`，2,397 bytes；已下载并核验 ZIP CRC，声明内层包大小和 SHA256 与实测一致。以上均为 PR #65 候选产物，不是合并后的 main 发布包。

## PR #68 候选客户包 #414：最新已下载核验的完整候选包
- Artifact `mainland-phase1-customer-package` ID `14226295510`，425,372,963 bytes；外层 SHA256：`34dd68b324b8c12f42e28e92c362944dfa8f43453750641825f5d755e9547c03`；外层 ZIP CRC passed。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：425,250,845 bytes；SHA256：`7d2b4c91fa35219d8fd6a3f32ccce7f92d85913172a316ab85f787ea42a777dc`；CRC passed；58 个 ZIP 条目（56 个文件），26 个 EXE（25 款业务软件 + 工具箱启动器），26 份逐款中文说明书。内层 ZIP 时间戳：2026-11-16 12:23:14 UTC（北京时间 20:23:14）。
- 套餐 A–F 与 26 EXE/26 说明书清单完整；A–E 分别为 5/9/5/3/3 款，F 为全系列 25 款业务软件 + 启动器。建议价仍为待市场验证：A–D 29.9 元、E 19.9 元、F 39.9 元。
- 分类套餐 artifact ID `14226275507`，410,690,739 bytes，SHA256：`5036d41338ffed7624f6fdd419587d089a2e6ef7d82168049b679cde387116d2`；已下载，外层及五个内层 ZIP CRC 均通过，EXE/说明书数为 5/5、9/9、5/5、3/3、3/3。
- Manifest artifact ID `14225866275`，2,397 bytes，SHA256：`129d0ef1f32dac6b654b834bcbfe74aa3a20966494e25ffea31930d90116c6df`；分片 artifact ID `14225551926`，425,254,521 bytes、21 个分片；均已下载并通过 ZIP CRC。Manifest 声明的内层大小和 SHA256 与实测一致。
- 该包是 PR #68 的完整 Windows 候选包，PR 已合并；但它仍是 PR 触发构建，不冒充 post-merge main push artifact。

## PR #67 候选客户包 #411：较新 run，但产品基线较旧
- Artifact `mainland-phase1-customer-package` ID `14223293012`，410,584,222 bytes；外层 SHA256：`0506ee8524c68b64d7445f71e67efeceeb8a7fb9d13322d72a32c7bcde806675`；外层 ZIP CRC passed。
- 内层 ZIP：410,466,642 bytes；SHA256：`f2ecc8296811b895d13b34afec472d6b35b992fcd94209ed09766f941e20f4b3`；CRC passed；56 个条目（54 个文件），25 个 EXE（24 款业务软件 + 启动器），25 份逐款中文说明书；时间戳 2026-11-16 11:52:02 UTC。
- 清单明确缺少供应商 AP EXE、说明书及 C 系列第五款，故不能把该 artifact 当作当前 main 包。Manifest artifact ID `14223495857` 与分片 artifact ID `14221929979` 均已下载，ZIP CRC passed。

## 合并后 main 正式客户包：仍待独立验证
- 当前 main 已包含 PR #65、#67、#68，但本次可用的 Actions 查询只返回 PR 触发的 runs，不能列出 main push/schedule 触发的 Mainland Windows EXE run。没有取得与 main HEAD `3c821e5` 对应的 post-merge 主线客户包 artifact ID。
- 最近有完整独立核验记录的 main 正式客户包仍是 run #388、artifact ID `14188324302`（24 EXE/24 说明书），早于 PR #63、#65、#67、#68，不能作为当前主线交付包。
- 因此 #410 和 #411 都只能作为 PR 候选包；不得用它们或历史 run #388 冒充当前 main 正式客户包。必须待 post-merge main Windows workflow 产物可独立下载、核验后再更新正式包状态。

## Autonomous Business Engine（ABE）
- 最近可直接复核的 ABE run #459：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43781738457)，build/deploy 2/2 success；build job `133020251434` 为 428 passed in 1.95s，生成阶段 `error: null`；deploy job `133020355152` 成功。
- Pages artifact ID `14188836229`，47,755 bytes，SHA256：`f831ea255247f8ca713da09ae1899d3f0ac477281e240130769dde016aa433fe`；已下载，外层 ZIP CRC passed，内部 TAR 198 个条目，其中 17 个 product.json、12 个闲鱼 listing.txt。
- 该 run 对应提交 `d4165b48687056507e5d6a2d04251850f4f89369`，早于 PR #63/#65/#67。当前可用查询无法列出后续 push/schedule runs，因此 #459 仅作为最后一个直接复核的 ABE 记录，不宣称是当前最新 ABE run。

## 授权与最终销售验收
- 客户端内嵌公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置文件公钥 DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不一致。
- 未创建、猜测、替换、轮换或上传卖家私钥/生产公钥。卖家私钥不在仓库。
- 真实 Windows GUI、卖家公钥匹配、真实签发/激活及退出重启后的持续有效性仍待最终验收。最终只需在可信 Windows 电脑使用本地原有私钥导出公钥 PEM 或 SHA256 指纹供比对；绝不上传私钥。当前所有产品继续标记为待最终验收，不得宣称正式可销售。

---

# 2026-11-16 PR #63 已合并：门店日结与收银差异核对助手（主线发布待独立复核）

## 合并与 PR 验证
- PR [#63 Add offline store cash-close reconciliation and audit assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/63) 已 squash 合并；main merge commit：`ff131dde6ff775b5026be7e85a9c756ca4ccd0a2`。
- PR Mainland Windows EXE run #403：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43797257463)，26/26 jobs success、无失败 job（25 个 EXE 矩阵 job + 1 个客户包 job）。
- 新产品 Windows job `133068779235`：84 passed in 1.42s；源码 self-test 成功；PyInstaller 6.22.3 构建成功；冻结 EXE self-test 进程退出码 0。
- 新增功能：按日期/门店/班次/收银台唯一日结；现金与 POS 差异计算；差异说明强制复核；封账后锁定、重新开账必须填写原因；本地 SHA256 操作链；新增操作日志校验和安全 CSV 导出。审计 CSV 导出前重新验证整条链，损坏时拒绝覆盖现有报告。中文说明书、工具箱入口、独立产品 ID、B 系列套餐和构建矩阵均已集成。

## PR #63 候选客户包（不是 main 正式发布包）
- PR run #403 的 `mainland-phase1-customer-package` artifact ID `14194848141`，410,581,216 bytes；artifact ZIP digest：`sha256:6e0f8f98352a443fbbebfc3ed8341a58d77d90f564af979126552d361af78aa8`。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：410,463,681 bytes；SHA256：`e288cc58018965b319cfa1cb0ddc1a8c1c4a33d2bb538188fe7b20d6c0001b5f`；CRC passed；56 个条目（54 个文件），25 个 EXE、25 份逐款中文说明书。ZIP 时间戳：2026-11-16 03:19:58 UTC。
- 包含 `package/MainlandStoreCashClose.exe` 与 `package/说明书/24-门店日结与收银差异核对助手-用户说明书.md`。
- 套餐 A–F 六类说明齐全；A/B/C/D/E 分别 5/9/4/3/3 款；F 为 24 款业务工具 + 工具箱启动器。建议价 A–D 29.9 元、E 19.9 元、F 39.9 元，仍为待成交验证建议价。
- 分类套餐 artifact ID `14194853049`（395,900,624 bytes）；manifest artifact ID `14194922924`（2,676 bytes）；分片 artifact ID `14194589425`（410,467,183 bytes）。
- 客户包 job 完成上传后重新下载和二次 ZIP 检查，日志记录 `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`；重新下载包与上传前检查包逐字节一致。
- 本轮已通过 GitHub artifact 下载接口下载 main 旧版和 PR 候选包元数据；大于 100 MiB 的 ZIP 在当前工作容器受 materialization 大小限制，未在本地再次解压。以上实际内容计数、CRC、SHA256 与重新下载一致性来自 PR run #403 的包检查日志，明确标记为 PR 候选验收结果。

## 合并后 main 正式发布状态
- 当前 main HEAD 为合并提交 `ff131dde6ff775b5026be7e85a9c756ca4ccd0a2`。
- 当前可用 GitHub 查询接口未返回该 merge commit 的 push workflow run 或 commit status；因此 PR #403 的 artifact 仍是 PR 候选包，**不能冒充 post-merge main 正式客户包**。
- 最近一个有完整检查记录的 main 正式客户包仍是 run #388、artifact ID `14188324302`，对应 PR #63 合并前的 24 EXE/24 说明书版本。必须待合并后 main push workflow 的正式包独立确认后，才能更新为新主线发行包。

## ABE 与授权最终验收
- 最近可直接复核的 Autonomous Business Engine main run #459：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43781738457)，build/deploy 2/2 success；build job `133020251434` 为 428 passed；Pages artifact ID `14188836229`，47,755 bytes。
- 客户端内嵌公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置文件公钥 DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不一致。
- 未创建、猜测、替换或上传任何卖家私钥/生产公钥。真实 Windows GUI 全流程、卖家公钥匹配、真实签发/激活和退出重启后的持续有效性仍待验收；所有版本继续标记为待最终验收，不可宣称正式可销售。

---

# 2026-11-16 PR #60 已合并：车辆维保新产品与 main run #388 正式包验收

## 当前 main 与 PR
- 当前 main 产品提交：`d4165b48687056507e5d6a2d04251850f4f89369`（PR #60 squash merge）；PR #60 已合并，当前 open PR=0。
- PR [#60 Add offline vehicle maintenance ledger and guard inspection data](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/60) 已合并。合并前最终 PR Mainland Windows run #387：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43781384239)，25/25 jobs success、无失败 job；新产品车辆台账 job `133019166302` 为 71 passed、源程序自测通过、PyInstaller EXE build 成功、冻结 EXE 自测退出码 0；食品安全巡检 job `133019166340` 为 88 passed、冻结 EXE 自测退出码 0；启动器 job `133019166239` 为 66 passed、冻结 EXE 自测退出码 0；分类包、客户包检查、上传后重新下载字节一致验证全部成功。
- PR #60 第一轮 run #385 曾因启动器 EXE 白名单及工具箱说明书遗漏新产品而失败（2 failed、64 passed）；已按日志修正后，run #387 全部通过。中间 run #386 因新提交触发并发取消，不作为最终验证依据。

## 合并后 main 正式 Windows 客户包
- Mainland Windows EXE main push run #388：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43781738482)，25/25 jobs success、无失败 job（24 个 EXE 矩阵 job + 1 个客户包 job）。
- 最新正式 artifact `mainland-phase1-customer-package` ID `14188324302`，395,783,713 bytes；外层 artifact ZIP SHA256 `90276c6b04f9015bec27599606653aaef349f8d3151bc00bed118db8fd11ebcd`，已下载并核验 CRC。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：395,670,059 bytes；SHA256 `8f8a0d6f75dc0644ce0d816127d0a6e53670ebb94115654f70bfc42ea73b206e`；CRC 通过；54 个条目（52 个文件、2 个目录），24 个 EXE（23 款业务工具 + 工具箱启动器）、24 份逐款中文说明书。
- 新产品确认包含：`package/MainlandVehicleMaintenanceLedger.exe` 和 `package/说明书/23-车辆维保与费用台账助手-用户说明书.md`。内层 ZIP 时间戳：2026-11-16 00:42:50 UTC（北京时间 08:42:50）。
- 套餐说明 A–F 六个系列齐全；E 系列现为 3 款（销售客户跟进、求职申请、车辆维保台账），建议价 19.9 元；F 全系列为 23 款业务工具 + 启动器，建议价 39.9 元。所有价格仍为待成交验证建议价。
- 分类套餐 artifact ID `14188209671`，381,100,745 bytes；外层 CRC 通过。A/B/C/D/E 分别 5/8/4/3/3 款；五个内层 ZIP CRC 全部通过，EXE 数与说明书数分别一致。E 包包含车辆维保助手 EXE 及说明书。
- Manifest artifact ID `14188169946`，2,639 bytes；已下载并核验 ZIP CRC。清单声明内层包 395,670,059 bytes、SHA256 与实测一致、19 个分片、每片 20 MiB。
- 分片 artifact ID `14188732996`，395,673,387 bytes。
- 客户包 job `133020932788` 完成 ZIP 检查、上传、重新下载、二次检查、分片与 manifest；日志明确记录 `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`，重新下载包与已检查包逐字节一致。

## 新产品与既有缺陷修复
- 新增 23 号业务产品：车辆维保与费用台账助手。离线记录车牌/车辆、日期、里程、保养、维修、保险、年检、轮胎、燃油/充电、停车/通行费用、服务商、金额及下次提醒；本地 JSON SHA256 完整性校验和原子持久化；CSV UTF-8 BOM、公式注入防护、重复编号拒绝；备份/恢复校验和 100 MiB 限制。新增中文说明书、工具箱入口、独立授权产品 ID、Windows 构建矩阵及 E 分类套餐。
- 修复门店食品安全巡检助手加载本地数据前未限制文件大小的问题：加载前拒绝超过 100 MiB 的本地 JSON，原文件保留；新增回归测试。
- 当前产品数量：23 款业务软件 + 1 个工具箱启动器；客户包 24 EXE、24 份产品说明书。

## 最新 ABE 与独立 Windows EXE Build
- ABE main push run #459：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43781738457)，build/deploy 2/2 success；build job `133020251434` 为 428 passed in 1.95s，deploy job `133020355152` 成功。
- Pages artifact ID `14188836229`，47,755 bytes，SHA256 `f831ea255247f8ca713da09ae1899d3f0ac477281e240130769dde016aa433fe`；已下载，外层 ZIP CRC 通过，内部 TAR 198 个条目、20 个产品 JSON、12 个闲鱼 listing。
- main Windows EXE Build run #204：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43781738437)，test/build 2/2 success；artifact ID `14187834007`，11,125,937 bytes。

## 授权最终验收
- 客户端内嵌公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置文件公钥 DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不一致。
- 未猜测、替换、创建或轮换生产密钥；未要求用户上传私钥。最终只需要用户在可信 Windows 电脑用真实本地私钥导出公钥 PEM 或 SHA256 指纹。
- 真实 Windows GUI、卖家公钥匹配、真实签发/激活、退出重启持续有效性仍待验收；所有软件继续标记为待最终验收，不得宣称正式可销售。

---

# 2026-11-16 main run #384 正式客户包复核与 PR #60 开发记录

## 最新已核验 main 正式客户包
- 本次检查时 main HEAD 为文档提交 `2fa940e1f88c48d3cf16a143dcb29b8a001ea0cd`；本次 main 客户包对应产品代码提交 `a3d0f8339c5fb35e449beb858dba0cf7ee41e3f1`，其后 main HEAD 仅有发布文档提交，不包含产品代码变化。
- Mainland Windows EXE main push run #384：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43714431878)，24/24 jobs success、无失败 job；23 个业务软件/启动器矩阵 job + 1 个客户包 job。客户包 job `132813330376` 完成系列包、ZIP 检查、上传、重新下载复检、分片和 manifest。
- 正式 main artifact `mainland-phase1-customer-package` ID `14160949727`，381,001,327 bytes；外层 SHA256 `61df481f58272645237b408a6860b800c0555e3ad45f361b39f3ddb1de140604`，外层 CRC 通过。已实际下载并核验。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：380,892,211 bytes，SHA256 `9d43e2d55ea43312cc1b4c9b22147f940aa718c9a59e32897b2e43e19df4e5c0`；CRC 通过。52 个条目（50 个文件、2 个目录），23 个 EXE（22 款业务工具 + 启动器）、23 份逐款中文说明书；套餐说明与分类目录含 A–F 六个系列及“待市场验证”售价说明。内层 ZIP 时间戳：2026-11-15 12:36:02 UTC（北京时间 20:36:02）。
- Manifest artifact ID `14161184180`，2,599 bytes；声明内层包 380,892,211 bytes、SHA256 与实测一致、19 个分片、每片 20 MiB。已下载并检查 manifest ZIP CRC。
- 分类套餐 artifact ID `14162070434`，366,315,910 bytes；外层 CRC 通过。A/B/C/D/E 分别 5/8/4/3/2 款；每个分类 ZIP CRC 通过，EXE 数与说明书数分别一致。
- 以上为 PR #57 合并后的真实 main 正式客户包。它仍是 22 款业务软件版本，不包含本次 PR #60 新增的车辆维保与费用台账助手。

## 最新 Autonomous Business Engine 与独立 Windows EXE Build
- ABE schedule run #458：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43749214487)，head SHA `2fa940e1f88c48d3cf16a143dcb29b8a001ea0cd`，build/deploy 2/2 success；build job `132919191796`：416 passed in 2.24s；deploy job `132919269792` 成功。
- Pages artifact ID `14175074310`，47,768 bytes，SHA256 `0089953b2e0bdc60e47a2d98ecc26f9acf09766619917d76f3c96c3d0657cc2b`；已下载，外层 ZIP CRC 通过。
- main Windows EXE Build run #199：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43714431872)，test/build 2/2 success；FreelancerInvoiceKit artifact ID `14161793316`，11,126,665 bytes。

## PR #60：修复与新增产品
- PR [#60 Add offline vehicle maintenance ledger and guard oversized inspection data](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/60) 当前仍为 open，分支 `feat/vehicle-maintenance-ledger-20261116`。
- 新增离线车辆维保与费用台账助手：车辆/车牌、日期、里程、保养/维修/保险/年检/轮胎/燃油充电/停车通行、服务商、金额和下次提醒；JSON SHA256 校验、原子持久化、CSV BOM/公式保护、重复编号拒绝、备份恢复与限额；新增中文说明书、启动器、独立授权产品 ID、分类 E 套餐和 24 EXE/24 说明书构建检查。
- 同时修复食品安全巡检助手启动时未限制本地 JSON 文件大小的问题：加载前拒绝超过 100 MiB 的文件，保留原文件，并新增回归测试。
- PR run #385：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43781003131)，24 个矩阵 job 中 23 success、1 failure；失败 job `133017928793` 是 launcher regression，具体为 `tests/test_mainland_launcher.py` 的 EXE 白名单漏加新 EXE，以及工具箱说明书漏列新产品（2 failed、64 passed）。不是车辆台账功能 job 失败。
- 已修复启动器白名单、工具箱说明书和数量断言；PR run #386：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43781320663) 正在重新验证。记录更新时 20 个 job in progress、4 个 queued、尚无失败 job；必须等全矩阵及客户包 job 全部成功后才可合并。
- PR #60 尚未合并，任何 PR 候选产物均不得标记为 main 正式客户包。

## 授权最终验收
- 客户端内嵌公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置文件公钥 DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不一致。
- 未猜测、替换、创建或轮换生产密钥；未要求用户上传私钥。最终只需要用户在可信 Windows 电脑用真实本地私钥导出公钥 PEM 或 SHA256 指纹。
- 真实 Windows GUI、卖家公钥匹配、真实签发/激活、退出重启持续有效性仍待验收；所有软件继续标记为待最终验收，不得宣称正式可销售。

---

# 2026-11-15 PR #55/#56/#57 合并与候选包复核

## 当前 main 与 PR
- PR #57 合并后的产品代码 main commit：`a3d0f8339c5fb35e449beb858dba0cf7ee41e3f1`（squash merge）；PR #58 随后仅更新本发布状态文档；本次检查时 open PR=0。
- PR [#55 Reject malformed offline license payloads safely](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/55) 已合并，代码提交 `8c0d044ac506c973bd288ccce89d488ae198d522`。PR Mainland Windows run #378：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43710059824)，24/24 jobs success、无失败 job；库存矩阵 job `132799462160` 为 66 passed、源码自测通过、PyInstaller build success、冻结 EXE 自测退出码 0。新增顶层 JSON 数组、非对象 payload、非字符串/空白签名的拒绝测试；没有修改生产密钥、产品 ID、设备绑定或签名算法。
- PR [#56 Harden small-shop inventory persistence and CSV safety](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/56) 已合并，代码提交 `ea504665dad8c6a521998f4c06cf7cf815fc15ec`。PR Mainland Windows run #380：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43711588813)，24/24 jobs success、无失败 job；库存矩阵 job `132804123203` 为 75 passed、PyInstaller build success、冻结 EXE 自测退出码 0。
- PR [#57 Recover safely when the local inventory file is unreadable](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/57) 已合并，main merge commit `a3d0f8339c5fb35e449beb858dba0cf7ee41e3f1`。PR Mainland Windows run #383：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43714027518)，24/24 jobs success、无失败 job；库存矩阵 job `132811581920` 为 78 passed in 1.58s、PyInstaller build success、`FROZEN_EXE_SELF_TEST_OK` 且退出码 0。客户包 job `132812096494` 的分类套餐、ZIP 检查、上传、重新下载、逐项复检、分片和 manifest 均成功，并记录 `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`。

## 小店库存盘点助手改进
- JSON 数据和 CSV 导出采用同目录临时文件、flush/fsync 与原子替换；新增/编辑/删除/CSV 导入/恢复先在内存构造候选数据，写入成功后才更新内存状态。
- 拒绝 NaN/Infinity、重复商品编码、异常 CSV 表头/行宽、超大 CSV、超量库存与不符合格式的备份；导出对 Excel/WPS 公式样式文本做保护，并在重新导入本软件导出文件时还原原文。
- PR #57 新增损坏库存文件恢复模式：JSON 损坏、格式错误或超限时，程序不再直接崩溃，也不会以空库存覆盖原文件；进入只读恢复模式，禁用新增/编辑/删除/CSV 导入导出和普通备份，仅允许选择有效备份。备份校验通过且原子替换成功后才解除恢复模式；无效备份或写入失败会保留原文件和恢复状态。
- 中文说明书已新增异常启动与数据恢复章节，说明备份恢复步骤和无可用备份时应先复制保留原始数据文件。

## PR #57 候选客户包（不是 post-merge main artifact）
- PR run #383 的 `mainland-phase1-customer-package` artifact ID `14160769749`，381,002,535 bytes；artifact digest `ca56559859b2f6623c8ff8d0fee6cb8c92907e8a77a7712d90d99b7f2c680c2c`。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：380,893,288 bytes，SHA256 `f309d600cc831b4dae78457df1821bce45058cf9ad129c1d790d604c0b2e536b`；CI inspection CRC=passed，52 个条目（50 个文件、2 个目录），23 个 EXE（22 款业务工具 + 工具箱启动器）、23 份逐款中文说明书。inspection 的数量与实际构建清单一致。
- 内层 ZIP 时间戳：2026-11-15 12:31:10 UTC（北京时间 20:31:10）；客户包 artifact 创建时间 12:31:33 UTC。包内包含说明书索引、README、套餐说明、分类目录和 inspection JSON。
- 分类套餐 artifact ID `14161023866`，366,320,256 bytes；A/B/C/D/E 分别 5/8/4/3/2 款，F 为 22 款业务工具 + 启动器。建议售价 A–D 29.9 元、E 19.9 元、F 39.9 元，仍为待市场验证建议价，不代表成交。
- Manifest artifact ID `14161208477`（2,603 bytes）；分片 artifact ID `14161895594`（380,896,616 bytes）。以上均属于 PR #57 run #383 的候选产物，不冒充 main 正式发布包。

## 合并后 main 包状态：仍待独立确认
- PR #57 已合并至 main，但本次可用的 GitHub Actions 查询接口只返回 pull_request 触发的 workflow runs，无法列出 push/schedule 触发的 run。对 merge commit `a3d0f8339c5fb35e449beb858dba0cf7ee41e3f1` 查询后未返回 main push run，因此没有虚构 main run 编号或 artifact ID。
- 最近一个有完整独立下载核验记录的 main 客户包仍是 run #375，artifact ID `14159408627`；它对应旧产品代码提交 `9800b9df9b619aa8f3b259b67ca5167e74bfe0c7`，早于 PR #55/#56/#57，不能作为当前 main 交付包。
- 因此 PR #57 候选包虽通过完整 CI 检查，但**当前 main 正式客户包仍待 post-merge push workflow 的独立确认和下载核验**。不得用 run #375 历史包或 PR #383 候选包冒充当前 main 包。

## ABE 与授权验收
- 当前 `.github/workflows/business-engine.yml` 仍配置 main push、手动触发和每 6 小时 schedule。最近可直接复核的 ABE 记录为 run #449：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43708780200)，build/deploy 2/2 success、402 passed，Pages artifact ID `14159034388`。本次接口不能列出较新 push/schedule run；#449 是本次审计中最新可直接核验记录，不宣称它一定是最新实际运行。
- 客户端内嵌公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置文件公钥 DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不一致。
- 本轮未猜测、替换、创建或轮换生产密钥；卖家私钥仍不在仓库，也未要求上传私钥。最终验收仍需用户在可信 Windows 电脑本地导出真实卖家公钥 PEM 或 SHA256 指纹用于比对；绝不提供私钥。
- **所有产品继续标记为待最终验收，不可宣称已经正式可销售。** 尚缺真实 Windows GUI 全流程、卖家公钥匹配、真实签发/激活和退出重启后的持续有效性复验。

---

# 2026-11-15 PR #51 合并与 main run #375 发布复核

## 当前主线与 PR
- PR [#51 Add offline expense reimbursement risk audit and report export](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/51) 已于 2026-11-15 11:24:31 UTC squash 合并；产品代码 main merge commit：`9800b9df9b619aa8f3b259b67ca5167e74bfe0c7`，PR head：`de6b6d806eb9c95a354ced65ba2a7196a38b128f`。
- PR #51 验证 run #374：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43668220108)，24/24 jobs success、无失败 job。费用报销工具 job `132672278785`：102 passed in 2.11s、`SELF_TEST_OK`、PyInstaller build success、`FROZEN_EXE_SELF_TEST_OK` 且退出码 0。
- PR #51 候选客户包 artifact ID `14143387870`（380,991,317 bytes），仅作为 PR 验证产物；内层 ZIP SHA256 `53e92b9357cabc95d0b5117b7c74f9d8e902ec72d61e3cd2498f91fd023114c8`，23 个 EXE、23 份产品说明书，已下载核验。它不是 main 发布包，不替代下方 main run #375。

## PR #51 功能
- 新增完全离线、确定性的报销风险核验规则集 `CN-EXPENSE-2026.11.1`：疑似重复候选、无发票、待补票、待处理超期、付款日期早于费用日期。
- 每条命中包含规则编号、风险等级、核验依据和建议动作；疑似重复只作人工复核线索，不认定舞弊；30 天/60 天是内部管理提醒，不是法律、税务或监管期限。
- 主界面按当前筛选范围核验，支持 UTF-8 BOM CSV 风险报告导出、公式注入防护和原子替换；空结果也可导出只有表头的报告。
- 中文说明书已更新。未增加网络、AI、云端、VPN 或外部 API 依赖；未改动任何授权密钥。

## 合并后的 main Mainland Windows EXE run #375
- [Actions run #375](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43708780189)，event=push，head SHA 与 main 产品代码提交一致：`9800b9df9b619aa8f3b259b67ca5167e74bfe0c7`；24/24 jobs success（23 个产品/启动器 build + 1 个客户包 job），无失败 job。
- 费用报销工具 job `132795599936`：102 passed in 1.96s、`SELF_TEST_OK`、PyInstaller build success、`FROZEN_EXE_SELF_TEST_OK` 且退出码 0。
- 供应商采购比价助手 job `132795600038`：70 passed in 1.13s、源码自测通过、冻结 EXE 自测退出码 0。
- 客户包 job `132796096751` 的分类套餐生成、预上传检查、上传、重新下载、复检、分片和 manifest 步骤全部成功；日志明确记录 `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`。

## run #375 main 客户包下载核验
- main artifact `mainland-phase1-customer-package` ID `14159408627`，380,985,894 bytes；外层 ZIP SHA256 `95eed3c28314b6e73f639b84b428d60cb371d09e4d54c1e58102eb3891162e48`，已实际下载，外层 CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：380,876,562 bytes，SHA256 `c266187be2f0a90f385198240a7c1c6c50b476e5fb319238d616de642d6ba2b4`；ZIP CRC 通过。52 个条目（50 个文件、2 个目录），23 个 EXE（22 款业务软件 + 工具箱启动器）、23 份独立产品说明书；另含说明书索引、README、套餐说明和 inspection JSON。inspection 的 exe_count/manual_count 与实际清单一致。
- 内层 ZIP 时间戳范围：2026-11-15 11:27:08–11:27:10 UTC；客户包 artifact 创建时间 11:27:29 UTC。说明书 `13-费用报销管理助手-用户说明书.md` 已包含风险核验章节和规则版本 `CN-EXPENSE-2026.11.1`。
- Manifest artifact ID `14159543477`，2,605 bytes；已下载核验，声明内层 ZIP 380,876,562 bytes、SHA256 与实测一致、19 个分片、每片 20 MiB。
- 分类套餐 artifact ID `14158913489`，366,301,996 bytes；外层及 A–E 五个内层 ZIP CRC 均通过，A/B/C/D/E 分别为 5/8/4/3/2 款，每包 EXE 数与说明书数一致。F 全系列套餐包含 22 款业务工具 + 启动器，位于主客户包。
- 分片 artifact ID `14158974912`，380,879,890 bytes。套餐建议价 A–D 29.9 元、E 19.9 元、F 39.9 元仍为待市场验证价格，不代表实际成交价。

## Autonomous Business Engine 与独立 Windows EXE Build
- ABE run #449：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43708780200)，head SHA 为 `9800b9df9b619aa8f3b259b67ca5167e74bfe0c7`，build/deploy 2/2 success；build job `132795599692`：402 passed in 2.65s，产品工厂日志 `"error": null`，无 fallback 记录；deploy job `132795716141` success。
- Pages artifact ID `14159034388`，47,771 bytes，SHA256 `0cab89ce97dd16ec45fbfb5252ecf325a30e5984d9821cdf7688d3045476e979`；已下载，外层 ZIP CRC 通过，内部 TAR 198 个条目（17 个 product.json、12 个闲鱼 listing.txt、32 个 index.html）。
- Windows EXE Build run #193：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43708780175)，test/build 2/2 success；测试 `2 passed in 0.52s`；FreelancerKit EXE artifact ID `14158989651`，11,126,516 bytes，PyInstaller build 与 smoke check 成功。

## 授权与最终验收
- 客户端内嵌公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`。
- `config/mainland_license_public_key.pem` DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`；两者仍不一致。
- 本批次未猜测、替换、创建或轮换生产密钥；卖家私钥不在仓库，也未要求用户上传私钥。
- **交付仍为待最终验收，不可宣称已正式可销售。** 仍缺真实 Windows GUI 全流程、卖家公钥匹配、真实签发/激活和退出重启后的持续有效性复验。用户最终只需在可信 Windows 电脑本地导出公钥 PEM 或 SHA256 指纹用于比对，绝不提供私钥。

---

# 2026-11-14 PR #47/#48 合并复核：报销 CSV 安全与备份恢复保护

## 当前主线与 PR
- 本次产品代码 main merge commit：`948d853331ce06d3c91f0fbdb7d9cfbb2c0829af`（PR #48 squash merge）；本发布状态记录由 PR #49 合并，文档提交：`b759fa594d90f3397dbef6951a15f9b373533217`。
- PR [#47 Harden expense reimbursement CSV import/export and atomic writes](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/47) 已合并，merge commit：`b522432eb286cf3327534ee3de213e3d49b91629`。PR run #368：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43592442790)，24/24 jobs success；报销工具 job `132439847360`：85 passed、`SELF_TEST_OK`、PyInstaller build success、`FROZEN_EXE_SELF_TEST_OK` 且退出码 0。其 customer package artifact `14112374455` 属于 PR 验证产物，不是 main 发布包。
- PR [#48 Validate reimbursement backups and preview restore details](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/48) 已合并，merge commit：`948d853331ce06d3c91f0fbdb7d9cfbb2c0829af`。最终分支 head：`f038e518a7d251d794b15e231924f9418c211507`。Mainland Windows run #371：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43593222403)，24/24 jobs success、无失败 job。报销工具 job `132442174892`：92 passed in 1.50s、`SELF_TEST_OK`、PyInstaller build success、`FROZEN_EXE_SELF_TEST_OK` 且退出码 0。客户包 job `132442681058` 的预上传检查、上传、重新下载、复检和分片/manifest 生成全部成功。
- PR #48 早期 run #370（`43592934925`）24/24 success，但随后增加了“新增/CSV 追加后也必须遵守 100,000 笔备份记录上限”的代码与回归测试；最终以 run #371 为准。
- PR #48 合并后代码 PR 数量为 0；本次发布状态文档另由 PR #49 提交。随后 main push run #372 已完成并独立核验；下方 PR #48 package 仍只标为候选包，不冒充 main 发布包。

## 报销管理助手改进
- CSV 导入/导出：Excel/WPS 公式注入保护、UTF-8 BOM、25 MiB/50,000 条 CSV 限制、严格表头/行宽校验、重复报销单号整批拒绝、原子写入及失败保留原文件。
- 备份创建和恢复统一限制为最多 100,000 笔、100 MiB；新增和 CSV 追加导入也会阻止突破 100,000 笔上限，避免产生无法备份/恢复的数据集。
- 恢复前先检查文件大小、JSON 可读性、备份格式/版本、记录字段和单号唯一性；界面先显示备份时间与记录数量，再由用户确认替换本机数据。验证失败不会覆盖现有数据。
- 新增回归覆盖：备份预览、超大文件、超量记录、损坏 JSON、超限新增/导入、备份写入限制和原数据保留。中文说明书已同步更新。
- 本批次没有修改任何授权公钥、私钥、签名材料或产品 ID。

## PR #48 候选客户包（非 main artifact）
- Artifact `mainland-phase1-customer-package` ID `14113935219`，380,981,187 bytes；已实际下载，外层 ZIP CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：380,872,011 bytes，SHA256 `628dd7dccb1480658de4692709c86c193b24479b11e461a443aea857b038a1d7`；ZIP CRC 通过。共 52 个条目（50 个文件、2 个目录），23 个 EXE（22 款业务软件 + 工具箱启动器）、23 份产品说明书；另含说明书索引、README、套餐说明和分类目录。
- 内层 ZIP 文件时间：2026-11-14 12:09:36 UTC（北京时间 20:09:36）；candidate artifact 创建时间：12:09:52 UTC。
- Manifest artifact ID `14112992950`，2,603 bytes；声明内层 ZIP 380,872,011 bytes、SHA256 与实测一致、19 个分片、每片 20 MiB。
- 分类套餐 artifact ID `14113670763`，366,300,236 bytes；外层 ZIP CRC 通过；A/B/C/D/E 分别为 5/8/4/3/2 款，五个 ZIP 的 CRC 均通过，每包 EXE 数与说明书数一致。套餐建议价 A–D 29.9 元、E 19.9 元、F 39.9 元，仍仅为待市场验证建议价。
- 以上均为 PR #48 run #371 候选产物；不可写成 post-merge main artifact，也不能替代 main push 后的独立复核。

## PR #48 合并后的 main run #372：客户包独立复核

- 当前 main HEAD：`a719104b7a3534720da4ff96ddbbd650b412b5f5`。Mainland Windows EXE run #372：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43593485595)，对应产品代码提交 `948d853331ce06d3c91f0fbdb7d9cfbb2c0829af`；HEAD 与构建提交相比仅多 2 个 `docs/RELEASE_STATUS.md` 文档提交（43 行新增，无产品源码变化）。
- run #372 共 24/24 jobs success（23 个 Windows 产品/启动器 build + 1 个客户包 job），无失败 job。费用报销工具 job `132442973744`：`92 passed in 1.22s`、`SELF_TEST_OK`、PyInstaller build success、`FROZEN_EXE_SELF_TEST_OK` 且退出码 0。客户包 job `132443514727` 的分类套餐、预上传检查、上传、重新下载、复检、分片和 manifest 步骤均成功。
- 客户包 artifact ID `14113312345`，380,987,561 bytes；GitHub artifact digest / 实测外层 ZIP SHA256：`2b09106863e4be1fbcd6dbb54ae8227fbab93e248dff02dc3c11c85f5b5041f5`，外层 CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：380,878,567 bytes，SHA256 `9a4e7992d34d8d37bb410e75e2f8dbcd9504dd402bed9b61acbd6cfadc921b6d`，CRC 通过；52 个条目（50 个文件、2 个目录），23 个 EXE（22 款业务软件 + 工具箱启动器）、23 份产品中文说明书，另有说明书索引、README、套餐说明、分类目录和 inspection JSON。Inspection JSON 的 `exe_count=23`、`manual_count=23`、`entry_count=52`、`crc=passed` 与内层 ZIP 一致。内层 ZIP 文件时间戳统一为 2026-11-14 12:13:06 UTC；artifact 创建时间 12:13:29 UTC。
- Manifest artifact ID `14113217581`，2,600 bytes；外层 CRC 通过，声明内层 ZIP 为 380,878,567 bytes、SHA256 与实测一致、19 个分片、每片 20 MiB。
- 分类套餐 artifact ID `14113268554`，366,305,222 bytes；外层 CRC 通过，A–E 五个分类 ZIP 均单独检查且 CRC 通过：A 办公效率 5 EXE/5 说明书；B 门店经营 8/8；C 财务与交易 4/4；D 合同工程物业 3/3；E 客户与个人事务 2/2。系列目录确认 22 款业务工具无重复、无遗漏；F 全系列套餐由主客户包提供。建议售价仍为待市场验证价。
- 本轮实际下载了客户包、manifest、分类套餐和 ABE Pages artifact；未将 PR #48 候选包作为 main 发布包。

## 最新 Autonomous Business Engine run #447

- [ABE run #447](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43648154753)，head SHA 与当前 main HEAD 一致，build/deploy 2/2 success。
- build job `132610452859`：`392 passed in 2.01s`；产品工厂日志 `error: null`，没有外部 API fallback；deploy job `132610544974` 报告 Pages deployment success。
- Pages artifact ID `14134059216`，47,759 bytes，外层 ZIP SHA256 `9f2571c90eaf1808af6b3496bcb3228bade6cce923f1c3df9f296a3418d8dd7d`，CRC 通过；内部 TAR 198 个条目，含 17 个 `product.json` 和 12 个闲鱼 `listing.txt`。

## 最近已核验的 main 客户包（PR #47/#48 之前）
- 最新已实际下载的 main package 仍是 run #367：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43549982263)，对应 PR #45 产品代码提交 `27a6a61fb16049dc30ad3bc928c4aa503c2ec673`。该 run 24/24 jobs success；设备维保 job `132309967123`：102 passed、源码自测通过、冻结 EXE 自测退出码 0。
- Main customer package artifact ID `14095099033`，380,983,865 bytes；已在本轮再次下载核验，外层 ZIP CRC 通过。内层 ZIP 380,874,536 bytes，SHA256 `46f8136932f4338e5378bb81ba5e57201a769f30507198ef79fb2caabcda6460`，CRC 通过；52 个条目、23 个 EXE、23 份产品说明书；内层时间 2026-11-14 03:10:30 UTC。
- Manifest artifact ID `14095389568`，声明 bytes 与 SHA256 和实测完全一致；分类套餐 artifact ID `14094699964`，A/B/C/D/E 为 5/8/4/3/2 款，全部 CRC 通过。
- **run #367 的 main 包不包含 PR #47/#48 的报销 CSV/备份改进，不能作为当前 main 代码的最新交付包。** 必须等待并核验 post-merge main customer package 后，才可将其标为最新 main 客户包。

## Autonomous Business Engine 与独立 EXE Build
- ABE run #439：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43549982247)，build/deploy 2/2 success，380 passed in 2.42s；build 日志 `error: null`，无外部 API fallback；deploy 日志 `Reported success!`。
- ABE Pages artifact ID `14095409292`，47,766 bytes；本轮已下载，外层 ZIP CRC 通过，内部 TAR 198 个条目（152 个文件），含 17 个 `product.json`、12 个闲鱼 `listing.txt`、32 个 `index.html`。
- Windows EXE Build run #184：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43549982211)，test/build 2/2 success；test 日志 `2 passed in 0.23s`；独立 Freelancer EXE artifact ID `14094679753`，11,126,514 bytes，PyInstaller build 与 smoke check 成功。

## 授权与最终验收
- 客户端内嵌公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`。
- `config/mainland_license_public_key.pem` DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。两者仍不一致。
- 本批次没有猜测、替换、生成或轮换任何生产密钥；卖家私钥仍不在仓库，也未要求用户上传私钥。
- **当前交付仍为待最终验收，不可宣称已正式可销售。** 尚缺 post-merge main 包独立核验、真实 Windows GUI 全流程、卖家公钥匹配、真实签发/激活以及退出重启后的持续有效性复验。用户最终只需在可信 Windows 电脑本地导出公钥 PEM 或 SHA256 指纹用于比对；绝不提供私钥。

---

# 2026-11-14 产品代码发布复核：PR #45 合并与 Mainland run #367

- 本次产品代码发布提交：`27a6a61fb16049dc30ad3bc928c4aa503c2ec673`；PR [#45 Add equipment maintenance cost attribution reports](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/45) 已 squash 合并，PR head `70a1ad0512273c30239017b8958f070aee1ba42d`。合并后代码 PR 无未解决项。
- PR Windows 验证 run #366：[`43549562859`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43549562859)，24/24 jobs success（23 个产品/启动器 build + 1 个 customer package job）。设备维保 job `132308620606`：`102 passed`、`SELF_TEST_OK`、PyInstaller build success、`FROZEN_EXE_SELF_TEST_OK` 且退出码 0。
- 合并后的 main Mainland Windows EXE run #367：[`43549982263`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43549982263)，提交与 PR merge SHA 一致，24/24 jobs success（23 个 Windows 产品/启动器矩阵 job + 1 个客户包 job），无失败 job。设备维保 job `132309967123`：`102 passed in 1.25s`，源码自测通过，PyInstaller 构建成功，冻结 EXE 自测 `FROZEN_EXE_SELF_TEST_OK`、退出码 0。
- 同一 main commit 的 Windows EXE Build run #184：[`43549982211`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43549982211)，test/build 2/2 success；test 日志 `2 passed`。
- 同一 main commit 的 Autonomous Business Engine run #439：[`43549982247`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43549982247)，build/deploy 2/2 success，完整测试 `380 passed`；Pages artifact ID `14095409292`，47,766 bytes，部署日志 `Reported success!`，无失败 job。

## run #367 main 客户包下载核验

- 客户包 artifact `mainland-phase1-customer-package` ID `14095099033`，380,983,865 bytes，外层 artifact SHA256 `941b7fbec2214ea7edebac617d9f873cddb853c7c53b15d61b126748be09254e`；已实际下载，外层 ZIP CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：380,874,536 bytes，SHA256 `46f8136932f4338e5378bb81ba5e57201a769f30507198ef79fb2caabcda6460`；ZIP CRC 通过。共 52 个条目（50 个文件、2 个目录），23 个 EXE（22 款业务软件 + 工具箱启动器）、23 份产品中文说明书；说明书索引 README 另计。包内设备维保说明书已包含“维保成本分析”新功能。
- 工作流 inspection JSON 与实际 ZIP 一致：`exe_count=23`、`manual_count=23`、`crc=passed`。内层 ZIP 时间戳统一为 2026-11-14 03:10:30 UTC（北京时间 11:10:30）；客户包 artifact 创建于 03:10:52 UTC（北京时间 11:10:52）。
- manifest artifact ID `14095389568`，2,605 bytes，artifact SHA256 `9169b44b33bce0378c66e01f1f81850230514b283996e5ff482de48e1288f88e`；清单声明内层 ZIP bytes `380874536`、SHA256 与实测一致、`parts=19`、每片 20 MiB。manifest ZIP CRC 通过。
- 分片 artifact ID `14095940844`，380,877,864 bytes，artifact SHA256 `8ced8d08df98d28a816a45ab159a53ecbc46af502b0a7da1d4f72335de855141`。
- 分类套餐 artifact ID `14094699964`，366,299,781 bytes，artifact SHA256 `a6d0a23649b925cf36b63a6323e7246535be1fe59954f1c916a013d6e76885a4`；外层及 A–E 五个内层 ZIP CRC 均通过，数量分别为 A 5 款、B 8 款、C 4 款、D 3 款、E 2 款，每个分类 ZIP 的 EXE 数与产品说明书数一致。F 综合套餐在主客户 ZIP 内。
- CI 已重新下载刚上传的客户包并完成逐字节比对：`POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`。套餐说明含 A–F 六个系列；建议价 A–D 29.9 元、E 19.9 元、F 39.9 元仍只是待市场验证价格，不代表实际成交价。

## 设备维保成本分析功能

- 按设备、服务商/人员、月份三个维度统计已登记维保次数、费用、费用占比、单次平均费用、停机时长和最近维保日期；支持包含边界的日期区间筛选及每个视图独立 CSV 导出。
- CSV 继续使用 UTF-8 BOM、公式注入防护和原子写入。新增回归覆盖多设备归集、服务商排名、月份趋势、费用占比、零记录设备、日期边界、非法区间、空服务商、零费用及公式注入。
- 报表只分析软件中已登记的维保费用/停机时长，不包含采购价、能源、工资或停产损失；不是完整 TCO、会计入账依据或供应商质量定责结论。

## 授权与最终验收状态

- 授权代码未做密钥猜测、替换或轮换；卖家私钥未上传、未创建、未读取、未修改。
- 客户端内嵌公钥 SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不一致。
- **交付状态仍为待最终验收，不可宣布可正式上架。** CI 冻结 EXE 非交互自测不等于真实 Windows GUI 全流程验收；卖家公钥匹配、真实授权签发/激活/退出重启后复验、逐款 GUI 使用与数据持久化/备份恢复验收尚未完成。
- 唯一待用户操作：在可信 Windows 电脑本地导出卖家公钥 PEM 或 SHA256 指纹，只提供公钥或指纹用于比对；绝不发送私钥。密钥匹配后才可进行真实签发、激活及重启复验。

---

# 2026-11-13 main 最新发布复核：销售 CSV 安全升级与 run #359

- 本轮 main 最新代码提交：`7b42d530ca3da41c747d4b5f1b83bc30334c9040`（PR #42 squash merge）；当前代码 PR 已全部合并，文档更新 PR 另行记录。
- PR #42：[`Harden sales follow-up CSV import and export`](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/42)，已合并。代码改动仅涉及轻量销售客户跟进工具、对应回归测试和中文说明书；未更改授权密钥。
- PR 验证 run #358：[`43420709979`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43420709979)，23/23 jobs success。销售工具测试 `70 passed`，源码自测通过，冻结 EXE 自测退出码 0，客户包检查及重新下载比对通过。
- PR 初次验证 run #357 曾失败：销售工具测试 3 项失败，根因为 Windows `PathLike` 与字符串拼接不兼容，以及“缺少末尾字段”的测试行全空而被正确当作空行跳过。已修复为 `os.fspath` 路径规范化，并让回归样本保留一个非空字段；最终 run #358 通过。
- 合并后的 main push Mainland Windows EXE run #359：[`43421227851`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43421227851)，22 个产品/启动器矩阵 job + 1 个客户包 job，共 23/23 success。销售工具 job `131871445006`：`70 passed in 1.05s`，PyInstaller 构建成功，冻结 EXE 日志为 `FROZEN_EXE_SELF_TEST_OK`，退出码 0。
- 同一 main commit 的 Windows EXE Build run #175：[`43421227900`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43421227900)，test/build 均 success。
- Autonomous Business Engine run #435：[`43421227859`](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43421227859)，build/deploy 均 success，`334 passed`；外部数据请求返回 HTTP 502，按既有 fallback 继续完成，日志明确记录 `fallback: HTTPError`，不得把外部 API 描述为成功。Pages artifact ID：`14034586133`（47,791 bytes）。

## run #359 main 客户包下载核验

- 客户包 artifact：`mainland-phase1-customer-package`，ID `14034337030`；外层 artifact ZIP：366,209,095 bytes，SHA256 `e8ba60f0c3bf79b9eb8c7b2dcd3ba575aab2754f1404573b9bbc05eb1e06bc63`。
- 已下载并解压核验内层 `Phase1-Mainland-Windows-Tools.zip`：366,103,639 bytes，SHA256 `5d1fb7b76df420addddc7e3f0f7be0ab8847be10322b77da7949f567e12601b1`；外层、内层 ZIP CRC 均通过。
- 内层 ZIP：50 个条目（48 个文件、2 个目录），22 个 EXE（21 款业务软件 + 工具箱启动器）、22 份产品中文说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明 TXT、1 份分类套餐目录。工作流 inspection JSON 的 `exe_count=22`、`manual_count=22`、`crc=passed`。
- 内层文件时间戳：2026-11-13 12:00:32 UTC（北京时间 20:00:32）；客户包 artifact 创建时间 12:00:50 UTC（北京时间 20:00:50）。
- manifest artifact ID：`14033773375`；声明内层 ZIP bytes `366103639`、SHA256 `5d1fb7b76df420addddc7e3f0f7be0ab8847be10322b77da7949f567e12601b1`、`parts=20`、每片 18 MiB，与实际内层 ZIP 完全一致。
- 分类套餐 artifact ID：`14033569217`，5 个独立 ZIP 均 CRC 通过：A 办公效率 5 款、B 门店经营 7 款、C 财务与交易 4 款、D 合同工程物业 3 款、E 客户与个人事务 2 款；各自均包含对应数量的 EXE 和说明书。F 综合套餐为 21 款业务软件 + 工具箱启动器。
- 套餐建议价仍只是待市场验证价格：A–D 各 29.9 元、E 19.9 元、F 39.9 元；没有闲鱼成交证据，不得写成已验证成交价。
- 分片 artifact ID：`14034172517`。

## 销售客户跟进工具本轮改进

- CSV 导出增加 Excel/WPS 公式注入防护，UTF-8 BOM，先完整生成再同目录临时文件写入、flush/fsync 和原子替换；替换失败保留原文件。
- CSV 导入改为严格表头与行宽校验：拒绝重复字段、额外字段、多余列、缺少单元格、非法/非有限金额；单文件限制 25 MiB、最多 50,000 条。
- 本软件导出的公式安全前缀在重新导入时还原，保持客户资料往返一致。
- CSV 导入显示全量替换确认；现有数据会先生成 `sales.json.before-csv-import-时间戳.json`，再原子替换主数据。备份或替换失败时原数据保持不变。
- 新增回归覆盖：公式安全往返、UTF-8 BOM、原子导出失败、重复/额外表头、行宽异常、NaN/Infinity、自动导入前备份、主数据替换失败保留原数据。

## 授权与最终验收状态

- 授权代码未进行密钥猜测、替换或轮换；卖家私钥仍不在仓库，也不应上传。
- 仓库两份公钥仍存在既有指纹差异：客户端内嵌公钥 SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；config 公钥 SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。
- **交付状态仍为待最终验收。** run #359 证明 Windows CI 构建、冻结 EXE 非交互自测和 ZIP 结构/哈希核验通过；不等于真实 Windows GUI、真实卖家密钥签发、授权激活及重启后持续有效已经验收。不得标注为正式可销售授权版。
- 最终用户操作仍只有一项：在可信 Windows 电脑用本地私钥导出公钥 PEM 或 SHA256 指纹，仅提供公钥或指纹；绝不上传私钥。完成匹配后再做真实签发/激活/重启测试。

---

# 第一批大陆版发布状态

## 最近一次可复现构建（2026-11-03 20:46，中国标准时间）

- 主分支构建提交：`58016ae270f00dc9a488d5edfc5fbd81393395f9`（PR #9 合并提交）。
- 授权防错 PR：[#9 Guard license issuance with embedded-key match and add public-key export](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/9)，已合并。
- Mainland Windows EXE Actions：[#151](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41638303845)，结论：`success`。
- 10/10 个 Windows 矩阵任务的 job 结论均为 success；但 2026-11-04 对冻结 EXE 日志复核发现旧冒烟检查存在假阳性（见下方更正），不能据此认定 EXE 可运行。
- 总套餐打包 job：成功；Autonomous Business Engine：[#346](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41638303726)，build/deploy 均成功。
- 客户套餐 artifact：`mainland-phase1-customer-package`，ID：`13231977373`，artifact 大小：129,594,654 bytes。
- 下载后外层 artifact ZIP 包含最终客户 ZIP 和大陆版 README；内层客户 ZIP：129,558,555 bytes。
- 内层客户 ZIP SHA256：`1e2f23fe687cb63ce33a18641e61eaf8b155a08f0ed2a2b30ec54c8e3821075c`；与 manifest artifact `13232056237` 中的 SHA256、字节数完全一致。
- ZIP 完整性检查：通过（`ZipFile.testzip() = None`）。内容为 10 个 EXE、10 份产品用户说明书、1 份说明书索引 README、1 份大陆版 README、1 份套餐说明 TXT；共 25 个条目（23 个文件、2 个目录）。
- 分片清单 artifact：`mainland-phase1-package-manifest`，ID：`13232056237`；7 个 20 MiB 分片 artifact 均上传成功。
- 客户 ZIP 内文件时间戳：2026-11-03 12:46:18 UTC；artifact 创建时间：12:46:25 UTC；工作流完成时间：12:46:38 UTC（中国标准时间 20:46:38）。

## 冒烟检查范围

旧版 CI 只检查 PyInstaller one-file 父进程存活 5 秒，未验证子进程启动是否成功；该检查已证明存在假阳性，不能作为 EXE 可启动证据。修复后将用 MAINLAND_EXE_SELF_TEST 环境变量启动冻结程序，等待其在 30 秒内真实退出，并要求退出码为 0。即使新检查通过，也不等于所有 GUI 页面和真实授权激活均已验收。

## 授权系统状态：代码侧已加防错，真实卖家密钥仍待确认

- `src/license.py` 内嵌公钥 SHA256 指纹：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`。
- `config/mainland_license_public_key.pem` SHA256 指纹：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。
- 两份文件均可解析为 Ed25519 公钥，但指纹不同；客户端只使用 `src/license.py` 内嵌公钥，不会自动回退到 config 文件。
- PR #9 已增加签发前公钥比对：`tools/issue_license.py` 会从卖家私钥派生公钥，与客户端内嵌公钥逐字节比较；不匹配即拒绝签发，并仅报告公钥 SHA256 指纹，不输出私钥。
- 新增 `tools/export_license_public_key.py`，可在卖家可信 Windows 电脑本地导出公钥 PEM 和 SHA256 指纹。私钥只在本地读取，不会上传或打印。
- 回归测试覆盖：9 款受保护产品的独立授权路径、签名/客户端格式兼容、错误设备码、过期授权、篡改签名，以及不匹配密钥时拒绝签发。测试使用一次性临时测试密钥，不代表真实卖家密钥已匹配。
- 卖家私钥不在仓库中。不得上传、提交或发送卖家私钥，也不得猜测、替换或新造密钥覆盖现有公钥。

**唯一待用户操作：**在可信 Windows 电脑的项目目录运行：

```powershell
py tools/export_license_public_key.py --private-key "C:\你的私钥路径\seller-private.pem"
```

只把输出的 `SHA256=` 指纹（或公钥 PEM）发回用于比对；不要发送私钥。预期客户端指纹为上面 `src/license.py` 的 `B646...`。如果不一致，签发工具会拒绝生成客户授权，必须先确认密钥归属，再制定明确的密钥轮换方案。

## 上架前剩余验收

1. 卖家本地导出公钥指纹与客户端内嵌公钥匹配。
2. 在真实 Windows 电脑验证实际签发、产品名、设备码、到期日、签名校验、激活和重启后仍有效。
3. 验证无授权、错误签名、错误产品、错误设备及过期授权均被拒绝。
4. 逐款检查首次运行、重启后数据保留、CSV 导入/导出和备份恢复；目前销售客户跟进工具的 JSON 备份/恢复说明最完整，其他业务工具仍需逐款补齐备份恢复验收和中文说明。
5. 完成真实 Windows 终端验收后，再发布闲鱼商品。

## 当前结论

此前 10 款 Windows EXE 的 CI 构建与 ZIP 结构检查曾通过，但冻结程序的实际启动检查存在假阳性。**旧版客户包不能作为已验证可运行的软件交付；须先通过修复后的冻结 EXE 自测，再重新下载验收。真实授权激活也仍待最终验收。**


## 第二阶段新增产品：小店库存盘点助手（开发中，待 CI 验收）

- 新增源码：`apps/小店库存盘点助手.py`，产品授权 ID：`小店库存盘点助手`。
- 功能：本地商品台账、商品编码唯一性检查、库存数量/预警下限、关键词搜索、CSV 追加导入/导出、JSON 备份与恢复。
- 数据保存在 `%LOCALAPPDATA%\\MainlandBusinessTools\\inventory.json`；无需 VPN、ChatGPT、云端 AI 或外部 API。
- CSV 导入遇到重复编码、缺字段或非法数字时整批拒绝，不覆盖现有数据。
- 新增回归测试：保存重载、编辑、CSV 往返、重复导入原子拒绝、错误 CSV 保留原数据、备份恢复及错误备份拒绝。
- 已加入 Mainland Windows EXE 矩阵及客户套餐，新增中文说明书，并把授权路径加入独立产品 ID 测试。
- 当前分支：`feat/inventory-counting-assistant`。此版本尚未通过 GitHub Actions Windows 构建与实际 Windows GUI 验收，不能作为可交付成品；卖家私钥匹配阻塞仍保持独立。


## 2026-11-04 CI 复核更正：冻结 EXE 曾因缺少 src.license 而启动失败

- PR #10 Windows 工作流 run #160：[#41749730335](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41749730335)，head：`91f9c41947b8055dec6e31d9c89db125cc162149`。
- 该 run 的 11 个 Windows build job 与客户套餐 job 全部显示 success；13 个 check run（含安全扫描）全部 success。
- inventory job #126311803673、jobs #126311803038、finance #126311803471、sales #126311804421 的实际日志均出现 `ModuleNotFoundError: No module named 'src'`。旧 PowerShell 检查只看 one-file 父进程 5 秒仍存活，错误地判为成功。
- 根因：PyInstaller 命令未显式将仓库根目录加入分析路径，也未显式收集 `src.license`；one-file 父进程的存活不代表子进程成功。
- 已在 PR #10 分支修复：构建增加 `--paths . --hidden-import src.license`；冻结 EXE 自测通过 `MAINLAND_EXE_SELF_TEST=1` 触发，并要求 30 秒内退出且退出码必须为 0；增加回归测试防止该假阳性再次出现。
- PR #10 run #160 的客户套餐 artifact ID：`13285216933`。已实际下载并检查：外层 artifact 140,742,092 bytes；内层 ZIP 140,702,964 bytes，SHA256 `899bcba088d002b710b73c0d32ffb0bb632dae87dc20f77ccea0e283fe73026c`；ZIP CRC 完整，27 个条目，其中 11 个 EXE、11 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明。ZIP 时间戳为 2026-11-04 08:51:58（中国标准时间）。
- **该 artifact 结构完整但 EXE 启动缺陷尚未修复，因此明确不作为客户交付包。** 修复后的 PR 构建与 artifact 尚待重新验收；不得用该包或旧 run #151 包上架。

## 2026-11-04 Autonomous Business Engine 最新检查

- 最新 scheduled run #355：[#41785613998](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41785613998)，main 提交仍为 `b7d8ba8557326d0dcc7c50d42004651f93b98b32`，结论 success。
- build/deploy 两个 job 均 success；测试日志显示 `37 passed`，product_factory 生成 12 个产品页面，xianyu_factory 执行成功。
- Pages artifact ID：`13301385443`，48,842 bytes。该工作流成功不代表 Windows EXE 已通过实际启动验收。


## 2026-11-04 冻结 EXE 修复后套餐分片失败与修复

- Mainland Windows EXE run #164：[#41819541286](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41819541286)。11/11 个 Windows build job 全部 success；冻结 EXE 自测均在 30 秒内退出且退出码为 0。inventory/job/finance/sales 日志明确出现 `FROZEN_EXE_SELF_TEST_OK`，对应 pytest 分别为 19、14、14、18 项通过。
- 客户套餐 job 在最后的分片数量限制处失败：`Package exceeds the supported 7 x 20 MiB chunk size.`，不是 EXE 编译或自测失败。
- 客户包 artifact ID：`13316700617`。已下载核验：外层 ZIP 176,860,994 bytes，SHA256 `e3e1c1acd723881dc80086125e71a792ceba71e862de37663109fed4dd0355ed`；内层客户 ZIP 176,810,956 bytes，SHA256 `46b5725a3466ce183ddf0325a9354f78526119367d3ea72a7fd51129b9be64f7`。CRC 完整，27 个条目（25 个文件、2 个目录），包含 11 个 EXE、11 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明；ZIP 文件时间戳为 2026-11-04 19:15:50（中国标准时间）。
- 已把分片容量提高到 9 × 20 MiB，并新增第 07、08 分片上传步骤及回归测试。下一次 CI 必须验证完整 package job 和 9 个分片 artifact，不能把 run #164 的失败状态改写成成功。
- **run #164 的 ZIP 结构完整，但工作流整体失败；仍不是正式发布包。** 授权私钥匹配与真实 Windows 授权激活继续待最终验收。


## 2026-11-04 PR #10 修复后成功构建与客户包验收（run #167）

- Mainland Windows EXE run #167：[#41820028863](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41820028863)，提交 `ad10090eda883b88cbd85db79e454b31746cc2c7`，结论 success。
- 11/11 个 Windows build job 全部 success，客户套餐 job success；13/13 check runs success，无失败项。
- 每款产品的回归测试均通过：finance 15、file organizer 18、meetings 15、PDF 15、jobs 15、launcher 15、inventory 20、SOP 15、image 15、sales 19、freelancer 17。11/11 个冻结 EXE 的日志均有 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`，无 `ModuleNotFoundError` 或 traceback。
- 客户套餐 artifact：`mainland-phase1-customer-package`，ID `13316323052`，外层 artifact ZIP 176,855,187 bytes，SHA256 `72c10fecebbbc76f7d837de449bb54188d6a06da1b3af4de82c1a8169f8896dd`。
- 已实际下载并检查内层 `Phase1-Mainland-Windows-Tools.zip`：176,805,147 bytes，SHA256 `8f4da15af5a45b6d34ef747864f0bfc8316460ba3dacf15b1d1c34329ead0e7a`；`ZipFile.testzip() = None`。共 27 个条目（25 文件、2 目录）：11 个 EXE、11 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明 TXT。套餐说明文件时间戳：2026-11-04 19:22:28（中国标准时间）。
- manifest artifact ID `13316627154`，记录的 ZIP 字节数和 SHA256 与实际下载内层 ZIP 完全一致，`parts=9`。9 个分片 artifact：00 `13316771754`、01 `13317805361`、02 `13317925288`、03 `13316442708`、04 `13316188755`、05 `13317940298`、06 `13316821742`、07 `13316677163`、08 `13317380068`。
- **结论：** 新版 11 款 Windows EXE 已通过 CI 冻结模块导入与非交互退出码自测，客户 ZIP 和 manifest 已下载核验；仍未完成卖家私钥匹配及真实 Windows 授权签发/激活/重启验收，故标记为“待最终验收”，不是已可正式销售。


## 2026-11-04 PR #10 已合并及主线复核

- PR #10（小店库存盘点助手）已 squash 合并：主线提交 `ee9164a6c4bede161834d1d51a31f3015f48e2d9`。当前没有未完成 PR。
- 合并前 PR head 的 Mainland Windows EXE run #170：[#41821090496](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41821090496)，11/11 个 Windows build job 与客户套餐 job 全部 success；每款冻结 EXE 自测退出码为 0。客户包 artifact ID `13317706559`，manifest artifact ID `13317191946`。
- 合并触发的 main push run #169 被 PR synchronize 事件 run #170 的共享 concurrency group 取消；run #170 验证的是相同的已合并源码树。文档提交后将再触发 main push 构建，单独确认 main 分支。
- Autonomous Business Engine run #356：[#41821071255](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41821071255)，main 合并提交上 build/deploy 均 success；完整测试 `45 passed`，product_factory 生成 12 个产品页面，xianyu_factory 执行成功；Pages artifact ID `13317615142`，48,830 bytes。


## 2026-11-04 main 分支最终复核：run #171

- main commit：`cb50ad35f2dc76e0e70de85a8e5881dee4f89688`；Mainland Windows EXE run #171：[#41821589374](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41821589374)，整体 success，11/11 Windows build jobs 与客户套餐 job 全部 success。
- 11 款冻结 EXE 均通过非交互自测（退出码 0），11 份产品回归测试全部通过；各 job 测试数：jobs 15、SOP 15、PDF 15、sales 19、launcher 15、file organizer 18、meetings 15、inventory 20、finance 15、freelancer 17、image 15。
- main 客户套餐 artifact ID `13317801473`，外层 ZIP 176,862,637 bytes，SHA256 `50fd5d3a0b9a2af2bab4fd35c91947666b931937a62b99a27acb3996783fc7dd`；内层 ZIP 176,812,698 bytes，SHA256 `6e77236f61acbff1db5204c622cc5cc5ace0c26ec9685457c4fa2bbdfd73a104`。已下载，CRC 完整；27 个条目、25 个文件：11 EXE、11 产品说明书、1 说明书索引、1 大陆版 README、1 套餐说明。套餐说明时间戳：2026-11-04 19:33:00（中国标准时间）。
- manifest artifact ID `13317012167`，SHA256 与实际内层 ZIP 一致，字节数 176,812,698，分片数 9。9 个分片 artifact 全部上传成功。
- 最新 Autonomous Business Engine run #357：[#41821589355](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41821589355)，build/deploy success，`45 passed`，生成 12 个产品页面；Pages artifact ID `13317861698`，48,821 bytes。
- **发布状态仍为待最终验收：** 以上证明 11 款 EXE 的构建、冻结模块导入自测和套餐内容通过 CI；未完成卖家私钥指纹匹配及真实 Windows 设备的授权签发、激活、重启验证，不能标记为可直接销售的正式授权版。


## 2026-11-04 本轮复验与第三阶段产品开发

- 本轮重新检查 main 最新提交 `6b74b803012cd40fadf05b0f984a0c02875209b0`、开放 PR（0 个），并复核 Mainland Windows EXE run #171：[#41821589374](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41821589374)。
- 11/11 Windows build jobs、套餐 job 全部 success。小店库存盘点助手 job #126545796209：`20 passed`，冻结 EXE 日志出现 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`，artifact `mainland-inventory-windows` ID `13317751830`。
- Autonomous Business Engine run #357：[#41821589355](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41821589355)，build/deploy success；测试 `45 passed`，product_factory 生成 12 个产品页面，xianyu_factory 执行成功；Pages artifact ID `13317861698`。
- 本轮实际下载客户包 artifact ID `13317801473`（外层 176,862,637 bytes，SHA256 `50fd5d3a0b9a2af2bab4fd35c91947666b931937a62b99a27acb3996783fc7dd`），解出内层 ZIP 176,812,698 bytes，SHA256 `6e77236f61acbff1db5204c622cc5cc5ace0c26ec9685457c4fa2bbdfd73a104`。`ZipFile.testzip() = None`；27 个条目，11 个 EXE、11 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明。套餐说明时间戳 2026-11-04 19:33:00（中国标准时间）。
- manifest artifact ID `13317012167` 已下载，记录字节数 `176812698`、SHA256 `6e77236f61acbff1db5204c622cc5cc5ace0c26ec9685457c4fa2bbdfd73a104`、分片数 9，与实际内层 ZIP 完全一致。
- 新增开发产品：`供应商采购比价助手`，源码 `apps/供应商采购比价助手.py`，测试 `tests/test_mainland_purchase_compare.py`，中文说明书 `docs/manuals/11-供应商采购比价助手-用户说明书.md`。采用 Decimal 计算含税到货单位成本，过期报价不参与推荐；支持供应商多报价、搜索、CSV 原子追加导入/导出、JSON 备份恢复和本地持久化。
- 已将新产品加入独立授权路径回归测试、冻结 EXE 自测矩阵、套餐和说明书索引；客户 ZIP 分片上限从 9 提升到 12 × 20 MiB，以覆盖新增 EXE 后的包体增长。
- 当前新产品分支：`feat/purchase-price-comparison-assistant`。只有 PR 的 Windows Actions、冻结 EXE 自测及客户套餐下载核验全部通过后，才可标记为可交付。
- 授权阻塞未改变：两份仓库公钥指纹不同，卖家私钥不在仓库（且不应上传）；真实卖家公钥匹配及真实 Windows 授权激活/重启测试仍待最终验收。


## 2026-11-04 PR #11 供应商采购比价助手：Windows 构建与客户包验收通过

- PR #11：[#Add offline supplier purchase price comparison assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/11)，分支 `feat/purchase-price-comparison-assistant`。
- Mainland Windows EXE run #186：[#41824361112](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41824361112)，PR head `fc0f40a871f388b24cf3b2871dfa2a77101fff7b`，结论 `success`。12/12 Windows build jobs 与客户套餐 job 全部 success。
- 12 个产品 pytest 结果：jobs 15、freelancer 17、inventory 20、finance 15、purchase-compare 25、PDF 15、file-organizer 18、image-tool 15、meetings 15、launcher 15、SOP 15、sales 19；所有冻结 EXE 均通过 `FROZEN_EXE_SELF_TEST_OK`，退出码 0。日志未发现失败、Traceback 或 `ModuleNotFoundError`。
- 新产品 purchase-compare job ID `126555587234`，`25 passed in 0.78s`；EXE `MainlandPurchaseCompare.exe` 构建成功，冻结 EXE 自测通过；单品 artifact `mainland-purchase-compare-windows` ID `13318034217`，29,520,205 bytes。
- 客户套餐 artifact `mainland-phase1-customer-package` ID `13317478725`，外层 ZIP 191,618,390 bytes，SHA256 `3f7816d588696f29da2669543d37b62baeeb5eae6a008b9ee9f1ae7c3781ed24`。已实际下载并解出内层客户 ZIP：191,564,121 bytes，SHA256 `3f5bd56739c9957b3c39f4fdf14d32ae46ef70b70567d879b3ce363886ce7c71`；外层、内层 `ZipFile.testzip() = None`。
- 内层 ZIP 共 29 个条目（27 个文件、2 个目录）：12 个 EXE、12 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明 TXT。新增文件 `MainlandPurchaseCompare.exe` 和 `11-供应商采购比价助手-用户说明书.md` 均存在。套餐说明时间戳 2026-11-04 19:54:00（中国标准时间）。
- manifest artifact `mainland-phase1-package-manifest` ID `13318790929` 已实际下载，声明 bytes `191564121`、SHA256 `3f5bd56739c9957b3c39f4fdf14d32ae46ef70b70567d879b3ce363886ce7c71`、parts `12`；与实际内层 ZIP 字节数和 SHA256 完全一致。
- 12 个分片 artifact 已上传：00 `13319215248`、01 `13317324002`、02 `13317473666`、03 `13317309033`、04 `13317684342`、05 `13317789292`、06 `13318511454`、07 `13317694413`、08 `13318815914`、09 `13317358968`、10 `13317784389`、11 `13317598466`。10、11 为补齐固定 12 段格式的空分片（仅 ZIP 封装开销），有效数据已包含在 00–09。
- **交付状态：** 供应商采购比价助手已通过 GitHub Windows 源码测试、PyInstaller 构建、冻结 EXE 非交互启动/退出码检查，以及客户套餐 ZIP/manifest 下载核验；代码与构建层面可交付。整个产品线仍标记“待最终验收”：真实卖家私钥指纹匹配、真实 Windows 授权签发/激活/重启测试尚未完成，不能称为正式授权销售版。


## 2026-11-04 PR #11 合并后 main 验收记录

- PR #11 已在 PR run #188 完成 12/12 Windows EXE 构建、12/12 产品回归测试、12/12 冻结 EXE 自测及客户套餐 job；PR run：[#41825269055](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41825269055)，结论 success。
- PR #11 已 squash 合并至 main，合并提交：`a8dc205e3f231e10b2545df80bb116e915613196`。合并后开放 PR 数为 0。
- run #188 客户包 artifact ID `13319735280` 已下载核验：外层 ZIP 191,622,642 bytes，SHA256 `84e2dea108ffb6c12bcdd257f2412fa45eea58962d2e31a53e98aa8d2190e8eb`；内层 ZIP 191,568,534 bytes，SHA256 `73c48b0a9d9a4ebecfe27ff349bcced679ce88a215c2939d619c094b262769dc`。外层和内层 CRC 均通过，内层 29 个条目（27 文件、2 目录），包含 12 个 EXE、12 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明；新增比价助手 EXE 和说明书均在包内。ZIP 时间戳 2026-11-04 20:01:16（中国标准时间）。
- run #188 manifest artifact ID `13319455772`，声明 bytes `191568534`、SHA256 `73c48b0a9d9a4ebecfe27ff349bcced679ce88a215c2939d619c094b262769dc`、parts `12`，与实际内层 ZIP 完全一致。
- run #188 的 12/12 Windows build jobs 和 package job 均 success；新产品测试 `25 passed`，冻结 EXE 自测退出码 0。
- 当前最新主线合并提交为 `a8dc205e3f231e10b2545df80bb116e915613196`。此文档更新将触发 main push 的独立构建；最终 main 客户包应以该 main push run 的 artifact 为准，而非 PR artifact。
- **授权最终验收仍未完成：** 两份仓库公钥指纹仍不同；卖家私钥不得上传。真实卖家公钥匹配和 Windows 授权激活/重启测试待用户本地公钥指纹确认。


## 2026-11-04 main 最新发布复核：Mainland Windows EXE run #190

- 本轮检查时 main 最新提交：`968b0e9377285b5e2782208147da8e66b4c03053`（提交信息：Record merged purchase comparison release and PR validation）。PR #10（小店库存盘点助手）与 PR #11（供应商采购比价助手）均已合并；当前 open PR 查询无未完成 PR。
- PR #11 合并产品提交：`a8dc205e3f231e10b2545df80bb116e915613196`；PR #10 产品提交：`ee9164a6c4bede161834d1d51a31f3015f48e2d9`。
- Mainland Windows EXE run #190：[#41826304168](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41826304168)，main commit `968b0e9377285b5e2782208147da8e66b4c03053`，结论 success。12/12 个 Windows build matrix jobs 与 Phase 1 customer delivery package job 全部 success。
- 供应商采购比价助手 job #126562100511：25 passed；PyInstaller EXE build success；冻结 EXE self-test 日志出现 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`；单品 artifact ID `13318549486`。
- 小店库存盘点助手 job #126562100330：20 passed；PyInstaller EXE build success；冻结 EXE self-test 日志出现 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`；单品 artifact ID `13319257929`。
- 总套餐打包 job #126562675814：success，创建 12 个 20 MiB 分片位及 SHA256 manifest。客户套餐 artifact ID `13319502172`（artifact 大小 191,620,629 bytes）；manifest artifact ID `13319791615`。
- 已实际下载 artifact `13319502172` 与 manifest `13319791615`。外层 artifact ZIP 完整，含内层客户 ZIP 和大陆版 README。内层 `Phase1-Mainland-Windows-Tools.zip`：191,566,548 bytes，SHA256 `1552614666657163397921944fe2168435674cedae1b1ca7507d182786a97ef7`；与 manifest 中字节数、SHA256 完全一致；`ZipFile.testzip() = None`。
- 内层客户 ZIP 共 29 个条目（27 个文件、2 个目录）：12 个 EXE、12 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明 TXT。套餐说明与 README 的文件时间戳为 2026-11-04 12:07 UTC（中国标准时间 20:07）；工作流于 12:08:19 UTC（20:08:19）完成。
- 分片 artifact 00–09 为有效数据分片；part-10 与 part-11 是空分片（artifact ZIP 各 196 bytes），拼接时不影响原文件，但后续应优化分片脚本，按实际 split 结果上传而不是固定上传空分片。
- 最近 100 条 Actions runs 中发现的非 success 项均为并发更新触发的 cancelled，另有 Mainland run #164 package job failure。#164 失败日志已复核：失败步骤为 chunk 数量限制（旧逻辑限制 7×20MiB），不是 EXE 构建；后续已扩容分片并在 #190 完成套餐构建。run #189 因新 push 的 concurrency cancel-in-progress 被取消，最终 run #190 成功。
- Autonomous Business Engine run #360：[#41826304325](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41826304325)，同一 main commit，build/deploy 两个 job 均 success；Pages artifact ID `13319018081`。

**当前交付判断：** 12 款 EXE 已在 GitHub Windows runner 上完成回归测试、PyInstaller 构建及非交互冻结 EXE 退出码自测；最新客户 ZIP 已实际下载、校验 CRC、条目数量及 manifest SHA256。它仍不是完成真实 Windows GUI 使用与卖家授权激活验收的正式销售版。卖家私钥不在仓库，`src/license.py` 内嵌公钥与 config 公钥指纹不同；不得猜测或更换密钥。必须由卖家在可信 Windows 电脑本地导出公钥 SHA256 指纹后比对，随后进行真实签发、设备绑定、到期日、签名、激活与重启测试。


## 第二阶段产品：报价单生成器（PR #12 已合并，Windows CI 通过，待终端授权验收）

- 分支：`feat/local-quotation-generator`；新增 `apps/报价单生成器.py`，授权产品 ID：`报价单生成器`。
- 功能：客户与报价信息管理、多行报价明细、数量×单价自动计算、税率与含税总计、中文 PDF 报价单、CSV 多明细分组导入/导出、本地 JSON 持久化、备份与恢复。
- PDF 使用 ReportLab 内置 STSong-Light 中文 CID 字体；依赖已加入 requirements。冻结 EXE 自测会实际生成 PDF，避免只验证导入模块；仅报价单 EXE 收集 ReportLab 子模块，避免给其他产品增加体积。
- CSV 导入遇到重复报价单号、缺字段、非法数量/日期或同一报价单元数据不一致时整批拒绝；备份恢复先验证格式和全部记录，再写入。
- 新增回归测试覆盖金额/税额、日期/数量验证、持久化、重复编号、CSV 多行分组与原子拒绝、备份恢复、报价单号生成及 PDF 生成。
- 已加入 13 款 Windows 构建矩阵、独立授权路径测试、客户套餐与中文说明书索引；分片改为 18 MiB 并在 manifest 记录实际分片数。PR #12 的 13/13 Windows job、报价单 25 项回归测试、源代码自测、冻结 EXE PDF 生成自测及套餐打包均通过；主线 run #206 再次通过。代码与构建层面已进入待终端验收状态。
- 本分支不修改任何生产公钥或卖家私钥。真实卖家密钥匹配和 Windows 授权激活仍待最终验收。


## 2026-11-04 PR #12 合并及 main run #206 客户包验收

- PR #12：[#12 Add offline Chinese quotation generator with PDF export](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/12)，已 squash 合并；合并提交：`9f2d98f29f4efec6abdd61e974b20f46ff71848d`。合并前 head：`12ed8fe6fc5aca9152013a9be74f021ff05d5d6e`。当前 open PR 查询为 0。
- PR #12 的最终 Mainland Windows EXE run #205：[#41831072576](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41831072576)，13/13 Windows build jobs 与 package job success；code scanning run #51 success。早期 run #203 曾因 packaging 回归测试仍断言旧的 `parts[@]` 条件而失败（13 个 job 都在测试阶段失败，24/25 或 15/16 passed）；已修正测试断言匹配 `parts_count` 后 run #205 全绿。run #204 是 push/PR 双触发竞争中的取消项，不代表最终失败。
- 报价单生成器 job #126578729258：25 passed；source self-test success；ReportLab 专用 PyInstaller build success；冻结 EXE self-test 生成中文 PDF 后在 30 秒内以退出码 0 结束；产品 artifact ID `13322133686`。PR 客户套餐 artifact ID `13321529563`，manifest artifact ID `13321704461`。PR 包已实际下载检查：13 个 EXE、13 份产品说明书、说明书索引、README 和套餐说明均存在，ZIP CRC 与 manifest SHA256 一致。
- 合并后 main 最新提交：`9f2d98f29f4efec6abdd61e974b20f46ff71848d`。Mainland Windows EXE run #206：[#41831887166](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41831887166)，13/13 Windows build jobs 与 customer package job 全部 success。报价单生成器 main job #126580865534：25 passed；冻结 EXE self-test 日志有 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`；main 单品 artifact ID `13322374488`。
- main 客户套餐 artifact `mainland-phase1-customer-package` ID：`13323183619`，大小 219,317,595 bytes；manifest artifact ID `13322093954`。已实际下载：外层 artifact ZIP CRC 完整，包含内层 ZIP 和 README；内层客户 ZIP 219,255,426 bytes，SHA256 `f63cf9cea9e80d594e7f765f2b3ac0d984a8ab3193b986fef7a90c92e209e1ab`，与 manifest 的 bytes、SHA256 完全一致；`ZipFile.testzip() = None`。
- 内层 ZIP 共 31 个条目（29 个文件、2 个目录）：13 个 EXE、13 份产品用户说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明 TXT；报价单生成器 EXE 与 `12-报价单生成器-用户说明书.md` 均已纳入。README/套餐说明文件时间戳：2026-11-04 12:46:18 UTC（中国标准时间 20:46:18）。
- manifest 声明 `parts=12`、`part_size=18MiB`；12 个分片 artifact 均为非空数据块，最后一块 11,635,735 bytes，其余每块 18,874,564 bytes。该版不再出现空分片。
- Autonomous Business Engine run #362：[#41831887218](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41831887218)，main commit 同上，build/deploy success；Pages artifact ID `13322828940`（48,833 bytes）。

**当前交付判断：** 13 款 Windows EXE 已通过 GitHub Windows runner 回归测试、PyInstaller 编译及冻结 EXE 非交互自测；报价单生成器还通过了真实 PDF 文件生成自测。最新 main 客户 ZIP 已下载并核验文件数量、CRC、manifest SHA256 和版本时间。仍需真实 Windows 用户环境检查 GUI 与实际业务流程；更关键的是卖家私钥尚未确认与 `src/license.py` 内嵌公钥匹配，真实签发/设备绑定/激活/重启验收未完成。**所有产品继续标记为待最终验收，不能宣称已完成正式授权销售。**


## 2026-11-05 本轮基线复核与第四阶段产品开发

- 本轮 main 最新提交检查：`cabab2e9a10ea84898be25557ec28526584c7dab`（记录 PR #12 合并与 main run #206 验收）；open PR 查询为 0。
- 本轮可读取的最近 main Mainland Windows EXE run #206：[#41831887166](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41831887166)。14 个 job（13 个产品构建任务 + customer package）全部 success；未发现失败 job，因此没有失败日志需要修复。报价单 job #126580865534 与财务 job #126580865127 日志均显示冻结 EXE self-test 成功；套餐 job #126581570284 成功上传分片。
- Autonomous Business Engine run #362：[#41831887218](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/41831887218)，build/deploy 均 success；build 执行 pytest、business_engine、product_factory、xianyu_factory 并成功上传 Pages artifact。
- 已实际下载 run #206 客户套餐 artifact `13323183619`（外层 ZIP 219,317,595 bytes，SHA256 `4caa80a04233a5bae130c3e54c97b1a8ae423daeb94773180d81e46f6ba4b660`）及 manifest artifact `13322093954`。外层 ZIP CRC 通过；内层客户 ZIP 219,255,426 bytes，SHA256 `f63cf9cea9e80d594e7f765f2b3ac0d984a8ab3193b986fef7a90c92e209e1ab`，与 manifest 声明字节数和 SHA256 完全一致，`ZipFile.testzip() = None`。
- 内层包共 31 个条目（29 文件、2 目录）：13 个 EXE、13 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明。套餐说明 ZIP 时间戳为 2026-11-04 20:46:18（中国标准时间）。这是 run #206 的真实下载验收结果，不代表其后 main docs commit 有新的 push run 已被本轮工具确认。
- 新增产品：`费用报销管理助手`，分支 `feat/expense-reimbursement-manager`。支持报销单号自动生成、日期/金额校验、费用分类、发票与付款状态、月份/类别/状态/关键词筛选、Decimal 精确汇总、CSV UTF-8 BOM 导入导出、JSON 备份恢复及本地持久化。
- CSV 导入采用严格表头、追加模式和整批校验；重复单号、非法日期/金额或无效状态会整批拒绝。写盘失败时回滚内存状态；新增回归测试覆盖数据重载、ID、金额四舍五入、状态规则、CSV 原子导入、备份恢复、筛选汇总和写盘失败回滚。
- 同步修复工具箱只显示最初 9 款工具的问题：现将 13 款业务 EXE 全部列入启动器，并加入启动器数量/唯一性自测。
- 新产品已加入授权产品 ID 路径测试、冻结 EXE 构建矩阵、中文说明书索引和套餐；客户包调整为 14 个 EXE，并把分片容量上限扩展到 15 × 18 MiB。
- 当前分支的 Windows Actions 与客户包下载验收尚未完成；此新产品不得标记为可交付。卖家私钥仍未匹配，真实 Windows 授权激活仍待最终验收。


## 2026-11-05 PR #13 费用报销管理助手：Windows 构建与套餐验收

- PR #13：[#13 Add offline expense reimbursement manager for Windows](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/13)，分支 `feat/expense-reimbursement-manager`。本轮继续在该 PR 中修复工具箱冻结版定位路径，并优化分片 artifact 上传。
- 费用报销管理助手功能：本地报销台账、自动编号、日期与 Decimal 金额校验、费用类别/发票/付款状态、月份/状态/类别/关键词筛选、精确汇总、CSV UTF-8 BOM 导入导出、JSON 备份恢复和原子写盘。数据位于 `%LOCALAPPDATA%\\MainlandBusinessTools\\reimbursements.json`。
- 费用报销产品回归测试 38 passed；冻结 EXE self-test 生成临时数据、CSV 与备份文件，并在 30 秒内以退出码 0 退出。
- 工具箱启动器修复：PyInstaller one-file 下 `__file__` 指向临时解包目录，原实现会到错误目录查找同套餐 EXE。现冻结模式改用 `Path(sys.executable).resolve().parent`，源码模式仍用源码目录；新增两种路径行为测试。工具箱回归测试 21 passed，冻结 EXE self-test 通过。工具箱中文说明书已更新为 13 款业务工具完整列表，并明确所有 EXE 应保持在同一目录。
- 分片 artifact 修复：PR #13 首次构建 run #225 虽成功，但旧脚本上传了两个 196-byte 空分片（part-13、part-14）。run #228 的新增回归测试先捕获到未删除的填充循环，四个矩阵任务因此在测试阶段失败；已移除填充循环并改为单个通配符 artifact，仅上传 split 实际生成的分片。
- 最终 PR Windows 构建 run #229：[#42024528968](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42024528968)，head `060cd733f17cd0cf05ee36b0cb8a9db8e8f10f8f`。14/14 Windows build matrix jobs 与 customer package job 全部 success；没有失败 job。费用报销测试 38 passed，工具箱测试 21 passed；两款冻结 EXE 均出现 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`。
- PR #13 客户套餐 artifact `mainland-phase1-customer-package` ID：`13413526110`，234,078,771 bytes，artifact SHA256 `4e59dda08ce48f13b4385d0bab200453975ba0077a2e1b78205c043c769e68f1`；manifest artifact ID `13413526119`。已实际下载两个 artifact 并检查外层 ZIP CRC。
- 内层客户 ZIP：234,012,455 bytes，SHA256 `00e847833c34a167a1e2fe057e1baad0e903fc1c343d2733d74dbb2266f9be39`，与 manifest 字节数和 SHA256 完全一致；`ZipFile.testzip() = None`。
- 内层 ZIP 共 33 个条目（31 个文件、2 个目录）：14 个 EXE（13 款业务工具 + 工具箱）、14 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明 TXT。新 EXE `MainlandExpenseReimbursement.exe` 和说明书 `13-费用报销管理助手-用户说明书.md` 均存在。README 明确写明无需 ChatGPT/VPN/外部 AI；套餐说明为 A 19.9 元、B 29.9 元、C 39.9 元建议价。
- 版本时间：内层 ZIP 所有文件时间戳为 2026-11-05 12:09:24 UTC（中国标准时间 20:09:24）。
- 分片 artifact `mainland-phase1-package-parts` ID：`13413710796`，已实际下载检查，外层 CRC 完整，恰有 13 个非空分片（00–12），前 12 块各 18,874,368 bytes，最后一块 7,520,039 bytes；无空分片。manifest 记录 `parts=13`。
- 费用报销 PR 的代码与 Windows runner 构建层面通过；PR 尚未合并，当前包是 PR 验证候选包，不是 main 正式发布包。真实 Windows GUI 业务验收、卖家私钥与客户端公钥匹配、真实签发/设备绑定/激活/重启测试仍待最终验收。没有修改或生成任何生产密钥。


## 2026-11-05 PR #13 最终回归 run #232 与候选包复核

- 为避免内部发布记录每次更新都重复执行 14 个 Windows EXE 构建，已从 Mainland Windows EXE 的 push/pull_request 路径过滤中移除 `docs/RELEASE_STATUS.md`；产品说明书、源码、测试和工作流仍会触发构建。新增回归测试验证此规则。
- run #231 曾因首次只移除一个触发路径而被新增测试正确拦截：14 个矩阵 job 在 pytest 阶段失败，原因是 push 路径过滤中仍残留 `docs/RELEASE_STATUS.md`。已从两个路径过滤块全部移除，未改动产品测试断言。
- 最终 Mainland Windows EXE run #232：[#42026125804](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42026125804)，head `b8d431f41043fc2eff1ad292cebc6467a498d71e`；14/14 Windows build job 与 customer package job 全部 success，无失败 job。
- run #232 客户套餐 artifact ID：`13413104087`，234,077,783 bytes，外层 artifact SHA256 `8614282d7d795a01453962b5be9a07f614dee388147787f8fbcc7267f90a2f90`；manifest artifact ID：`13413064505`；分片 artifact ID：`13413628121`。
- 已实际下载 run #232 的客户包、manifest 和分片 artifact。外层 ZIP CRC 全部通过；内层客户 ZIP 234,011,381 bytes，SHA256 `6f7cfbcbbaac135886d2210997d4f750adf0f302d5cb9054a832157aa51f8814`，与 manifest 中的 bytes、SHA256 完全一致，`ZipFile.testzip() = None`。
- 内层 ZIP 仍为 33 个条目（31 文件、2 目录）：14 个 EXE、14 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明。新费用报销 EXE、说明书和工具箱 13 款入口均存在；套餐建议价为 A 19.9 元、B 29.9 元、C 39.9 元。
- 分片 artifact 恰有 13 个非空文件，前 12 块各 18,874,368 bytes，最后一块 7,518,965 bytes；无空分片。manifest 记录 `parts=13`。
- 内层 ZIP 文件时间戳：2026-11-05 12:21:08 UTC（中国标准时间 20:21:08）。
- PR #13 的代码、回归测试、Windows 冻结 EXE 自测与客户套餐结构均已通过 PR run #232。此包是 PR 验证候选包，PR 合并后的 main push 构建仍需单独记录；不得把 PR artifact 误称为 main 最新 artifact。
- 最终终端验收仍未完成：未在真实用户 Windows 环境完成 GUI/业务流程测试，卖家私钥仍未与客户端内嵌公钥匹配确认，真实授权签发、设备绑定、激活和重启测试待用户本地公钥指纹比对。未更改、生成或索取任何生产私钥。

## 2026-11-05 PR #13 合并状态更正
- PR #13 已于 2026-11-05 12:24:07 UTC squash 合并：https://github.com/Ldc-12/Chatgpt-business-automatic/pull/13；main 合并提交：`128b3dde3b6ac76a0117c692d3bf38d038e862fb`。本轮复核 main 最新提交为该 SHA，open PR 查询为 0。
- PR run #232 已对合并前同一代码树完成 14/14 Windows 构建与客户套餐构建；真实下载验收的候选包 SHA256 为 `6f7cfbcbbaac135886d2210997d4f750adf0f302d5cb9054a832157aa51f8814`，artifact ID `13413104087`，manifest `13413064505`，分片 `13413628121`。
- **主线发布包状态：** PR 合并已完成，但本轮无法从当前可用的 Actions 记录接口确认 merge commit 对应的 main push Mainland Windows EXE run 与其 artifact；因此上述 run #232 包仍标记为“合并前 PR 验证包”，不能冒称为 merge commit 的 main 最新包。下一次复核应以 main push workflow 对应的 mainland-phase1-customer-package artifact 为准，并重新下载核验 ZIP/manifest。
- Autonomous Business Engine 最近可直接复核的记录仍为 run #362（build/deploy success，67 passed，Pages artifact `13322828940`）。merge commit 之后的 push/scheduled run 本轮未能确认，不虚构 run 编号或结果。
- 正式销售验收继续待真实 Windows GUI/业务流程、卖家私钥公钥指纹匹配，以及真实授权签发/设备绑定/激活/重启测试。


## 2026-11-05 main 正式套餐 run #234 下载验收

- 本轮检查 main 最新提交：`54ef3dd82e96e8a9706686003e478a988dec98dd`（发布状态文档更新）；当时 open PR 查询为 0。
- 与 main 当前产品代码树对应的 Mainland Windows EXE run #234：[#42026812901](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42026812901)，构建代码提交 `128b3dde3b6ac76a0117c692d3bf38d038e862fb`。14/14 产品矩阵 job 与 customer package job 全部 success；14 个 EXE 均通过各自回归测试、源码自测和冻结 EXE self-test，customer package job 成功，无失败 job。
- 最新 Autonomous Business Engine run #367：[#42026956213](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42026956213)，build/deploy 均 success；pytest、business_engine、product_factory、xianyu_factory 与 Pages 上传/部署步骤均成功。Pages artifact ID：`13414476929`。
- 已下载 run #234 的客户套餐 artifact ID `13414696728`（234,072,962 bytes，外层 SHA256 `a7526bbeb92d6c4e5222bfa2b0bb31ae7135a86ba8249afecd928739e4ed5e3e`）、manifest artifact ID `13414292652`、分片 artifact ID `13414806378`。三个外层 ZIP 的 CRC 均通过。
- 内层客户 ZIP：234,006,576 bytes，SHA256 `7ce567c8fbd0131fbdd67832ccb8ec6cb2fcb58c480ed4adff716bc044991555`，与 manifest 的 bytes/SHA256 完全一致，`ZipFile.testzip() = None`。共 33 个条目（31 文件、2 目录）：14 个 EXE、14 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明。所有内层文件时间戳为 2026-11-05 12:26:38 UTC（中国标准时间 20:26:38）。
- 分片 artifact 恰有 13 个非空分片（00–12），前 12 个各 18,874,368 bytes，最后一个 7,514,160 bytes；拼接后 SHA256 与内层 ZIP 一致。套餐建议价仍为 A 19.9 元、B 29.9 元、C 39.9 元。
- 这是 main push run #234 的正式主线构建包，不是 PR 候选包。main HEAD `54ef3dd...` 仅更新发布记录，没有产品源码变更；对应产品代码树已由 run #234 构建。

## 新增产品：售后维修工单管理助手（PR 开发中，待 Windows CI）

- 新增本地 Windows/Tkinter 产品：`apps/售后维修工单管理助手.py`，产品 ID `售后维修工单管理助手`，数据保存于 `%LOCALAPPDATA%\\MainlandBusinessTools\\repair_orders.json`。
- 功能：工单自动编号、客户/电话/设备/故障记录、待检测/待报价/维修中/待取件/已完成/已取消状态、预约取件与完工日期、预计费用与实收金额、月份/状态/关键词筛选、CSV UTF-8 BOM 导入导出、JSON 备份恢复。
- CSV 使用严格字段校验和追加模式；重复工单号或任一无效记录会整批拒绝。金额使用 Decimal 精确到分，写盘失败回滚内存状态；完成状态必须填写完工日期。
- 新增回归测试覆盖保存重载、自动编号、日期与金额校验、状态约束、重复 ID、编辑删除、CSV 往返/BOM/整批拒绝、备份恢复、筛选汇总和写盘失败回滚。
- 已加入授权产品路径测试、工具箱启动器、Windows 构建矩阵、客户套餐、中文说明书索引。预计套餐调整为 15 个 EXE（14 款业务工具 + 启动器），仍需实际构建核对分片容量。
- 当前分支：`feat/repair-work-order-manager`。PR Windows 构建、artifact 下载验收和真实 Windows GUI 测试尚未完成；不得标记为可交付。卖家私钥/内嵌公钥匹配及真实激活仍是独立待最终验收项。


## 2026-11-06 最新 main 套餐复核与第六阶段产品开发

### 已验证的 main 发布包（2026-11-05 构建）

- 本轮检查时 main 最新提交：`02ed7cf28199f1a1b160cb44e612cfc6f777c6a2`（Add offline repair work-order manager）；未完成 PR：0。
- Mainland Windows EXE run #248：[#42030635353](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42030635353)，head 为上述 main commit，整体 `success`。15/15 个产品构建 job 与 Phase 1 customer delivery package job 全部 success；产品测试、源码自测、PyInstaller 构建和冻结 EXE 自测均通过。维修工单 job #127255885217：`36 passed`，冻结 EXE 日志出现 `FROZEN_EXE_SELF_TEST_OK`；报价单生成器 job #127255885411：`30 passed`，冻结 EXE 自测退出码 0。
- 客户套餐 artifact：`mainland-phase1-customer-package`，ID `13415098998`，artifact 大小 248,828,480 bytes；创建时间 2026-11-05 12:53:04 UTC（北京时间 20:53:04）。已实际下载外层 artifact：SHA256 `6d9276746fa03752b34f4963412a365a83d6665c53e597c0f4fef9edde0838d2`，外层 CRC 检查通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：248,758,240 bytes，SHA256 `7ee643b172398502ea97e72e121bf94812512f1c0f4cc2c482d95e68f936f75d`；与 manifest artifact ID `13416680725` 的字节数和 SHA256 完全一致，manifest 声明 14 个分片。内层 `ZipFile.testzip() = None`。
- 内层 ZIP 共 35 个条目（33 个文件、2 个目录）：15 个 EXE、15 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明 TXT。README 声明 15 款 Windows EXE（14 款业务工具及工具箱启动器）；套餐说明 C 也是全部 14 款业务工具 + 工具箱启动器，与该 run 的 15 个 EXE 数量一致。下一次加入门店排班考勤助手的构建将更新为 16 款 EXE（15 款业务工具及工具箱启动器）。所有文件时间戳为 2026-11-05 12:52:42 UTC（北京时间 20:52:42）。
- 最新 Autonomous Business Engine scheduled run #372：[#42177016070](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42177016070)，build/deploy 均 success；测试 `112 passed`；Pages artifact ID `13483851199`，47,818 bytes。
- 近期失败 PR 检查 run #246（[#42029549866](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42029549866)）失败于过时的 workflow-trigger 字符串断言；run #231（[#42025824630](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42025824630)）失败于过时的分片脚本断言。两者均为 PR 头部测试配置断言，后续 main run #248 已通过完整构建与打包；没有把这些失败记录改写为成功。

### 新产品：门店排班考勤助手（PR #15 已合并，main run #251 验收通过）

- PR #15：`feat/store-scheduling-attendance-assistant`，已 squash 合并到 main；合并提交 `f7bb4e2f615fcd8616126971a391ee05fce9ae20`，父提交为 `02ed7cf28199f1a1b160cb44e612cfc6f777c6a2`。
- 新增源码：`apps/门店排班考勤助手.py`；产品授权 ID：`门店排班考勤助手`。
- 功能：员工每日排班登记、出勤/休息/请假/缺勤状态、跨午夜班次、休息分钟扣除后的工时统计、同员工同日重复检查、跨日班次冲突检测、关键词/月度/状态筛选。
- 支持 UTF-8 BOM CSV 追加导入/筛选结果导出，以及带版本标记的 JSON 备份/恢复；导入和恢复验证失败时保持原数据不变，磁盘写入失败时回滚内存状态。
- 数据本地保存到 `%LOCALAPPDATA%\\MainlandBusinessTools\\store_schedule.json`；不连接云端，不依赖 VPN、ChatGPT 或外部 AI。
- 已新增中文说明书、回归测试、独立授权路径测试，并集成工具箱启动器及 16 款 EXE 构建/客户套餐矩阵。PR run #250 与合并后的 main run #251 均已通过 16/16 Windows 构建 job 和客户套餐 job；main run #251 下载包验收见下方记录。
- 授权最终验收仍独立待办：两份仓库公钥指纹不同，卖家私钥不在仓库；不得上传私钥。需用户仅提供本地导出的公钥或 SHA256 指纹，之后再做真实 Windows 签发/激活/重启测试。


## 2026-11-06 PR #15 合并与 main run #251 正式发布验收

- PR #15（Add offline store scheduling and attendance assistant）已于 2026-11-06 squash 合并，merge commit：`f7bb4e2f615fcd8616126971a391ee05fce9ae20`。合并后 open PR 查询为 0。
- PR Mainland Windows EXE run #250：[#42214308900](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42214308900)，结论 `success`；16/16 Windows build jobs 与 package job 全部 success，17/17 check runs success。新产品 job #127880760934：`37 passed`，冻结 EXE 自测输出 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`；单品 artifact ID `13499463866`，已下载检查，包含 `MainlandStoreScheduleAssistant.exe` 和单品 ZIP，嵌套 ZIP 含 EXE 与 UTF-8 README，CRC 通过。
- PR run #249 曾失败于新产品测试中把 480 分钟休息误标为无效（实际 9 小时班次允许 480 分钟休息）；日志确认是测试数据错误，不是程序逻辑错误。已把测试改为 540 分钟（等于班次总时长）和 721 分钟（超过上限），run #250 随后通过。未掩盖 run #249 的失败记录。
- 合并后的 main Mainland Windows EXE run #251：[#42214811702](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42214811702)，head `f7bb4e2f615fcd8616126971a391ee05fce9ae20`，整体 `success`；16/16 产品构建 job 与 Phase 1 customer delivery package job 全部 success。门店排班考勤助手 main job #127882063062：`37 passed`，冻结 EXE 自测退出码 0；单品 artifact ID `13501320173`。
- main 客户套餐 artifact：`mainland-phase1-customer-package` ID `13500702853`，外层大小 263,583,620 bytes，外层 SHA256 `af144bceefdd0d95f82afddc6afed2c6ce901a299c44969c893001426657859a`。已实际下载，外层 CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：263,509,056 bytes，SHA256 `9c40d6377f2638459f4687e5793e1da47dcd049aa3e23af063eeccf31dad2aee`；manifest artifact ID `13500896334` 的 bytes、SHA256 完全一致，manifest 记录 14 个分片；分片 artifact ID `13501430214`。内层 `ZipFile.testzip() = None`。
- 内层 ZIP 共 37 个条目（35 个文件、2 个目录）：16 个 EXE、16 份产品说明书（15 款业务工具 + 工具箱）、1 份说明书索引、1 份大陆版 README、1 份套餐说明 TXT。新产品 EXE、说明书、授权文件名示例和工具箱入口均已存在；套餐 C 为全部 15 款业务工具 + 工具箱启动器。内层文件时间戳为 2026-11-06 12:05:28 UTC（北京时间 20:05:28）。
- 最新 Autonomous Business Engine main run #373：[#42214811677](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42214811677)，build/deploy 均 success；完整测试 `129 passed`；Pages artifact ID `13499049754`，47,764 bytes。
- **交付状态：** 门店排班考勤助手已完成代码、回归测试、PyInstaller EXE、冻结 EXE 非交互自测、PR 构建、main 构建及客户套餐下载/manifest 核验；代码和 CI 构建层面可交付。整个产品线仍标记“待最终验收”：卖家真实私钥与客户端公钥匹配、真实 Windows 设备签发/激活/重启、真实 GUI 业务流程测试尚未完成；不得宣称已完成正式授权销售验收。


## 2026-11-07 PR #16 合并、17 款 EXE 主线构建与客户包核验

### 合同台账与到期提醒助手

- PR #16（[Add offline contract ledger and expiry reminder assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/16)）已 squash 合并；merge commit：`ffb6fb33ae0e89116aaf57ec650742f39fe7b16e`。合并后 open PR 查询为 0。
- 新增源码：`apps/合同台账与到期提醒助手.py`；产品授权 ID：`合同台账与到期提醒助手`；数据保存在 `%LOCALAPPDATA%\\MainlandBusinessTools\\contracts.json`。
- 主要功能：合同编号/名称、甲乙方、签订/生效/到期日期、金额、负责人、联系方式、状态、提前续约天数；到期/逾期状态、搜索筛选、待提醒筛选；UTF-8 BOM CSV 追加导入和筛选导出；版本化 JSON 备份与恢复。
- 本轮代码加固：恢复前严格校验 JSON 根对象、整数版本号（拒绝布尔值）、contracts 数组和每条记录对象；损坏 JSON、缺少列表、错误类型或非法行均拒绝恢复，保留原内存和磁盘数据。新增回归测试覆盖这些异常输入。
- PR Mainland Windows EXE run #252（[#42334422717](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42334422717)）曾失败：17 个 Windows 产品矩阵 job 的共同原因是 `tests/test_mainland_packaging.py` 仍断言旧的 16 EXE/15 业务工具数量；合同台账加入后实际应为 17 EXE/16 业务工具。日志显示每个产品的构建步骤在测试阶段即停止，未生成 PR 客户包。该失败没有被隐藏。
- 修复包括更新套餐数量断言、把合同台账加入冻结 EXE 入口回归清单、更新启动器 EXE 列表断言和工具箱中文说明书（16 款业务工具）。PR Mainland Windows EXE run #255（[#42367823147](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42367823147)）最终 18/18 checks success；17 个产品/启动器构建 job + 1 个客户套餐 job 全部成功。合同台账 job：30 passed，冻结 EXE 自测退出码 0；启动器 job：26 passed，冻结 EXE 自测退出码 0。
- PR 候选包 artifact ID `13572023880` 已下载核验：外层 278,345,652 bytes，SHA256 `30a8a7d399a65701121fa6165349ed363c4673ca2b513e038ac30be249853a8f`；内层 ZIP 278,267,126 bytes，SHA256 `40ecab061a92c26ff620a1e168145769116cf092cb3c0a27e5949bde25c5fbe7`；manifest artifact ID `13571864538` 的 bytes/SHA256 完全匹配，parts artifact ID `13572038893`。外层与内层 CRC 均通过。候选包有 17 EXE、17 份产品说明书、1 份说明书索引、README 和套餐说明。

### 合并后的 main 正式构建与客户套餐

- main 发布代码提交：`ffb6fb33ae0e89116aaf57ec650742f39fe7b16e`（PR #16 merge commit）；其后 main 提交均为发布状态文档记录，不改变产品代码；未完成 PR：0。
- Mainland Windows EXE main run #256（[#42368069913](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42368069913)）：整体 success，18/18 jobs 成功（17 个产品/启动器构建 + 客户套餐 job）。合同台账 main job #128390264509：30 passed，冻结 EXE 自测输出 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`；启动器 job #128390264486：26 passed，冻结 EXE 自测退出码 0。
- main 客户套餐 artifact `mainland-phase1-customer-package` ID `13572059403`，外层 278,350,620 bytes，SHA256 `62abdb8d6992101546eead1f3d549d9a26c5f3e4089f0a5086296e6c1ca5ae53`；已实际下载，外层 ZIP CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：278,271,976 bytes，SHA256 `95f5e61a4057b873bc44de559d39cbb0bcfb2d3161bfbc31bb0e2bb4889b5784`；manifest artifact ID `13572154354` 中的 bytes/SHA256 完全匹配；分片 artifact ID `13572159266`，manifest 记录 15 个 18 MiB 分片。内层 `ZipFile.testzip() = None`。
- 内层 ZIP 共 39 个条目（37 个文件、2 个目录）：17 个 EXE（16 款业务工具 + 工具箱启动器）、17 份产品说明书（16 款业务工具 + 工具箱）、1 份说明书索引、1 份大陆版 README、1 份套餐说明 TXT。README 数量、套餐 C 产品数量与 EXE 实数一致；套餐 C 是全部 16 款业务工具 + 启动器。包内文件时间戳为 2026-11-07 11:26:14 UTC（北京时间 19:26:14）。
- 合同台账单品 artifact ID `13572935092` 已下载核验：外层 29,519,664 bytes，SHA256 `e00c33effa9d20538a78a9a23e60cd3e9be676124996b333c9a6bb6a24a1085d`；外层和嵌套 ZIP CRC 均通过；嵌套 ZIP 含 `MainlandContractLedgerAssistant.exe` 与 UTF-8 `README-mainland.txt`。
- 合并代码后的 Autonomous Business Engine main run #377（[#42368069900](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42368069900)）：build/deploy 均 success，测试 `138 passed`；Pages artifact ID `13572204036`，47,771 bytes。
- 本发布状态文档提交后的最新 Autonomous Business Engine main run #378（[#42368331248](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42368331248)）：build/deploy 均 success，测试 `138 passed`；Pages artifact ID `13572498649`，47,764 bytes。该次为文档变更触发，不改变 Mainland Windows EXE #256 的客户包内容。
- 最新通用 Windows EXE Build main run #115（[#42368069937](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42368069937)）success。

### 最终验收阻塞

- 仓库内嵌公钥指纹与配置公钥指纹仍不同：`src/license.py` 为 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` 为 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。
- 卖家私钥不在仓库；未猜测、替换或新造私钥，也未要求上传私钥。代码/CI 和冻结 EXE 非交互自测通过，不等于真实授权激活通过。
- **交付状态：** 合同台账与到期提醒助手已完成代码、回归测试、Windows EXE 构建、冻结 EXE 非交互自测、PR/main 构建及主线客户套餐下载与 manifest 核验；17 款 EXE 主线包在构建层面可交付。整个产品线仍为“待最终验收”：真实 Windows GUI 操作、卖家公钥匹配、签发/激活/重启测试未完成，不得宣称已经完成正式授权销售验收。


## 2026-11-08 PR #17 合同履约工作流与风险规则增强

### 产品增强与验证
- PR #17（[Add contract fulfillment milestones and offline risk rules](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/17)）已于 2026-11-08 squash 合并；main 合并提交：\`8f0415ce670d3dcd2c83a2e917b6716d4f41e1c6\`。
- 在现有“合同台账与到期提醒助手”上增加离线履约节点：付款、收款、交付、验收、保证金、续约和其他事项；节点支持新增/编辑/完成/删除、计划金额与日期、严格 CSV 导入导出。
- 新增本地确定性风险规则：执行中合同过期、待办节点逾期/7 日内到期、履约节点日期超出合同期限、合同主体缺失、付款/收款计划合计超过合同金额、缺少履约计划和孤立节点。结果显示规则编号、风险等级与建议动作，不构成法律意见。
- 新增合同与节点操作日志、待付款/待收款和已完成金额汇总；新版 v2 备份包含合同、节点和日志，恢复前校验结构、版本、重复编号和合同关联，并保留旧版 v1 合同备份兼容恢复。
- 数据继续保存在本地：合同主表 \`%LOCALAPPDATA%\\MainlandBusinessTools\\contracts.json\`；履约节点和日志 \`%LOCALAPPDATA%\\MainlandBusinessTools\\contract_workflow.json\`。不调用 VPN、ChatGPT、外部 AI、云端或外部 API。
- 中文说明书已同步更新，明确风险规则、CSV 字段、旧备份迁移行为及不读取 PDF/Word、不提供法律意见等边界。

### PR Windows 验证
- PR Mainland Windows EXE run #258：[#42440171201](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42440171201)，head \`8c05b6fced63f249e163586dfb37453254d610a1\`，18/18 jobs success（17 个产品/启动器构建 + customer package）。
- 合同台账 job #128607505911：\`36 passed\`；PyInstaller 标准 EXE 构建成功；冻结 EXE 自测输出 \`FROZEN_EXE_SELF_TEST_OK: process exited with code 0.\`。
- PR 客户包 artifact ID \`13601412144\` 已下载核验；内层 ZIP 17 个 EXE、17 份产品说明书、说明书索引、README 与套餐说明；内层 CRC 通过，manifest 与 15 个分片拼接 SHA256 一致。
- 首次 PR run #257（[#42440069079](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42440069079)）曾因新测试未导出 workflow 常量、风险规则编号使用中文而失败（2 failed / 34 passed）；已修正并在 run #258 复验通过。该失败记录保留，未改写为成功。

### 合并后 main 正式构建与客户包
- main Mainland Windows EXE run #259：[#42440410231](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42440410231)，head \`8f0415ce670d3dcd2c83a2e917b6716d4f41e1c6\`，整体 success；18/18 jobs 全部 success（17 个产品/启动器 + Phase 1 customer delivery package）。
- main 合同台账 job #128608232978：\`36 passed\`；冻结 EXE 自测退出码 0；单品 artifact ID \`13600599066\`。
- main 客户包 artifact \`mainland-phase1-customer-package\` ID \`13601262927\`，278,393,605 bytes；外层 SHA256：\`74329d626f81429374f24b66ecc026dde5ca91f5522af77e07eb88c63ed5ea63\`。已实际下载，外层 ZIP CRC 检查通过。
- 内层 \`Phase1-Mainland-Windows-Tools.zip\`：278,314,876 bytes；SHA256：\`9ae659441a1d63fa0da016f9e0e8db21c1db203a17611f8be77ffa0007797427\`。manifest artifact ID \`13601642030\` 中 bytes/SHA256 完全匹配；parts artifact ID \`13601587362\` 含 15 个分片（14 个 18 MiB，末片 14,073,724 bytes），拼接后 bytes/SHA256 与内层 ZIP 完全一致。外层、manifest、parts、内层 ZIP CRC 均通过。
- 内层 ZIP 共 39 个条目（37 个文件、2 个目录）：17 个 EXE（16 款业务工具 + 工具箱启动器）、17 份说明书（16 款业务工具 + 工具箱）、1 份说明书索引、1 份大陆版 README、1 份套餐说明 TXT。套餐 A/B/C 描述与既有 17 EXE 数量一致；套餐 C 为 16 款业务工具 + 启动器。内层文件时间戳为 2026-11-08 02:55:24 UTC（北京时间 10:55:24）。
- main Autonomous Business Engine run #383：[#42440410278](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42440410278)，build/deploy 均 success；\`144 passed\`；GitHub Pages artifact ID \`13601382380\`（47,789 bytes）。
### 最终销售验收仍未完成
- 以上证明 PR 与 main 的代码测试、Windows PyInstaller 构建、冻结 EXE 非交互自测、17-EXE 客户包下载和 CRC/SHA256/manifest 核验通过；**不等于真实用户 Windows GUI 业务流程验收，也不等于授权激活验收**。
- \`src/license.py\` 内嵌公钥与 \`config/mainland_license_public_key.pem\` 仍存在指纹不匹配。卖家私钥不在仓库；未请求、上传、生成、猜测或替换任何私钥。
- 上架前仍须在真实 Windows 环境完成 GUI 业务流程测试，并由卖家在可信 Windows 电脑本地导出公钥或 SHA256 指纹（只提供公钥/指纹，绝不提供私钥）以核对客户端公钥；匹配后再进行真实签发、设备激活、关闭重启和再次验证。最终状态继续标记为“待最终验收”，不得宣称已可正式上架。


## 2026-11-08 PR #18 合同履约操作日志回滚修复

### 代码修复
- PR #18（[Preserve contract workflow audit history on failed writes](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/18)）已 squash 合并。
- main 合并提交：`c4fa4a6b05c43e29cda0e47bf8e1a8ef19843fe4`。
- 修复 `WorkflowStore.add/update/delete` 的失败回滚：当操作日志达到 5,000 条上限时，新增操作会先裁剪最早日志；如果随后磁盘写入失败，旧实现只删除新日志，无法恢复被裁剪的历史记录。现在在写入前快照完整日志，失败时恢复完整快照。
- 新增回归测试覆盖 add/update/delete 三种操作在 5,000 条日志上限时模拟磁盘写入失败的回滚行为。
- 未修改授权公钥、授权签名逻辑或卖家密钥。

### PR Windows 构建与修复记录
- PR run #260（[42478139913](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42478139913)）首次运行时合同台账 job 失败：测试夹具误引用应用模块未导出的 `normalize_milestone`，日志为 `AttributeError: module 'contract_ledger' has no attribute 'normalize_milestone'`。已修正测试夹具；未掩盖该失败。
- PR run #261（[42478243727](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42478243727)）最终 18/18 jobs success。
- 合同台账 job #128724369927：`37 passed in 0.76s`；PyInstaller one-file Windows EXE 构建成功；冻结 EXE 自测输出 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`。
- PR #18 最终 head：`c1ce7f02bf7c50032c59312bd61a5fb74d7e3866`。合并后 main 的 `src/contract_workflow.py` 与 `tests/test_mainland_contract_ledger.py` blob SHA 分别与 PR head 完全相同，确认打包源文件内容与合并后的 main 一致。

### 最新候选客户包核验（PR #18 run #261）
- artifact：`mainland-phase1-customer-package`，ID `13616781099`，278,395,126 bytes；SHA256：`48fac5e0afecd63b799986dcdfe4c0febeacefec07badfdfbe8b35932d8343dc`。
- 内层客户 ZIP：278,316,564 bytes；SHA256：`14fdfb837bc32892bd7983796fce1f3a8575779ad99ea8fa90671fbf6d495bb3`。
- manifest artifact ID `13615929917`：bytes 与 SHA256 与内层 ZIP 完全一致；外层 ZIP、内层 ZIP、manifest ZIP 的 CRC 检查均通过。
- 内层 ZIP 共 39 个条目（37 个文件、2 个目录）：17 个 EXE、17 份产品用户说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明。
- 套餐说明：A 电脑文件处理三件套建议 19.9 元；B 办公效率工具箱建议 29.9 元；C 全能工作效率工具箱建议 39.9 元（16 款业务工具 + 启动器）。建议价格不是平台成交保证，实际售价需根据上架表现调整。
- 包内文件时间戳：2026-11-08 12:02:36 UTC。该包由 PR run #261 生成；其源代码文件已确认与合并后的 main 相同。合并后的 main push 工作流结果尚未通过当前 GitHub 连接器独立读取，故不把 PR run 冒充 main push run。

### 工作流与授权状态
- 最近可完整核验的 Autonomous Business Engine main run 仍为 #383（[42440410278](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42440410278)）：build/deploy success，144 passed，Pages artifact ID `13601382380`（47,789 bytes）。PR #18 合并后的 main push ABE run 尚未独立读取。
- 授权公钥仍待卖家提供本地导出的公钥或 SHA256 指纹进行匹配；不要求、也不接收卖家私钥。真实 Windows GUI、签发、激活、重启验收仍未完成，产品线状态继续为“待最终验收”。


## 2026-11-09 PR #19 装修工程签证与进度款管理助手已合并（候选包通过，主线包待独立核验）

### 产品与数据完整性增强
- PR #19（[Add offline construction variation and progress-payment assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/19)）已于 2026-11-09 squash 合并；main 合并提交：`9774c457786f3f01e4ae9cde9630ed8d49198cf5`。
- 新增 `apps/装修工程签证与进度款管理助手.py`，产品授权 ID：`装修工程签证与进度款管理助手`；业务数据保存在 `%LOCALAPPDATA%\\MainlandBusinessTools\\construction_settlement.json`。
- 产品覆盖项目合同、增项/减项/工期签证、数量/面积/体积/固定金额计算、证据文件路径与 SHA256、进度款/质保金计算、风险规则和操作日志；不依赖 VPN、ChatGPT、外部 AI、云端或外部 API。
- 支持三类 CSV 严格导入/导出、全量 JSON 备份恢复、项目/签证/进度款关联校验和失败写入回滚。规则结果只作业务核对提示，不是法律意见、造价鉴定或审计结论。
- 本轮追加完整性校验：CSV/备份中的签证金额必须与计量规则重新计算结果一致；篡改金额会整批拒绝或拒绝恢复，不覆盖原数据。新增回归测试覆盖 CSV 与备份两条路径。

### PR Windows 构建与候选客户包核验
- PR 最终 Mainland Windows EXE run #266：[#42552887063](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42552887063)，最终 head `59fab873e5267415e3004eb2e083abda741230d3`；19/19 jobs success（18 个产品/启动器构建 + customer package）。
- 装修工程签证与进度款管理助手 job #128952142038：`35 passed in 0.61s`；源码 self-test 输出 `SELF_TEST_OK`；PyInstaller EXE 构建成功；冻结 EXE 自测输出 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`。
- PR 候选客户包 artifact `mainland-phase1-customer-package` ID `13645654774`，外层 ZIP 293,192,633 bytes，SHA256 `498046f1e6c59714027d41dbd530a76a4618f42f8e9f8d62b9a5e8ba4128a38a`；已实际下载，外层 CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：293,109,846 bytes，SHA256 `1a821aeb886e831bb51eaf296458dbe8421aaaffe541ec212427ab9e33dcf527`；manifest artifact ID `13646177712` 与内层 bytes/SHA256 完全匹配；parts artifact ID `13646172709`，16 个分片重组后的 bytes/SHA256 与内层 ZIP 完全匹配。外层、内层、manifest、parts ZIP CRC 均通过。
- 内层 ZIP 共 41 个条目（39 个文件、2 个目录）：18 个 EXE（17 款业务工具 + 启动器）、18 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明。套餐 C 写明全部 17 款业务工具 + 启动器；README 声明 18 款 EXE，数量一致。包内文件时间戳为 2026-11-09 02:49:18 UTC。
- **该包是 PR run #266 的候选包，不是 main push 发布包；不得冒充主线正式发布包。**

### Main / Autonomous Business Engine 检查边界
- PR #19 产品合并提交为 `9774c457786f3f01e4ae9cde9630ed8d49198cf5`；随后 PR #20 产品合并提交为 `1d5b6ab5d98f8df752cb2754d4f319f9f3b6c4a3`。本次检查开始时 main HEAD 为 `1d5b6ab5d98f8df752cb2754d4f319f9f3b6c4a3`，open PR 查询为 0。
- 最近可实际下载核验的 main 客户包仍是 Mainland Windows EXE run #259（[#42440410231](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42440410231)），artifact ID `13601262927`；该包只有 17 个 EXE，早于 PR #18 的合同履约日志回滚修复及 PR #19、PR #20 两款新产品，因此已过时，不作为当前交付包。
- 最近有完整 job/artifact 记录可复核的 Autonomous Business Engine main run #383（[#42440410278](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42440410278)）：build/deploy success，`144 passed`；本次 fetch_workflow_run_artifacts 返回空列表，没有可下载的 workflow artifact。日志中业务引擎数据源出现一次 HTTP 502 fallback，但后续步骤、构建和部署均成功。
- 当前 GitHub 连接器可读取 PR-triggered workflow runs、job logs 和 artifacts，但没有列出 repository 最新 workflow runs 的动作；对 merge commit `9774c457...` 和 `1d5b6ab5...` 的 fetch_commit_workflow_runs 与 combined status 均未返回 main push run。因此本记录不猜测 main run 编号，也不把 PR #266 冒充 main run。需要取得并核验 PR #19 合并后最新 main Windows run 的实际 artifact 后，才能更新“主线客户包已验收”。

### 最终销售验收仍未完成
- `src/license.py` 内嵌公钥 SHA256 仍为 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` SHA256 仍为 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，两者不匹配。
- 不请求、上传、创建、猜测或替换卖家私钥。真实 Windows GUI 业务流程、卖家公钥匹配、真实签发/激活/关闭重启后再次验证均未完成。
- 所有产品继续标记为“待最终验收”；PR 构建通过不等于真实 Windows 用户验收或授权销售验收。

## 2026-11-09 PR #20 物业租金与押金管理助手已合并（PR 候选包通过核验，主线包待独立核验）

### 产品能力与差异化规则
- PR #20（https://github.com/Ldc-12/Chatgpt-business-automatic/pull/20）已于 2026-11-09 squash 合并；产品代码合并提交：1d5b6ab5d98f8df752cb2754d4f319f9f3b6c4a3。
- 新增 apps/物业租金与押金管理助手.py，授权产品 ID：物业租金与押金管理助手；本地数据：%LOCALAPPDATA%\MainlandBusinessTools\rental_ledger.json。
- 租约自动生成月度租金账单；首月/末月按实际占用天数、自然月天数及 Decimal 半入规则折算；缴租日限定 1–28 日，账单编号与租约/账期绑定。
- 收款逐笔关联账单，允许部分收款并阻止累计收款超过应收；押金收取、扣除、退还形成流水，按日期验证历史余额，禁止余额变负。
- 风险规则覆盖逾期/7 日内到期租金、租约 30 日内到期、有效租约已过期、押金不足和退租后押金未结算。生成账单后锁定租约计费条款，避免后续编辑改写历史应收。
- 支持本地 JSON 持久化、四类 CSV 严格导入/导出、全量备份/恢复、原子写入和操作审计；不依赖 VPN、ChatGPT、外部 AI、云端、银行 API 或外部 API。没有自动催缴、滞纳金、租金递增或水电分摊功能，详见说明书。

### PR Windows 构建与候选客户包核验
- PR #20 最终 Mainland Windows EXE run #270：https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42553818450，最终 head ae1cc496508a08640d144f0df5420109ae3967e2；20/20 jobs success（19 个产品/启动器构建 + 1 个客户包任务）。
- 租金押金产品 job #128955034389：44 passed in 0.47s；源码 self-test 成功；PyInstaller EXE 构建成功；冻结 EXE 自测输出 FROZEN_EXE_SELF_TEST_OK: process exited with code 0.
- 首次 PR run #269 的日志显示 3 项测试失败（部分收款测试日期跨过缴租日、租金字段测试 fixture 未使用真实字段名、套餐计数断言仍为 17）；已逐项修正并由 run #270 全量重跑通过。#269 的失败日志已检查。
- PR 候选客户包 artifact mainland-phase1-customer-package ID 13646612125，外层 ZIP 307,996,303 bytes，SHA256 65b8b11ad963fb084ddee81db16002398fc1b0d7d459c0c586986375be11cad2；已实际下载，外层 CRC 通过。
- 内层 Phase1-Mainland-Windows-Tools.zip：307,909,257 bytes，SHA256 622fac16b42934d54a4f29374f4fb8aa9623a3487d4d598ebc552115cb770834；manifest artifact ID 13646612132 声明 bytes 307909257、parts 17、SHA256 与内层完全匹配；parts artifact ID 13646662063 的 17 个分片按序重组后，bytes/SHA256 与内层 ZIP 完全一致。外层、内层、manifest、parts ZIP CRC 均通过。
- 内层 ZIP 共 43 个条目（41 个文件、2 个目录）：19 个 EXE（18 款业务工具 + 启动器）、19 份产品说明书（18 款业务工具 + 启动器）、1 份说明书索引、1 份大陆版 README、1 份套餐说明。README 写明 19 款 EXE，套餐 C 写明全部 18 款业务工具 + 启动器；包内时间戳为 2026-11-09 03:00:22 UTC。
- 该包是 PR run #270 的候选包，不是 main push 发布包；不得冒充主线正式发布包。

### 当前主线发布状态
- PR #20 已合并；open PR 查询为 0。PR #20 merge commit 1d5b6ab5... 的 fetch_commit_workflow_runs 与 combined status 没有返回 main push run。
- 最近仍能实际下载核验的 main 客户包是 run #259 / artifact ID 13601262927，只有 17 个 EXE，早于 PR #18、#19、#20，不能作为当前交付包。PR #270 候选包虽已完整验包，但不替代 main push 包。
- 现有 GitHub 连接器未提供 repository 最新 workflow run 列表动作，不能据此确认 PR #20 合并后最新 main Windows EXE 和 Autonomous Business Engine run 编号；不猜测 run ID、不将 PR artifact 说成 main artifact。取得 main push 最新 run 与 artifact 并完成同样的下载、CRC、manifest/parts SHA256 核验后，才可更新主线包验收状态。

## 2026-11-09 当前主线复核与租约对账单导出改进

### 仓库与工作流复核
- 本轮开始时 main HEAD：`93b4f003abfcdae0dc9c29ffe9926b7ce49522f5`（记录 PR #20 租金押金产品合并与候选包核验）；open PR 查询为 0。
- PR #19 装修工程签证与进度款管理助手已合并，merge commit：`9774c457786f3f01e4ae9cde9630ed8d49198cf5`；PR #20 物业租金与押金管理助手已合并，merge commit：`1d5b6ab5d98f8df752cb2754d4f319f9f3b6c4a3`。
- 当前可读取的最新 Mainland Windows EXE workflow run 为 PR #20 run #270（[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42553818450)，head `ae1cc496508a08640d144f0df5420109ae3967e2`），20/20 jobs success（19 个产品/启动器矩阵任务 + 1 个客户套餐任务）。租金押金 job #128955034389 的回归测试、源码自测、PyInstaller 构建、冻结 EXE 30 秒内退出码 0 均成功；package job #128955378260 成功上传客户包、manifest 和 17 个分片。
- PR #20 的客户包 artifact `mainland-phase1-customer-package` ID `13646612125` 已于本轮重新下载。外层 ZIP 307,996,303 bytes，SHA256 `65b8b11ad963fb084ddee81db16002398fc1b0d7d459c0c586986375be11cad2`；内层 `Phase1-Mainland-Windows-Tools.zip` 307,909,257 bytes，SHA256 `622fac16b42934d54a4f29374f4fb8aa9623a3487d4d598ebc552115cb770834`。外层和内层 CRC 均通过。
- 内层 ZIP 共 43 个条目：19 个 EXE（18 款业务工具 + 工具箱启动器）、19 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明。说明书目录有 20 个 Markdown 文件，其中 19 份产品说明书 + 1 份索引。
- **发现套餐说明缺项：**套餐 C 的数量写为 18 款业务工具，但括号列表漏列“物业租金与押金管理助手”。README 和 EXE 数量正确；该缺项已在本轮独立 PR 分支修复，并加入打包回归断言。修复通过 Windows CI 后才可纳入新客户包。
- 本轮开始时 main 已包含 PR #19、#20 产品代码，但 GitHub connector 未提供 repository 最新 push/scheduled workflow runs 列表动作；对 main HEAD 的 commit workflow runs 与 combined status 也未返回 main push run。因此不能确认 PR #20 合并后最新 main push 的 Mainland Windows EXE 或当前最新 ABE scheduled run，不能把 PR #270 候选包冒充 main push 包。

### Autonomous Business Engine 最近可完整复核记录
- 最近可完整读取 job 与日志的 main run #383（[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42440410278)）：build 与 deploy 两个 job 均 success；build 运行全仓 pytest（发布记录记载 144 passed），生成业务目录并上传 Pages artifact。
- build 日志确认上传 `github-pages` artifact ID `13601382380`，47,789 bytes；deploy 日志确认 Pages deployment success。当前 artifact 列表接口返回空数组，故以 job 日志中的上传记录为证。
- #383 运行于 2026-11-08，不能证明它是 2026-11-09 当日最新 scheduled run；由于缺少 run-list 接口，本轮不猜测更新的 run ID。

### 本轮研发 PR：租约对账单导出
- 新增租约级 CSV 对账单：按日期汇总该租约已生成的租金账单、逐笔收款、押金收取/扣除/退还流水及逐笔押金余额，并在文件末尾附租金应收、已收、未收和当前押金余额汇总。
- 对账单只统计已生成账单，不将尚未生成月份虚构为应收；使用 UTF-8 BOM 与原子写入，导出失败保留旧文件。
- 增加应用按钮、中文说明书、租约范围/金额/押金流水/CSV BOM/原子失败回归测试。
- 修复套餐 C 文案漏列租金押金助手的问题，并增加 packaging regression assertion。
- PR #21（[Add lease-scoped rental statement export and fix package catalog](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/21)）已 squash 合并；PR head `6550bb290e1e465b6732fc2b07be74a79a1b798a`，main merge commit `166bd2d8da4372e944c7e9518bc7c958f37b8965`。合并后 open PR 查询为 0。
- PR Windows run #275（[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42609099272)）20/20 jobs success（19 个产品/启动器矩阵 + 1 个客户套餐）；无失败 job。租金押金 job `129132703344`：48 passed，源码 self-test success，标准 PyInstaller EXE 构建 success，冻结 EXE self-test 明确退出码 0；客户包 job `129133339186` success。
- run #275 客户包 artifact `mainland-phase1-customer-package` ID `13669491905`，308,001,414 bytes，外层 SHA256 `4b4431f7f0e04b55138c11647cde1cc647ca4314885f95f421f5eddafdf23b2e`。内层 ZIP 307,914,586 bytes，SHA256 `3890e30c79ec408ebb5b9b8462b4cde84a2455dad39a711a71a551fd946362d2`；外层、内层 CRC 均通过。
- 内层 ZIP 43 个条目：19 个 EXE（18 款业务工具 + 工具箱启动器）、19 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明。说明书目录共 20 个 Markdown（19 份产品说明书 + 1 份索引）。套餐 C 说明已列出“物业租金与押金管理助手”；大陆版 README 也列出其独立授权文件名。包内文件时间戳：2026-11-09 11:28:40 UTC。
- Manifest artifact ID `13669556680`；分片 artifact ID `13670290103`，共 17 个分片。下载后按顺序重组的 307,914,586 bytes 与内层 ZIP 字节完全一致，SHA256 与 manifest 一致；manifest 声明的 bytes、sha256、parts 数量全部吻合。
- 该客户包由 PR #21 run #275 构建；合并后已比对产品源码、测试、GUI、说明书、打包工作流与 packaging test 的 Git blob SHA，均与构建分支相同，因此候选包内容与已合并代码一致。但当前 GitHub connector 未返回 main push run 列表；不能把 PR artifact 标称为 main-push artifact，也不能确认合并后的 main push 是否已完成另一轮打包。

### 授权与最终验收
- `src/license.py` 内嵌公钥与 `config/mainland_license_public_key.pem` 仍不匹配；本轮未改动公钥、签名逻辑或卖家密钥。
- 真实卖家公钥匹配、Windows GUI、签发、设备激活及关闭重启后复验仍待完成；所有产品继续标记“待最终验收”，不宣称正式可销售。


## 2026-11-09 PR #22 修复单品 ZIP 缺少中文说明书
### 缺陷证据
- 本轮下载并检查 PR #21 run #275 的租金助手单品 artifact `13669153591`（29,615,916 bytes，SHA256 `d8e4fff4f6b2bccf2ca2001fb56836a80d666639c6ff2ad4b676f5f23b3cf3c5`）。其内层单品 ZIP 只有 EXE 与 README，没有对应中文说明书。
- 复查通用 Windows 工作流发现，所有单品 ZIP 都由同一逻辑仅写入 EXE 与 README，因此这不是单个产品问题，而是全部单品交付包的系统性缺项。完整套餐此前有说明书，但闲鱼单品购买者拿到的 ZIP 缺少说明书。
### 修复与合并
- PR #22（[Include Chinese manual in every standalone Windows product ZIP](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/22)）已 squash 合并；PR head `2370bc0d41075f82cd2c89070065094975c562f0`，main merge commit `9748a5695c38fe969b346c1dd162641c61923a82`。
- 为 19 个 EXE 矩阵项（18 款业务工具 + 工具箱）逐一绑定唯一说明书文件；每个单品 ZIP 现在包含 EXE、README 和 `说明书/<对应产品说明书>`。
- 新增回归测试检查 19 个 manual 路径唯一、文件实际存在，并确认 ZIP 构建步骤把对应说明书写入 `说明书/` 目录。

### Windows 构建与实际 ZIP 核验
- PR Windows run #277（[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42609982620)）：20/20 jobs success（19 个矩阵构建 + 1 个客户套餐任务），无失败 job。租金助手 job #129135612708：49 passed，源码 self-test、PyInstaller EXE、冻结 EXE self-test 均 success；工具箱/打包回归 job #129135612698：29 passed，冻结 EXE self-test success；客户包 job #129136221118 success。
- 租金助手单品 artifact `13669712383`：29,622,472 bytes，SHA256 `8c129226a5f5b326d272c35ebcee993d62ffb3248dd4ecbb3b9c82541909c54c`。实际下载检查外层与内层 ZIP CRC 均通过；内层 `MainlandRentalLedgerAssistant-mainland.zip` 14,804,828 bytes，SHA256 `7ea0d3ea21c498ccef1ce5e4190522cf1c475b16b88212d44799782977e35d07`，文件列表为 EXE、`README-mainland.txt`、`说明书/18-物业租金与押金管理助手-用户说明书.md`。说明书确实已进入单品包。
- run #277 客户包 artifact `mainland-phase1-customer-package` ID `13669622318`，308,006,299 bytes，外层 SHA256 `1cd32eda983f23c8a426144099cff3ce4ff7b8239bfce362f2e4f0dc88cf0638`；内层 ZIP 307,919,391 bytes，SHA256 `e7517b5e953b33edfc206bbdd91cef2894fe59227f2fec57e11c62b974623221`；外层、内层 CRC 均通过。
- 内层 ZIP 43 个条目：19 个 EXE、19 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明。套餐 C 已包含租金押金助手；包内时间戳 2026-11-09 11:35:00 UTC。
- Manifest artifact ID `13668634291`；分片 artifact ID `13670555204`，17 个分片。实际下载后按序重组为 307,919,391 bytes，与内层 ZIP 字节完全相同，SHA256 与 manifest 一致；manifest 的 bytes、SHA256、parts 数量全部吻合。
- 该包由 PR #22 run #277 构建；合并后 main 中的工作流与测试内容和构建分支对应 Git blob SHA 相同，因此候选包包含已合并的单品说明书修复。当前 connector 仍未提供 repository 最新 main push run 列表；本 artifact 仍标记为 PR 候选包，不冒充 main-push artifact。

### 当前状态与遗留阻塞
- PR #22 合并后 open PR 查询为 0；main merge commit `9748a5695c38fe969b346c1dd162641c61923a82`。
- ABE 最近可完整检查的 run 仍为 #383（2026-11-08）；build/deploy success，build 日志记录 144 passed，Pages artifact `13601382380` 上传成功、deploy success。当前无法确认 2026-11-09 当日最新 scheduled run 编号，不猜测 run ID。
- 卖家公钥指纹仍不匹配：内嵌 Ed25519 DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置公钥 DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。本轮没有修改任何密钥或签名代码。
- 真实 Windows GUI、可信卖家公钥匹配、签发、设备激活及关闭重启后再次验证仍待最终验收；PR CI 和冻结 EXE 自测不等于真实用户授权验收。

## 2026-11-10 自动复核：main Windows run #278 与 ABE run #399

### 当前主线与工作流
- 本轮开始时 main HEAD：`a677414f7416b63804295bf492adb6514b2525b9`。该提交仅更新 `docs/RELEASE_STATUS.md`；最新包含产品/工作流代码的 Windows main-push 构建仍是前一提交 `9748a5695c38fe969b346c1dd162641c61923a82`。
- 开始时 open PR：0。
- Mainland Windows EXE main-push run #278：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42610524499)，head `9748a5695c38fe969b346c1dd162641c61923a82`，结论 success。19/19 个产品矩阵构建 job 和 1/1 客户套餐 job 全部 success；各矩阵的自动回归测试、源码 self-test、冻结 EXE self-test、单品 ZIP 生成与上传步骤均 success。冻结 EXE 检查是进程自测，不等同于人工逐页 GUI 验收。
- Autonomous Business Engine scheduled run #399：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42711496275)，head `a677414f7416b63804295bf492adb6514b2525b9`，build/deploy 均 success；build 日志记录 `184 passed in 1.47s`，product_factory 与 xianyu_factory 步骤完成。Pages artifact ID `13716276205`，47,779 bytes。
- 最近的历史失败 Mainland run #264 已复核 job log：19 个 EXE build job 均成功，只有 package job 因分片上限 15 × 18 MiB 而失败。后续工作流上限已提高，run #278 package job 成功并产出 17 个分片。run #278 本身无失败 job；run #399 build/deploy 亦无失败 job。

### run #278 客户包实际下载验收
- `mainland-phase1-customer-package` artifact ID：`13670660669`，大小 308,006,470 bytes；创建时间 2026-11-09 11:39:24 UTC；下载后外层 ZIP SHA256：`eba21c6a1604da91c15e539bd8db8ad2cd89edaf945e4139950d3b59346dd050`。
- 外层 ZIP `testzip() = None`，包含内层 `Phase1-Mainland-Windows-Tools.zip`（307,919,710 bytes）及 `README-大陆版.md`（909 bytes）。内层 ZIP SHA256：`702748083dfddd3b097ce0f9adcac8c1d35115cf9a1e61c38f9d679c29cc7ad7`，`testzip() = None`。
- 内层 ZIP 共 43 个条目：19 个 EXE（18 款业务工具 + 工具箱启动器）、20 个 Markdown 文件（19 份产品说明书 + 1 份说明书索引）、1 份大陆版 README、1 份套餐说明及目录项。ZIP 内产品文件时间戳为 2026-11-09 11:39:04 UTC；内层 ZIP 时间戳 11:39:12 UTC。
- Manifest artifact ID：`13669842943`，781 bytes；内容声明 bytes `307919710`、SHA256 `702748083dfddd3b097ce0f9adcac8c1d35115cf9a1e61c38f9d679c29cc7ad7`、parts `17`。三项与实际内层 ZIP 字节数、SHA256 及分片数量一致。分片 artifact ID：`13670750443`，307,922,690 bytes。
- 套餐说明实际内容：A 文件处理三件套 19.9 元；B 办公效率工具箱 29.9 元；C 全部业务工具 + 启动器 39.9 元。上述为仓库建议价，不代表市场成交验证。
- 本包是 run #278、代码提交 `9748a569...` 的真实 main-push 构建产物；main 后续 HEAD `a677414f...` 仅增加发布状态文档，没有改动产品或 Windows 工作流代码。不得将此包说成包含本轮新开发的合同文件识别功能；该功能仍在独立 PR 中等待 Windows CI。

### 本轮继续开发：合同文件批量识别与规则提示
- 分支：`feat/contract-document-intake-review`，从 main HEAD `a677414f...` 独立创建。
- 新增 `src/contract_document_parser.py`：本地读取可搜索 PDF、DOCX、TXT、MD；按明确字段标签提取合同编号/名称、甲乙方、日期和金额；输出包含来源文件、完整度、待补齐字段、规则提示的 UTF-8 BOM CSV 草稿。
- 规则提示检查付款结算、交付验收、违约责任、争议解决、发票、质保/保证金等关键词，并提示缺失字段和日期异常。扫描版 PDF 明确提示暂不支持 OCR；不使用 AI、网络、云服务或外部 API。
- 草稿不会自动写入正式台账；用户必须对照合同原文补齐和复核后，再通过现有 CSV 追加导入。空金额不再默认为 0，必须明确填写金额；无偿合同填写 0。
- 新增 DOCX 读取依赖 `python-docx`，新增文档解析回归测试并纳入合同工具 Windows 矩阵；更新中文说明书和套餐 C 的功能描述。该分支尚未创建/通过 PR Windows CI，不能算作已交付功能。

### 授权与最终验收
- `src/license.py` 内嵌 Ed25519 公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem`：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不匹配。本轮未读取、上传、生成、猜测或替换卖家私钥，也未修改两份公钥。
- 真实 Windows GUI/use flow、卖家公钥匹配、真实签发、设备激活及关闭重启后再次验证仍未完成。run #278 的冻结 EXE self-test 只证明自测模式下进程成功退出，不证明真实 GUI 或授权激活通过。
- **当前结论：所有版本继续标记为“待最终验收”，不得宣布可正式上架。**

## 2026-11-10 PR #23 合同文件批量识别：Windows CI 与候选包验收

### PR 与 CI
- PR #23：[Add offline contract document extraction and review drafts](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/23)。产品代码验收提交：`b4cea92fcfc6f74215731114cee96be7be80719a`；分支 `feat/contract-document-intake-review`。
- Mainland Windows EXE PR run #281：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42745612471)，head `b4cea92...`，结论 success。19/19 Windows 产品矩阵 job + 1/1 customer package job 全部 success。
- 合同台账 job `129596911779`：`51 passed in 1.25s`；源码 self-test success；PyInstaller one-file EXE 构建 success；冻结 EXE self-test 在 30 秒限制内退出且退出码 0；单品 ZIP 与 artifact 上传 success。
- 首次 run #279 的测试曾出现 1 fail / 50 pass：金额正则在 `12,345.678` 中错误截取了部分数字。已增加千分位分组与数字边界校验，拒绝截断成 `12.00`；修复后的 run #281 51 项全部通过。run #280 因新提交触发而 cancelled，不作为验收依据。

### 单品 artifact 实际检查
- `mainland-contract-ledger-windows` artifact ID `13731521618`，55,585,657 bytes，SHA256 `23beb60da0cad1ea1b653b51bb897a831b865cb2d0b35b11e8728038d39301fd`。
- artifact 外层 ZIP CRC 通过；内含 `MainlandContractLedgerAssistant.exe`（28,107,958 bytes）及单品 ZIP（27,782,965 bytes）。单品 ZIP SHA256 `3cc79d173f0457eca6a8e8ad1833a78d1d1090a8bf5b39cd7e1b8132007f8800`，CRC 通过，包含 EXE、`README-mainland.txt`、`说明书/16-合同台账与到期提醒助手-用户说明书.md`。说明书已随单品 ZIP 交付。

### PR #23 客户套餐候选 artifact 实际检查
- `mainland-phase1-customer-package` artifact ID `13730768686`，321,772,543 bytes；下载后外层 ZIP CRC 通过，SHA256 `a866535b525c967711161126f078ee579c1834352558b917abb7cebc163ee3f8`。
- 内层 `Phase1-Mainland-Windows-Tools.zip` 321,681,436 bytes，SHA256 `53fc4a44694051fb870ac993015fe77124a54f573788116d27937927f69ed095`；内层 CRC 通过。共 43 个条目：19 个 EXE、20 个 Markdown（19 份产品说明书 + 说明书索引）、大陆版 README、套餐说明和目录项。
- Manifest artifact ID `13730768692`，783 bytes；声明 bytes `321681436`、SHA256 `53fc4a44694051fb870ac993015fe77124a54f573788116d27937927f69ed095`、parts `18`，与实际内层 ZIP 大小和 SHA256 一致。分片 artifact ID `13731013490`，321,684,590 bytes；18 个 18 MiB 分片。
- 客户包内产品条目时间戳为 2026-11-10 02:53:34 UTC，内层 ZIP 时间戳 02:53:40 UTC；客户包 artifact 创建于 02:53:52 UTC，manifest artifact 02:53:53 UTC，分片 artifact 02:53:56 UTC。
- 套餐 C 描述已把合同台账新增的 PDF/DOCX/TXT 批量字段识别与规则提示列为功能；建议价仍为仓库内的 39.9 元，不代表市场成交价。此包是 PR 候选包，尚非 main-push release artifact。

### PR #23 状态与最终验收
- PR #23 的 Windows 构建、测试和候选包结构检查均通过，具备合并条件；合并后仍须等待 main-push Windows run 重新构建，并重新下载检查 main artifact。
- 新功能仍只支持可搜索 PDF/DOCX/TXT/MD；扫描 PDF 不做 OCR；识别草稿必须人工核对后再导入正式台账。
- 卖家公钥指纹仍不匹配，真实 Windows GUI/use flow、卖家公钥匹配、真实签发、设备激活与重启复验仍未完成。**PR CI 成功不等于产品已通过最终上架验收；所有版本继续标记为待最终验收。**

## 2026-11-10 main merge 后发布复验：Windows run #283 / ABE run #401

### 合并与主线
- PR #23（[合同文件批量识别与规则提示](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/23)）已 squash 合并，main merge commit：`189785b828772a90b06ead7f43259a5bf9c1f839`。产品代码验收提交 `b4cea92fcfc6f74215731114cee96be7be80719a` 对应 PR run #281。
- PR #24（[修复发布状态文档项目符号换行](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/24)）已 squash 合并，main HEAD：`a66d32014a5d2cc94cc6c7a342fbcefac64cf32d`。该提交仅修复 `docs/RELEASE_STATUS.md` 的三处历史项目符号换行，没有改动产品代码、测试、工作流或授权配置。
- 当前 open PR：0。main 的产品代码与 Windows 构建 run #283 的 head `189785b...` 一致；其后的 `a66d320...` 是文档修复。

### main Windows 构建
- Mainland Windows EXE main-push run #283：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42746132082)，head `189785b828772a90b06ead7f43259a5bf9c1f839`，结论 success。19/19 产品矩阵 job + 1/1 customer package job，共 20/20 job success。
- 合同台账 job `129598555404`：`51 passed in 1.88s`；源码 self-test、PyInstaller EXE build、冻结 EXE self-test（退出码 0）、单品 ZIP 与上传均 success。
- `mainland-contract-ledger-windows` artifact ID `13731855066`，55,584,629 bytes；对应合同台账 EXE 已进入 main 客户包。

### main 客户包实际下载检查
- `mainland-phase1-customer-package` artifact ID `13731915198`，321,778,330 bytes；创建时间 2026-11-10 02:59:54 UTC。下载后外层 ZIP CRC 通过，SHA256：`ebd067080c52593b6a02fa8db048813eeea6e1a861356b4770d599c590fff31e`。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：321,687,164 bytes；CRC 通过；SHA256：`e9ad039d74f1a4eff90bc9eeca0af5bbf64e189d718f0f40d28ddbb8ffab97c0`。
- 内层共 43 个条目：19 个 EXE（18 款业务工具 + 工具箱启动器）、20 个 Markdown（19 份产品说明书 + 1 份说明书索引）、1 份大陆版 README、1 份套餐说明及目录项。合同说明书 `16-合同台账与到期提醒助手-用户说明书.md` 已在包内，包含本轮 PDF/DOCX/TXT/MD 本地识别和人工复核说明。
- Manifest artifact ID `13731492869`，781 bytes；其 bytes `321687164` 与 SHA256 `e9ad039d...` 与实际内层 ZIP 完全一致；parts `18`。分片 artifact ID `13731328348`，321,690,318 bytes。外层、内层及 manifest ZIP CRC 均通过。
- 内层产品文件时间戳为 2026-11-10 02:59:38 UTC；内层 ZIP 为 02:59:44 UTC；客户包 artifact 02:59:54 UTC；manifest artifact 02:59:55 UTC；分片 artifact 02:59:58 UTC。
- 套餐 A/B/C 说明与当前 19 EXE 结构一致；套餐 C 为全部 18 款业务工具 + 启动器，建议价 39.9 元，并已注明合同工具包含 PDF/DOCX/TXT 批量字段识别和规则提示。该价格是仓库建议价，不是已验证成交价。

### 最新 Autonomous Business Engine
- ABE run #401：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42746302945)，head `a66d32014a5d2cc94cc6c7a342fbcefac64cf32d`，build/deploy 均 success；build 日志记录 `195 passed in 1.92s`，product_factory 生成 12 个产品，xianyu_factory 生成 12 项闲鱼目录。
- Pages artifact ID `13730859426`，47,755 bytes；实际下载 ZIP CRC 通过，内部 tar 共 198 个条目，含 12 个 delivery 页面、12 个产品页面、`mainland/index.html` 与 `xianyu/index.html`。artifact SHA256：`ffff66e0a532be60f08dd7084a3b92f83de017670da997fa2cf8bc6648830634`。
- ABE build 中一次外部数据请求返回 HTTP 502，使用既有 fallback 后仍完成测试、产品目录生成和 Pages 部署；这不是 Windows 离线产品运行依赖。

### 最终上架验收仍未完成
- main Windows 构建与客户包的结构、ZIP CRC、manifest SHA256 已复验；合同批量识别功能已进入 main，PR CI 与 main-push build 均通过。
- **仍未在真实用户 Windows 桌面环境人工完成 GUI/use flow 验收。** CI 的冻结 EXE self-test 是非交互模式，不可替代实际点击、导入合同、核对 CSV、正式导入台账、备份/恢复的手工流程。
- 卖家公钥指纹仍不匹配：`src/license.py` 内嵌 DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。没有读取、上传、生成、猜测或替换卖家私钥。
- 真实卖家公钥匹配、签发、设备激活、退出并重启后再次验证仍未完成。所有版本继续标记为“待最终验收”，不得宣布已可正式上架。


## 2026-11-10 PR #26 合同离线规则集与 main 发布复验（Windows run #296 / ABE run #404）

### 主线、PR 与 CI
- 本轮开始时 main HEAD：`2fcbbe70056d13d81722b5efca772555a89d2d93`；开始时唯一未完成 PR 为 #26。
- PR #26 [Add evidence-backed offline contract review rules](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/26) 已 squash 合并；合并提交与当前 main HEAD：`d2a52ee3e307813469c0cc475dbfc9eccd2da284`。本轮结束时 open PR：0（后续分类套餐 PR #27 另见下方）。
- 合同规则引擎新增版本 `CN-CONTRACT-2026.11.1`，对明确标注的总金额冲突、付款比例合计、同类日期冲突/期限倒置、保证金返还、违约金计算细节、自动续约通知窗口及条款关键词提供可解释提示；风险明细附规则编号、风险等级、原文行号/摘录和建议复核动作。只生成待人工核对草稿，不自动写入正式台账，不构成法律意见；不调用 AI、OCR、VPN、网络或外部 API。
- 代码复核发现两个跨条款误判风险：合同其他位置的“退还钥匙”或普通“提前30天通知”可能错误满足保证金返还/自动续约通知检查。已将两项检查收窄到各自条款行，并增加回归测试；中文说明书已明确跨段/跨页内容仍需人工核对。
- PR run #294 [Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42807552314) 曾因新增测试夹具把换行写成字面量 `\\n` 而失败（1 failed / 60 passed）；已修正为真实换行。最终 PR run #295 [Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42807951334) 20/20 jobs success；合同台账 job `129801864953` 为 `61 passed in 2.71s`，冻结 EXE self-test 退出码 0，单品 ZIP 上传成功。
- 合并后的 Mainland Windows EXE main-push run #296 [Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42808490114)，head `d2a52ee...`，20/20 jobs success，无失败 job。合同台账 job `129598555404`：`61 passed in 1.61s`；源码 self-test、PyInstaller build、冻结 EXE self-test（退出码 0）、单品 ZIP 上传均 success。
- Autonomous Business Engine main-push run #404 [Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42808490208)，build/deploy 两个 job 均 success；build 日志 `205 passed in 2.41s`；Pages artifact ID `13761620908`，47,764 bytes。

### run #296 最新 main 客户套餐实际下载核验
- `mainland-phase1-customer-package` artifact ID：`13761406186`，artifact 大小 321,775,649 bytes，创建时间 2026-11-10 11:35:44 UTC。实际下载外层 ZIP CRC 通过，包含内层 `Phase1-Mainland-Windows-Tools.zip` 与 `README-大陆版.md`。
- 内层 ZIP：321,684,337 bytes；SHA256 `66804fa9cf01d8b3d9b22ba8fcb09ea0082a7b4447f899ddbc472fd2b03c98a1`；`ZipFile.testzip() = None`。
- 内容核验：19 个 EXE（18 款业务工具 + 1 个启动器）、19 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份套餐说明；共 43 个 ZIP 条目（41 个文件、2 个目录）。本轮产品文件时间戳统一为 2026-11-10 11:35:26 UTC。
- Manifest artifact ID：`13761726039`，782 bytes；声明 bytes `321684337`、SHA256 `66804fa9...`、parts `18`，与实际内层 ZIP 大小及 SHA256 一致。分片 artifact ID：`13761256288`，321,687,491 bytes。
- 当前 main 包的套餐说明仍是原有 A/B/C 通用组合（19.9/29.9/39.9 元建议价）；分类系列 A–E 尚未进入此 main 包，不能把 PR #27 的候选内容描述为已交付。建议售价均未经过实际成交验证。
- 本包来自 main commit `d2a52ee...` 的真实 push 构建，不是历史包或 PR 候选包。

### 后续分类套餐开发
- 新分支 `feat/mainland-category-series-packages`，PR #27 [Package Windows tools into five independent business series](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/27) 已创建，尚待 Windows CI。
- 计划把 18 款业务工具不重复地拆成 A 办公效率（5 款）、B 门店经营（4 款）、C 财务与交易（4 款）、D 合同工程物业（3 款）、E 客户与个人事务（2 款）；F 仍为全部 18 款业务软件 + 工具箱启动器。
- 每个 A–E 分类 ZIP 将包含本系列全部 EXE、每款匹配的中文说明书和系列说明；另作为独立 Actions artifact 发布。完整客户包只额外附分类目录，不重复嵌入五个大 ZIP，避免把主包体积翻倍。
- PR #27 的五类 ZIP 生成、CRC/条目数校验、目录完整性、缺文件拒绝及工作流 artifact 测试尚未通过最终 Windows 构建；在 PR #27 合并和 main-push 构建前，不作为正式分类交付包。

### 授权与最终验收
- `src/license.py` 内嵌公钥与 `config/mainland_license_public_key.pem` 仍为已记录的不同 SHA256 指纹；卖家私钥未在仓库中，也没有确认已安全交付给用户。本轮未读取、上传、猜测、生成或替换任何生产私钥/公钥。
- 代码侧签名、产品 ID、路径和错误授权测试可继续；真实卖家公钥匹配、签发、Windows GUI、设备激活、退出重启后再次验证仍未完成。
- **当前结论：main CI 与冻结 EXE 自测通过，但真实 Windows GUI/授权激活仍待最终验收；不得宣称已通过正式销售验收。**

## 2026-11-10 分类套餐正式合入 main：Windows run #300 / ABE run #406

### PR、main 与 CI
- PR #27 [Package Windows tools into five independent business series](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/27) 已 squash 合并，merge commit：`b24a78a6f524826e40604a3583b4bbd37df5550a`。本轮复核 main HEAD 为该提交；open PR：0。
- PR #27 的 Mainland Windows EXE run #299：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42810056069)，head `34e2ddd28f1dc68ad6dc9fefa13236400c8873bb`，20/20 jobs success（19 个 Windows 构建矩阵 + 1 个客户包 job）。所有 19 个冻结 EXE self-test 均输出 `FROZEN_EXE_SELF_TEST_OK`，退出码 0。
- 失败记录已核对：run #297 的共享打包测试仍按旧标签 `套餐 C` 切分，产生 `IndexError`；run #298 改为 `系列 D` 后，测试又因套餐说明只写“物业租金与押金”简称而未包含完整产品名失败。PR 最终提交把分类说明改为完整产品名，并将测试断言更新为系列 D；run #299 全部通过。没有把失败 run 改写成成功。
- 合并后的 Mainland Windows EXE main-push run #300：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42811688664)，head 与 merge commit `b24a78a...` 一致，20/20 jobs success（19/19 Windows 产品/启动器矩阵 + 1/1 客户包 job）。各产品回归测试、源码 self-test、PyInstaller 构建和冻结 EXE self-test 均通过。
- Autonomous Business Engine main-push run #406：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42811688944)，head `b24a78a...`；build/deploy 均 success，build 日志 `210 passed in 1.63s`，product_factory 生成 12 个产品页；Pages artifact ID `13761899767`，47,773 bytes。外部数据请求曾返回 HTTP 502，工作流使用既有 fallback 后完成；本地 Windows 软件运行不依赖该服务。

### main 客户套餐 artifact 实际下载核验（run #300）
- `mainland-phase1-customer-package` artifact ID：`13763025418`，外层 artifact 321,788,304 bytes，外层 SHA256 `37c587b36084f3b68122f7e28b99f3a4cff033b3f7fcba85e071ce74891983f8`；外层 ZIP CRC 通过，含内层 `Phase1-Mainland-Windows-Tools.zip` 和 `README-大陆版.md`。
- 内层客户 ZIP：321,697,581 bytes，SHA256 `251fbe0ddf903cbaf578c49a3e33d7b42097a917c2618e14f04ce336959996c1`；`ZipFile.testzip() = None`。共 44 个条目（42 个文件、2 个目录）：19 个 EXE（18 款业务工具 + 工具箱启动器）、20 份说明书 Markdown（19 份产品说明书 + 1 份说明书索引）、大陆版 README、分类套餐目录和套餐说明。
- 内层产品文件时间戳：2026-11-10 11:59:28 UTC（中国标准时间 19:59:28）。客户包 artifact 创建于 11:59:47 UTC。
- Manifest artifact ID：`13763005452`，784 bytes；声明 bytes `321697581`、SHA256 `251fbe0d...`、parts `18`，与实际内层 ZIP 完全一致。分片 artifact ID：`13763065205`，321,700,735 bytes；18 个分片重新拼接后为 321,697,581 bytes，SHA256 与 manifest 完全一致。
- 套餐说明现已按 A–F 分类，不再用旧 A/B/C 通用礼包说明。建议售价仍未经过实际闲鱼成交验证。

### A–E 五个分类套餐实际下载核验（main run #300）
- `mainland-phase1-series-packages` artifact ID：`13762129966`，307,099,242 bytes；外层 ZIP CRC 通过，包含五个分类 ZIP 和 `系列套餐目录.md`。
- A 办公效率：5 个 EXE + 5 份匹配说明书；B 门店经营：4 + 4；C 财务与交易：4 + 4；D 合同工程物业：3 + 3；E 客户与个人事务：2 + 2。每个分类 ZIP 另含 `系列说明.txt`，五个 ZIP 的 CRC 均通过。
- 分类内容完整且不重复覆盖 18 款业务软件：A（文件整理、图片、PDF、会议、SOP）；B（库存、采购比价、售后工单、排班）；C（催款、经营收支、报价、报销）；D（合同台账、装修签证进度款、物业租金押金）；E（客户跟进、求职管理）。F 完整套餐保留 18 款业务工具 + 启动器。
- 五个 ZIP 的文件时间戳在 2026-11-10 11:59:02–11:59:16 UTC。分类 artifact 的六个条目均已检查，五个内层 ZIP 均成功解压并通过 CRC。
- 建议价：A/B/C/D 各 29.9 元，E 19.9 元，F 39.9 元；均为待市场验证的建议价，不是已验证成交价。单品仍独立交付，分类 ZIP 与完整套餐来自同一轮 main Windows 构建产物。

### 授权与最终验收
- 本轮未修改授权代码、公钥或任何私钥。当前客户端内嵌公钥指纹仍为 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置公钥指纹仍为 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，不匹配。
- 卖家私钥未在仓库；当前不能证明用户电脑上存在 `seller-private.pem`，也不能假定曾安全交付。不得让用户盲目搜索不存在的文件，不得猜测、替换或新造生产私钥。
- CI 冻结 EXE self-test 通过不等于真实 Windows GUI/授权激活通过。卖家密钥来源、公钥匹配、真实签发、设备激活、退出重启后再次验证及逐款 GUI/数据/备份恢复仍待最终验收。**当前全部商品仍标记为待最终验收，不得宣布可正式上架。**

## 2026-11-10 卖家授权私钥来源审计

- 当前 main Git tree 中与授权相关的文件只有：`src/license.py`、`config/mainland_license_public_key.pem`、`tools/issue_license.py`、`tools/export_license_public_key.py`、测试和说明文档；没有卖家私钥 PEM 文件，也没有密钥生成脚本。
- GitHub 代码搜索：`generate_private_key` 在仓库中 0 条命中；`seller-private.pem` 仅出现在说明文档；没有找到生产私钥生成、导出、交付或备份记录。代码搜索不能排除仓库外曾经生成过密钥，但仓库本身无法证明用户持有私钥。
- `tools/issue_license.py` 只读取 `--private-key` 指定的现有文件、派生公钥并签名；不会生成私钥。`tools/export_license_public_key.py` 只从现有私钥导出公钥和指纹；也不会生成私钥。因此不能假定 `seller-private.pem` 曾自动出现在用户电脑。
- 历史公钥变更：2026-09-23 初始客户端提交 `26066f7` 使用 `OYI/...` 公钥；配置公钥初始提交 `b7af0f0` 使用同一值；配置文件随后在 `376ee09` 独立改为 `EAK4...`；客户端又在 `6d1dccb` 独立改为 `aVE...`，并在 `c8f3014` 修正 PEM 算法标识拼写。两次独立修改没有形成当前一致的客户端/配置公钥。
- 以上历史无法证明哪把公钥对应真实卖家私钥，也无法证明任何私钥已安全交付。**不要求用户下载导出脚本、不要求搜索一个未确认存在的文件、不要求上传私钥；不猜测、不替换、不新造生产密钥。**只有在确认存在某个外部保管的真实私钥后，才可让用户在本机导出其公钥/指纹进行只读比对；若确实从未生成私钥，必须先由用户明确决定是否允许另行制定密钥轮换和安全托管方案，当前授权激活继续阻塞。


## 2026-11-11 PR #29：闲鱼售后纠纷证据链助手合并与主线构建 #313 验收

### 代码与功能
- PR [#29 Add offline after-sales dispute evidence-chain assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/29) 已合并。
- 主线合并提交：`040172ce6028e55955d644a3a1d3a755d01d1836`。
- 新增产品：`apps/售后纠纷证据链管理助手.py`，授权产品 ID：`售后纠纷证据链管理助手`。
- 功能包括：售后案件台账、响应截止状态、证据文件本地归档、文件大小/SHA256、追加式哈希事件链、案件字段快照 SHA256、案件范围证据 ZIP、CSV 安全导出、全量备份/恢复。
- 每条事件绑定案件字段快照 SHA256；完整性校验会将最新快照与当前案件记录比对，发现绕过应用直接修改案件字段的情况。案件导出只包含当前案件事件，避免把其他买家/订单事件泄露到单案件包。
- 哈希链不是数字签名或可信时间戳；拥有本地完整写权限的人仍可重写整个数据文件并重新计算哈希。它不证明证据来源、形成时间或法律可采性。软件不登录或抓取闲鱼，不自动申诉，不依赖 VPN、ChatGPT、外部 AI 或云服务。
- 新增中文说明书：`docs/manuals/20-售后纠纷证据链管理助手-用户说明书.md`；已加入工具箱启动器、独立授权路径测试、Windows EXE 矩阵及 B 门店经营系列套餐。

### PR Windows 验证
- PR Windows Actions：[run #312](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42958040720)，head：`d67ead4a20278f4fe05c70ae8a9d7cf520576042`，22/22 jobs success。
- 售后证据工具测试：58 passed；源程序 self-test 输出 `SELF_TEST_OK`；冻结 EXE 自测在 Windows 上退出码 0，并输出 `FROZEN_EXE_SELF_TEST_OK`。
- 独立产品 artifact：`mainland-after-sales-evidence-windows`，ID `13827792273`，29,613,118 bytes；下载后外层 ZIP CRC 通过，SHA256 `1f493227862a8178bf64cff2a498b852f4ffa5a2cef28187a58fbcb65dc8a9b8`。内层单品 ZIP 14,800,256 bytes，SHA256 `1ad040984fd9c51f5969a740b2aa94c53b929753886d0f122e40a24f7b351344`，3 项：EXE、README、对应中文说明书；CRC 通过。
- PR 客户包 artifact：ID `13828615408`；内层 ZIP 351,278,267 bytes，SHA256 `df110e07ff4c82e960d7d8bc05021e7d8c1cdcbfc67ab39a41ce083aa4515b4c`。Manifest artifact ID `13827419654`，声明字节数和 SHA256 与下载内层 ZIP 完全一致。PR 分类套餐 artifact ID `13828410995`；A/B/C/D/E 分别为 5/6/4/3/2 款，5 个内层 ZIP CRC 均通过。以上是 PR 验证产物，不作为主线发布 artifact。

### 合并后的 main Windows EXE 构建与客户包
- Mainline Windows Actions：[run #313](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42958664332)，提交：`040172ce6028e55955d644a3a1d3a755d01d1836`，22/22 jobs success；21 个 Windows 矩阵构建任务与客户套餐任务全部成功，无失败 job。
- 主线售后证据工具：58 passed；源程序自测通过；PyInstaller Windows EXE 构建成功；冻结 EXE self-test 退出码 0。
- 主客户包 artifact：`mainland-phase1-customer-package`，ID `13828008669`，351,377,197 bytes；外层 ZIP CRC 通过，SHA256 `f6ef4c405f10707d06a6c54f11ecdf39fc1e36b3baf08af9d6ebe648a903d804`。
- 已实际下载内层 `Phase1-Mainland-Windows-Tools.zip`：351,278,099 bytes，SHA256 `d3966ab7c5076568e204750c50ca30c12247e3c49b4542591a8b270d52c7d117`；`ZipFile.testzip() = None`。共 48 个条目（46 个文件、2 个目录）：21 个 EXE（20 款业务软件 + 工具箱启动器）、24 个 Markdown 文件、1 份套餐说明 TXT。24 个 Markdown 包括 20 份产品说明书、1 份工具箱说明书、1 份说明书索引、1 份分类套餐目录、1 份大陆版 README。新售后证据 EXE 与 `20-售后纠纷证据链管理助手-用户说明书.md` 均在包内。
- 内层客户 ZIP 所有文件时间戳：2026-11-11 04:23:38 UTC（中国标准时间 12:23:38）；内层 ZIP 条目时间戳 04:23:46 UTC；客户包 artifact 创建时间 04:23:56 UTC（中国标准时间 12:23:56）。
- Manifest artifact ID `13828427035`，783 bytes；声明内层 ZIP `351278099` bytes、SHA256 `d3966ab7c5076568e204750c50ca30c12247e3c49b4542591a8b270d52c7d117`、19 个分片；与实际下载内层 ZIP 字节数和 SHA256 完全一致。
- 分类套餐 artifact：`mainland-phase1-series-packages`，ID `13828276561`，336,691,273 bytes；外层 ZIP CRC 通过，5 个内层 ZIP 均 CRC 通过：A 办公效率 5 款、B 门店经营 6 款、C 财务交易 4 款、D 合同工程物业 3 款、E 客户个人事务 2 款。B 套餐已包含“售后纠纷证据链管理助手”，且附对应说明书和系列说明。
- 售后单品主线 artifact：ID `13827329184`，29,615,913 bytes；外层 ZIP CRC 通过，内层单品 ZIP 14,801,832 bytes，SHA256 `a7a895d9fc3f66ffa51ab98b30cec0c4fc9994c3cb139e563cdcd5ea7f4f5a8d`，含 EXE、README、说明书三项，CRC 通过。

### Autonomous Business Engine
- main ABE Actions：[run #411](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42958664388)，提交同为 `040172ce6028e55955d644a3a1d3a755d01d1836`；build 与 deploy 均 success。
- 自动化引擎测试：252 passed；product_factory 生成 12 个产品；xianyu_factory 生成 12 个闲鱼商品目录条目。
- Pages artifact ID `13827913533`，47,768 bytes；下载后 ZIP CRC 通过，SHA256 `d1024fb51e9a0729d1689ec509957dbf72d47d47706804f104d9a0f433421cc1`；内含 198 个 TAR 条目、12 个 delivery 页面、12 个 Xianyu listing 页面，以及 mainland/xianyu 索引。

### 失败修复记录
- PR 初次 Windows run #307 曾失败：证据篡改测试写入了不同长度文件，先触发大小变化检查而非 SHA256 检查；说明书唯一性断言仍按 20 份而非 21 份计算。已将篡改样本改为相同字节长度，并把唯一说明书数量改为 21。最终 PR run #312 和合并后 main run #313 均通过。
- 旧的主线 run #306 客户包（20 个 EXE、19 款业务软件 + 启动器）已被本节 run #313 的 21 个 EXE 主线包取代；不可将旧包当成最新包。

### 最终验收阻塞仍然存在
- 客户包和 Windows CI 构建通过，不等于真实 Windows GUI 全流程、卖家授权签发、首次激活、退出重启后再次验证已经完成。
- `src/license.py` 内嵌公钥与 `config/mainland_license_public_key.pem` 的 SHA256 指纹仍不一致；本轮没有读取、上传、生成、猜测或替换卖家私钥，也没有修改任何生产公钥。
- 仍须在真实 Windows 电脑完成逐款 GUI、保存/重启、CSV、备份恢复验收；并在确认真实卖家密钥来源后完成公钥匹配、签发、激活和重启复验。**所有商品继续标记为待最终验收，尚未达到闲鱼正式上架标准。**


## 2026-11-11 文档记录提交后的 ABE 最新复核（run #412）

- 文档验收 PR #30 合并后，main 文档提交为 `f4e5df91bbd5c179c10b63a754f8e31a1a8bd215`。该提交只更新发布状态文档，没有改变 Windows 产品代码；因此最新 Mainland Windows EXE 仍是上节 run #313。
- 最新 Autonomous Business Engine Actions：[run #412](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42959480730)，提交：`f4e5df91bbd5c179c10b63a754f8e31a1a8bd215`，build/deploy 均 success。
- ABE 测试仍为 252 passed；product_factory 生成 12 个产品，xianyu_factory 生成 12 个闲鱼商品目录条目。
- 最新 Pages artifact ID `13827823903`，47,773 bytes；下载后 ZIP CRC 通过，SHA256 `ca3f47be81d68d8ff5eef79ec0becf5698a3664b55db79bcfed3adc8d92ca731`；内含 198 个 TAR 条目、12 个 delivery 页面、12 个 Xianyu listing 页面，以及 mainland/xianyu 索引。
- 该 ABE run 不替代 Windows EXE 构建、客户包内容验收或真实 Windows GUI/授权验收。

## 2026-11-11 PR #32：售后证据归档路径 Windows 兼容性加固

- 发现售后纠纷证据链助手的 ZIP 恢复校验原先主要按 POSIX 路径规则判断；某些 POSIX 合法名称（如 CON.txt、NUL、COM1、带冒号/问号/星号的文件名、尾随空格或句点）在 Windows 文件系统中属于设备名或非法路径，可能导致恢复失败或产生非预期文件系统行为。
- PR [#32 Reject Windows-unsafe evidence archive paths](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/32) 已合并；合并提交：86af3aa50fb3d7600c9833deb23280991298cd13。
- 代码修改仅收紧 safe_relative()：拒绝 Windows 保留设备名（含 COM/LPT 数字与上标变体）、控制字符、Windows 禁用字符及尾随空格/句点；正常嵌套相对路径继续允许。
- 新增 2 项回归测试，覆盖 13 种非法路径与正常嵌套路径。独立本地逻辑检查：13/13 非法路径均拒绝，正常路径接受。
- PR Mainland Windows EXE Actions [run #314](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/42969364179)：22/22 jobs success；售后证据产品 job 130353995303：60 passed in 1.27s，源码 self-test SELF_TEST_OK，Windows 冻结 EXE self-test FROZEN_EXE_SELF_TEST_OK，退出码 0；独立售后 EXE artifact ID 13833096162。
- PR 客户包 artifact ID 13832447191；PR 分类套餐 artifact ID 13833105918。这些是 PR 构建候选产物，不作为最新 main 客户交付包。
- 合并后 main HEAD 已更新为上述提交。合并后的 main-push Windows 构建、客户套餐 artifact 与 ABE 运行尚待重新核验；在 main 新构建完成前，最新已核验 main 客户包仍是 run #313（artifact 13828008669），不得用 PR artifact 冒充 main 发布包。
- 本次未修改任何授权公钥、私钥或签发逻辑；真实 Windows GUI/授权激活仍待最终验收。


## 2026-11-11 PR #33 合并、CSV 安全加固与 main run #319 最终验收

### 本轮代码改进
- PR [#33 Prevent spreadsheet formula execution in food batch CSV exports](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/33) 已合并。
- 合并提交：`0a697def3173257bfbda8de8f51b2c1ba585632d`。
- 食品批次助手的“导出批次 CSV”和“导出库存流水”现在都会对去除前导空白后以 `=`、`+`、`-`、`@` 开头的单元格前置英文单引号，避免 Excel/WPS 将商品编码、备注、供应商、去向或原因当作公式执行；本地 JSON 原始数据不变。
- 新增回归测试覆盖批次编号、商品编码/名称、供应商、备注、库存流水去向/原因、前导空白及数量字段；中文说明书已补充实际 CSV 导入字段流程和安全导出说明。
- PR 验证 run #318：22/22 jobs success；食品批次产品 53 passed，源码 self-test 为 `SELF_TEST_OK`，Windows 冻结 EXE self-test 为 `FROZEN_EXE_SELF_TEST_OK`（退出码 0）；客户包 job success。
- 失败迭代没有隐瞒：run #316 的测试夹具把未经规范化的批次编号传给库存调整，触发“找不到所选批次”；修正为读取 store 中规范化后的批次编号。run #317 又把扣减 1 件后的数量误断言为 10，日志实际为 9；已修正断言。最终 run #318 全部通过后才合并。

### 合并后 main Windows EXE 构建
- main HEAD：`0a697def3173257bfbda8de8f51b2c1ba585632d`。
- Mainland Windows EXE Actions run #319：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43013197801)，结论 success，22/22 jobs success（21 个产品/启动器 Windows 构建任务 + 1 个客户套餐任务），无失败 job。
- 食品批次助手 main job：53 passed；源码 self-test 通过；PyInstaller EXE 构建成功；冻结 EXE self-test 退出码 0。单品 artifact `mainland-food-batch-windows` ID `13850229946`，29,596,771 bytes。
- Autonomous Business Engine run #417：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43013197776)，build/deploy 均 success；自动化引擎测试 255 passed；product_factory 生成 12 个产品页面，xianyu_factory 生成 12 个闲鱼商品目录条目；Pages artifact ID `13850459272`，47,783 bytes。

### 最新 main 客户包实际下载与核验（run #319，不是 PR 候选包）
- 客户包 artifact：`mainland-phase1-customer-package`，ID `13851492463`，351,390,188 bytes；外层 SHA256：`8f34d0bd8c473305017235fa8ebbe0fe31a6a79ddc932853dbdb6673a5700e3f`。
- 已实际下载外层 ZIP 并解出内层 `Phase1-Mainland-Windows-Tools.zip`：351,290,633 bytes；SHA256：`60ef8dccb0b43ce1a18ac9d68707b1bebf2ed48421282eddaebbb2de51bffc63`；外层与内层 `ZipFile.testzip() = None`。
- 内层 ZIP 共 48 个条目（46 个文件、2 个目录）：21 个 EXE（20 款业务工具 + 工具箱启动器）、21 份对应产品说明书、1 份说明书索引、1 份大陆版 README、1 份分类套餐目录、1 份套餐说明 TXT；文档文件合计 25 份。21 个 EXE 均在包内，包含新增的食品批次与保质期追踪助手、售后纠纷证据链管理助手。
- 内层所有文件时间戳统一为 2026-11-11 19:37:58（中国标准时间）；客户包 artifact 创建时间为 19:38:13。
- Manifest artifact ID `13852150497`，782 bytes；声明内层 ZIP 字节数 `351290633`、SHA256 `60ef8dccb0b43ce1a18ac9d68707b1bebf2ed48421282eddaebbb2de51bffc63`、分片数 19、分片大小 18 MiB；与实际下载的内层 ZIP 完全一致。
- 分类套餐 artifact：`mainland-phase1-series-packages`，ID `13850879976`，336,702,379 bytes；外层 CRC 通过，包含 5 个分类 ZIP 和目录。A 办公效率 5 款、B 门店经营 6 款、C 财务与交易 4 款、D 合同工程物业 3 款、E 客户与个人事务 2 款；逐个下载结构核验，五个内层 ZIP 的 CRC 均通过，每包均含对应数量的 EXE、同数量产品说明书及系列说明。
- 当前套餐说明建议价：A/B/C/D 各 29.9 元，E 19.9 元，F 全系列 39.9 元；均是待市场验证的建议价，不是已验证闲鱼成交价。F 包含 20 款业务工具 + 工具箱启动器。

### 授权与最终验收（状态未改变）
- 本轮没有读取、上传、生成、猜测、替换或轮换任何生产私钥/公钥；卖家私钥不在仓库。
- `src/license.py` 内嵌公钥 SHA256 仍为 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` SHA256 仍为 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，两者不一致。
- 不假定 `seller-private.pem` 曾自动出现在用户电脑，也不要求用户盲目搜索或上传私钥。若用户确认真实卖家私钥确实存在且由其在可信 Windows 电脑保管，最终只需在本机导出公钥 PEM 或 SHA256 指纹供比对；不得发送私钥。若没有已知的真实私钥，必须先由用户明确决定是否制定密钥轮换/安全托管方案。
- **状态仍为“待最终验收”，不是可正式销售版。** 目前 CI 的源码测试、PyInstaller 构建、冻结 EXE 非交互启动/退出码自测和 ZIP 内容核验均通过；但未完成用户真实 Windows 电脑上的 GUI 全流程、实际卖家密钥匹配、真实签发/激活/重启后再次验证，以及逐款 CSV、数据持久化和备份恢复验收。未完成这些项目之前，不得向用户宣称已达到闲鱼正式上架标准。
- 当前 main 无未完成 PR。


## 2026-11-12 PR：合同人工复核历史与来源指纹（待 Windows CI）

- 独立分支：feat/contract-review-decision-ledger。
- 新增本地人工复核历史：识别草稿记录来源文件 SHA256、规则版本、风险明细 SHA256；用户填写人工结论、复核人和备注后，整批校验并追加到独立复核历史。
- 完全相同的复核内容重复导入会被拒绝；不同结论或备注作为新的复核历史保留。复核 CSV 导出对公式型文本进行转义。
- 合同工作区备份升级为 v3，纳入合同、履约节点、操作记录和人工复核历史；仍兼容 v1/v2 旧备份，恢复旧备份时复核历史清空。
- 新增 src/contract_review.py 与 tests/test_mainland_contract_review.py，覆盖来源/风险指纹、有效复核导入、重复导入拒绝、无效行原子拒绝、篡改风险明细检测、公式安全导出、历史恢复和旧版备份兼容。
- 更新合同助手中文说明书及 Windows EXE 矩阵测试任务。
- 本 PR 尚未获得 Windows Actions 结果；尚未合并、未进入 main 客户包。所有发布继续标记“待最终验收”。
- 本次没有读取、上传、生成、猜测、替换或轮换任何生产密钥。src/license.py 与配置公钥指纹不一致的问题仍独立保留。


## 2026-11-12 自动化复核：主线包验包与 PR #35

### 主线与 PR
- 当前 main HEAD：e04145fd4abeb5251ddb447bf345cad5e3221042。该提交只更新发布状态文档；最近一次 Mainland Windows EXE 构建所验证的源码树为 0a697def3173257bfbda8de8f51b2c1ba585632d。
- 本轮 open PR 查询：PR #35 Add persistent contract review decisions and evidence fingerprints（https://github.com/Ldc-12/Chatgpt-business-automatic/pull/35），分支 feat/contract-review-decision-ledger，尚未合并。
- PR #35 增加合同人工复核历史、来源文件和风险明细 SHA256、人工结论/复核人/备注、重复导入拒绝、v3 组合备份兼容、CSV 公式注入防护。PR Windows CI 尚未取得可核验 run/check 结果，不得合并或视为已交付。

### 已重新下载的 main 客户包（run #319）
- Mainland Windows EXE Actions：run #319（https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43013197801），head SHA 0a697def3173257bfbda8de8f51b2c1ba585632d；当前可访问的 job 列表为 22/22 success（21 个 Windows EXE 构建任务 + 1 个客户包任务），没有失败 job。已检查合同台账 job 日志：72 passed，冻结 EXE 自测 FROZEN_EXE_SELF_TEST_OK，退出码 0。
- 客户包 artifact mainland-phase1-customer-package ID 13851492463，351,390,188 bytes；下载后的外层 ZIP SHA256 8f34d0bd8c473305017235fa8ebbe0fe31a6a79ddc932853dbdb6673a5700e3f，CRC 通过。
- 内层 Phase1-Mainland-Windows-Tools.zip：351,290,633 bytes；SHA256 60ef8dccb0b43ce1a18ac9d68707b1bebf2ed48421282eddaebbb2de51bffc63；ZipFile.testzip() = None。48 个条目（46 文件、2 目录）：21 个 EXE（20 款业务工具 + 工具箱启动器）、21 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份分类套餐目录、1 份套餐说明。
- 内层 ZIP 的文件时间戳为 2026-11-11 19:37:58（中国标准时间）；客户包 artifact 创建时间 2026-11-11 19:38:13。
- Manifest artifact ID 13852150497；内容声明 bytes 351290633、SHA256 60ef8dccb0b43ce1a18ac9d68707b1bebf2ed48421282eddaebbb2de51bffc63、parts 19、part size 18MiB；与实际内层 ZIP 大小和 SHA256 完全一致。Manifest ZIP CRC 通过。
- 套餐说明包含 A 办公效率 5 款、B 门店经营 6 款、C 财务与交易 4 款、D 合同工程物业 3 款、E 客户与个人事务 2 款、F 全系列 20 款业务工具 + 工具箱启动器。建议价均为待市场验证价格，不是已验证成交价。

### ABE 与最新 run 查询限制
- 已检查 Autonomous Business Engine run #417（https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43013197776），head SHA 0a697def3173257bfbda8de8f51b2c1ba585632d；build/deploy 2/2 success，日志显示 255 passed，生成 12 个产品页面及 12 个闲鱼目录条目，Pages artifact ID 13850459272。
- GitHub 连接器的 fetch_commit_workflow_runs 仅返回 PR 事件运行，未提供仓库级最新 workflow runs 列表；对 main HEAD e04145f 查询返回空数组。ABE 工作流会在 main push 时运行，因此不能仅凭 run #417 断言它是当前最新 ABE run；本记录只称其为已检查的最近可核验 run，不猜测 run #418 或其他 run ID。run #319 是当前可列出 artifact 并下载核验的 main Windows EXE 构建。
- run #319 和 #417 的 job 列表均无失败项，因此没有失败 job log 可复核；已检查合同构建、客户包上传和 ABE build/deploy 日志。

### 授权与销售状态
- 重新核对的客户端 Ed25519 公钥 DER SHA256：B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741；配置公钥 DER SHA256：7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961，仍不一致。
- 未读取、上传、生成、猜测或替换卖家私钥/生产公钥。所有版本继续标记“待最终验收”；CI 自测不替代真实 Windows GUI 使用、卖家密钥匹配、授权签发、激活和重启后再次验证。


### PR #35 首轮 Windows 失败记录与修正
- PR Mainland Windows EXE run #321（https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43147915634）在合同台账 job 中执行 88 项相关测试：87 passed、1 failed。失败测试为 test_review_csv_export_escapes_spreadsheet_formulas，实际导出值为 "'@SUM(1,1)"，测试却要求保留复核备注前导空格 "'  @"。
- 根因是复核记录规范化阶段会 trim 备注空白；CSV 安全转义功能实际已正确在 @ 前添加单引号。已把测试断言修正为规范化后的真实输出，不改变数据或安全行为。
- run #321 其余部分因后续分支更新而出现 cancelled/in-progress，未形成完整 Windows 矩阵与客户包验收；不得把它标为成功。修正后的新一轮完整 PR 构建仍待验证。


## 2026-11-12 PR #35 合并及 main run #324 客户包复核

### PR #35 与失败修正
- PR [#35 Add persistent contract review decisions and evidence fingerprints](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/35) 已于 2026-11-12 03:40:05 UTC squash 合并；合并提交/main HEAD：`a143eff9300bd0c72462dda970f1210782381806`。
- PR Windows run #323：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43148141662)，22/22 jobs success；合同台账及相关测试 `88 passed`；冻结 EXE 自测 `FROZEN_EXE_SELF_TEST_OK`，退出码 0；客户包 job success。
- 失败记录保留：PR run #321 的合同测试 job #130949987889 曾出现 1 failed / 87 passed，失败是测试错误地要求保留规范化时会去除的备注前导空格；已检查原始日志并修正断言。run #321 其余部分因分支更新取消，不能算成功；run #323 是完整通过的验证。
- PR 候选客户包 artifact ID `13912818159`（351,393,253 bytes），已下载核验：外层 ZIP CRC 通过；内层 ZIP 351,293,772 bytes、SHA256 `688304e418c2e64a9adad32f2e56dd209fc5c6b6e6cf88351224603fcb8badcb`、CRC 通过，包含 21 个 EXE、21 份产品说明书及套餐文档。Manifest artifact ID `13912388916`，其字节数与 SHA256 与内层 ZIP 一致。该 PR artifact 只作为合并前候选验证，不代替 main artifact。

### 合并后 main Windows EXE run #324
- Mainland Windows EXE run #324：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43149731508)，head `a143eff9300bd0c72462dda970f1210782381806`，22/22 jobs success（21 个 EXE build jobs + 1 个客户包 job），无失败 job。
- 合同台账 job #130955816725：`88 passed in 1.93s`；冻结 EXE 自测日志出现 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`。其他 20 个产品/启动器 build jobs 和客户包 job 均 success。
- main 客户包 artifact `mainland-phase1-customer-package` ID `13913905235`，351,397,703 bytes；下载后的外层 ZIP SHA256 `058e0dad93adb69ee5b20bd9539a6e5d6283585572503d65cc133288164361f9`，CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：351,298,434 bytes；SHA256 `ce9f357dbf29f378a148131d3f4d4e03699b58dcc4ab13990323ddf655554cbf`；`ZipFile.testzip() = None`。48 个条目：21 个 EXE（20 款业务工具 + 工具箱启动器）、21 份产品说明书、1 份说明书索引、1 份大陆版 README、1 份分类套餐目录、1 份套餐说明 TXT。内层所有文件时间戳为 2026-11-12 11:42:18（中国标准时间）。
- Manifest artifact ID `13912769702`，784 bytes；声明内层 ZIP bytes `351298434`、SHA256 `ce9f357dbf29f378a148131d3f4d4e03699b58dcc4ab13990323ddf655554cbf`、parts `19`、part size `18MiB`；与实际下载内层 ZIP 完全一致，manifest ZIP CRC 通过。
- 分类套餐 artifact ID `13913047921`，336,712,197 bytes，外层 CRC 通过；包含 A–E 五个分类 ZIP 和目录。五个分类 ZIP 的 CRC 均通过，分别包含 A 5 EXE/5 说明书、B 6/6、C 4/4、D 3/3、E 2/2。分类建议售价仍仅是待市场验证的定价，不是已验证闲鱼成交价。

### Autonomous Business Engine run #420
- ABE run #420：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43149731535)，head 同为 `a143eff9300bd0c72462dda970f1210782381806`，build/deploy 2/2 success；测试 `271 passed`。
- product_factory 生成 12 个 live-checkout 产品页，xianyu_factory 生成 12 个闲鱼目录条目；Pages artifact ID `13913356649`，47,758 bytes，已下载并检查 ZIP CRC。Pages TAR 内有 17 个产品页面/产品 JSON、12 个交付页和 12 个闲鱼商品目录条目。
- ABE 构建日志中一次实时 API 请求返回 HTTP 502，系统按既有 fallback 继续完成构建并部署成功；此 run 的成功不代表该次外部 API 请求成功。

### 当前发布状态
- PR #35 已合并；main 的 Windows EXE 构建和客户包、manifest、分类 ZIP 均已完成下载与内容核验。
- **仍为“待最终验收”，不能宣布正式上架。** CI 冻结 EXE 非交互启动/退出码自测不等同于用户真实 Windows 桌面 GUI 全流程验收。卖家公钥指纹不一致问题仍未解决：`src/license.py` 内嵌公钥 DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`，配置文件 DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。没有读取、上传、生成、猜测、替换或轮换任何生产私钥/公钥；真实卖家密钥匹配、Windows 授权签发/激活/退出重启后再次验证，以及逐款真实 GUI/数据流程验收仍未完成。
- 后续功能分支 `feat/contract-review-version-diff` 正在增加同一合同、同一规则版本下的风险命中版本对比；该分支尚未建立 PR，尚未通过 Mainland Windows EXE 矩阵，不属于当前 main 客户包。

## 2026-11-12 main run #327 最新客户包复核与本轮自动化记录

### 当前 main 与开放 PR
- main HEAD：`73e1b5485eab5eb70790e10370d41775a62af3ec`，提交时间 2026-11-12 11:59:22（UTC），提交内容为合同复核版本间风险变化对比；本次检查开放 PR 为 0。
- Mainland Windows EXE run #327：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43151795927)，head 与 main HEAD 一致，22/22 jobs success（21 个 Windows 产品/启动器构建 + 1 个客户套餐 job），无失败 job。
- 合同台账 job #130962475038：`94 passed in 2.21s`；冻结 EXE 日志含 `FROZEN_EXE_SELF_TEST_OK: process exited with code 0.`。本次矩阵的 purchase-compare、food-batch 等产品 job 的自动回归测试、源码自测、EXE 构建和冻结 EXE 自测均 success。
- 近期失败记录：run #320（job #130948750253）及 run #321（job #130949987889）的合同台账测试因断言错误失败。日志实际输出复核备注规范化后的 `'@SUM(1,1)`，旧测试却要求保留已被 normalize 去除的前导空格 `'  @`；这是测试预期错误，不是 CSV 公式转义失效。修正后的 PR #35 run #323、main run #324 及本次 run #327 均通过。run #321 其余 jobs 因分支更新取消，不将其记为成功。

### 最新 main 客户包（run #327，已实际下载核验）
- 客户包 artifact `mainland-phase1-customer-package` ID：`13914635619`，外层 artifact ZIP 351,395,008 bytes，SHA256 `99b0e3add2af1140cad709e5ee230175e8d1757086672df894676950e6b5f33f`。
- 已下载外层 ZIP 并解出内层 `Phase1-Mainland-Windows-Tools.zip`：351,296,009 bytes，SHA256 `f8e8bed56ccda9fde43fba27c1e5569164f6dbe174d53b2f339d79627b81b066`；外层与内层 `ZipFile.testzip() = None`。
- 内层 ZIP 共 48 个条目（46 个文件、2 个目录）：21 个 EXE（20 款业务软件 + 1 个工具箱启动器）、21 份逐款中文产品说明书、1 份说明书索引 README、1 份大陆版 README、1 份分类套餐目录、1 份套餐说明 TXT。所有内层文件时间戳为 2026-11-12 12:01:46（中国标准时间）。
- Manifest artifact ID：`13914745235`，783 bytes；声明内层 ZIP 字节数 351,296,009、SHA256 `f8e8bed56ccda9fde43fba27c1e5569164f6dbe174d53b2f339d79627b81b066`、分片数 19、分片大小 18 MiB；与实际下载文件的字节数及 SHA256 完全一致。
- 分类套餐 artifact ID：`13914735179`，336,707,621 bytes，ZIP CRC 通过；包含 A–E 五个分类 ZIP 和目录。系列分别为办公效率 5 款、门店经营 6 款、财务与交易 4 款、合同工程物业 3 款、客户与个人事务 2 款。建议售价仍只是待市场验证价格。
- 最新客户包的实际下载、文件清单、EXE 数量、逐款说明书数量、套餐说明、manifest 和时间戳均已核验；不以历史 artifact 替代本次 main 包。

### Autonomous Business Engine
- 最新 scheduled run #422：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43173738158)，head SHA 与 main HEAD 一致，build/deploy 2/2 success。
- build job #131032897008：`277 passed in 2.17s`；product_factory 与 xianyu_factory 均执行成功。deploy job #131033085941 success。
- Pages artifact ID：`13923630831`，47,761 bytes，已下载；ZIP CRC 通过，内部 tar 包含 198 个条目。该引擎产物与大陆 Windows EXE 客户包是不同交付物，不可混为一谈。

### 本轮新增的待验证 PR
- PR #37：[Make contract backup exports atomic and failure-safe](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/37)，分支 `fix/atomic-contract-backup-20261112`，head `c3e579ae5ce20ca673bad200f486bd4229c5f1d8`，尚未合并。
- 改动：合同工作区 JSON 备份改为同目录临时文件写入、flush/fsync 后原子替换；失败时保留旧备份并清理临时文件；自动创建不存在的目标目录；新增两项回归测试并更新中文说明书。必须等 PR #37 的完整 Windows 矩阵、冻结 EXE 自测及客户包 job 全部通过后才可合并。

### 授权与最终验收
- 客户包仍标记为“待最终验收”，不是已完成真实 Windows 授权激活的正式销售包。
- 客户端内嵌公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置公钥 DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不一致。
- 未读取、上传、生成、猜测、替换或轮换生产私钥/公钥。真实卖家密钥匹配、真实 Windows 签发/激活/退出后重启复验和逐款 GUI/数据流程验收仍未完成。


## 2026-11-12 main run #329 最新客户包核验与合同 CSV 导出加固计划

### 主线、PR 与 Windows / ABE 工作流
- run #329 验证时 main HEAD 为 `009a10866f4ebafdac85b3c4054569da7f586e0b`（PR #37 合并提交）；之后发布记录文档提交为 `96c3d636159d399b87d98173d709e26bc7db2b09`，PR #39 合并后当前 main HEAD 为 `c6fbf73e3d5652a349a9e243f9088be8a7f2b82d`；当前 open PR：0。
- PR [#37 Make contract backup exports atomic and failure-safe](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/37) 已合并，merge commit 为 `009a10866f4ebafdac85b3c4054569da7f586e0b`。改动为合同工作区备份先写同目录临时文件、flush/fsync 后原子替换，替换失败保留旧备份并清理临时文件；自动创建目标目录；新增失败回归与嵌套目录回归，并更新中文说明书。
- PR #37 的 Mainland Windows EXE run #328：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43207387705)，完整矩阵及客户包 job 均成功；合并后的 main Mainland Windows EXE run #329：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43208567963)，22/22 jobs success（21 个产品/启动器 Windows 构建 + 1 个客户包任务），无失败 job。
- main run #329 合同台账 job #131149912057：合同台账、合同文件解析、人工复核、风险版本对比、授权和套餐相关测试 `96 passed in 2.94s`；冻结 EXE 日志出现 `FROZEN_EXE_SELF_TEST_OK`，进程退出码 0。客户包上传 job #131150980460 成功。
- Autonomous Business Engine run #424：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43208567925)，build/deploy 2/2 success；build job #131149911317 的测试为 `279 passed in 2.40s`；日志明确显示 product_factory 生成 12 个 Stripe checkout 产品页面、xianyu_factory 生成 12 个闲鱼目录条目。Pages artifact ID `13938573628`，47,803 bytes；下载后 ZIP CRC 通过，内部 TAR 共 198 个条目。
- 近期失败日志复核：Windows run #320 的合同台账 job #130948750253 曾为 1 failed / 86 passed。唯一失败是测试断言要求复核备注保留 normalize 已去除的前导空格（期望 `'  @`，实际安全导出为 `'@SUM(1,1)`）；这是测试预期错误，已修正，后续 PR #35 run #323、main run #324、#327、#329 均通过。run #320 的客户包 job 因该测试失败而 skipped；不把该 run 记为成功，也没有把旧失败包当作交付包。
- 本轮没有失败的最新 main #329 或 ABE #424 job；其余 job 均为 success，因此没有需要重跑的失败 job。

### 最新 main 客户包（run #329，已实际下载与核验）
- Artifact：`mainland-phase1-customer-package`，ID `13940062530`，351,403,678 bytes；外层 ZIP SHA256 `0c4abc9e372fbd7a32eae9573db57acb3eb3855cd0bcd292cd46d17386798ac8`，`ZipFile.testzip() = None`。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：351,304,242 bytes；SHA256 `7e71ac5c258ac2e5ce50e6d2374da7d4ba562deabd30efdd36502bef1b4bfc87`；内层 ZIP CRC 通过。
- 内层 ZIP 共 48 个条目（46 个文件、2 个目录）：21 个 EXE（20 款业务工具 + 1 个启动器）、21 份逐款中文说明书，另有说明书索引、分类套餐目录、套餐说明 TXT 和大陆版 README。内层文件时间戳为 2026-11-12 11:25:00 UTC（北京时间 19:25:00）；artifact 创建时间 11:25:16 UTC（北京时间 19:25:16）。
- Manifest artifact `mainland-phase1-package-manifest` ID `13939862606`，781 bytes；声明内层 ZIP 为 351,304,242 bytes、SHA256 `7e71ac5c258ac2e5ce50e6d2374da7d4ba562deabd30efdd36502bef1b4bfc87`、19 个分片、每片 18 MiB；与实际下载内层 ZIP 的字节数和 SHA256 完全一致。Manifest ZIP CRC 通过。
- 分类套餐 artifact `mainland-phase1-series-packages` ID `13940552095`，336,716,198 bytes；外层 ZIP CRC 通过，含 A–E 五个分类 ZIP 和目录。逐包 CRC 均通过：A 办公效率 5 EXE/5 份说明书；B 门店经营 6/6；C 财务与交易 4/4；D 合同工程物业 3/3；E 客户与个人事务 2/2。建议价格仍为待市场验证价格，不是实际成交数据。
- 客户包、manifest、分类套餐均为 run #329 当前 main 产物，已真实下载检查；没有使用 run #319 或其他历史包替代最新包。

### PR #39 合同 CSV 导出原子写入（已合并）
- PR [#39 Make contract CSV exports atomic and failure-safe](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/39) 已于 2026-11-12 合并；merge commit `c6fbf73e3d5652a349a9e243f9088be8a7f2b82d`。
- 合同 CSV 现在先在内存完整生成，保留 UTF-8 BOM 与公式型文本安全前缀，再通过同目录临时文件、flush/fsync 和原子替换写出。写入或替换失败时原 CSV 保留，临时文件清理。
- 新增两项回归：模拟替换失败时原 CSV 不变且无残留临时文件；成功导出包含 BOM 且 `=1+1` 变为安全文本 `'=1+1`。中文说明书同步更新。
- PR #39 的最终 Mainland Windows EXE run #331：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43212640842)，22/22 jobs success；合同台账 job #131164070219 为 `98 passed in 2.23s`，冻结 EXE 自测 `FROZEN_EXE_SELF_TEST_OK`，退出码 0。候选包 artifact ID `13942132291` 已下载核验：21 EXE、21 份逐款说明书、48 个条目，CRC 通过；manifest artifact ID `13942521798` 与候选包 SHA256/字节数一致。
- PR #39 首轮 run #330 的合同台账 job #131163457590 出现 1 failed / 97 passed；失败是新增测试把 BOM 断言写成了反斜杠文本，导致误判。已改为直接检查字节 `EF BB BF`，最终 run #331 22/22 通过后才合并。run #330 其余 job 被新提交取消，不记为成功。
- 当前代码改动已进入 main，不能再把 PR #39 标记为待合并。

### 授权与销售验收（仍未解除）
- `src/license.py` 内嵌 Ed25519 公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，仍不一致。
- 本轮没有读取、上传、生成、猜测、替换或轮换任何生产私钥/公钥；卖家私钥仍不在仓库。授权代码侧路径、产品 ID 和签名验证可继续测试，但生产密钥不得臆造。
- **客户包仍标记“待最终验收”，不是可正式销售版。** 尚未完成可信 Windows 设备上的卖家公钥匹配、真实授权签发/激活、退出重启后复验，以及逐款 GUI 和数据流程验收。最终只需用户在可信 Windows 电脑本地导出公钥 PEM 或 SHA256 指纹供比对，绝不需要私钥。


## 2026-11-12 PR #39 合并后 main run #332 最新客户包核验

### 主线与 Windows EXE
- 当前 main HEAD：`c6fbf73e3d5652a349a9e243f9088be8a7f2b82d`；当前 open PR：0。
- Mainland Windows EXE run #332：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43213307901)，head SHA 与 main 一致，22/22 jobs success（21 个 Windows 产品/启动器构建 + 1 个客户包 job），无失败 job。
- 合同台账 job #131166127483：`98 passed in 2.32s`；冻结 EXE 自测 `FROZEN_EXE_SELF_TEST_OK`，退出码 0。CSV 导出原子写入回归已包含在这 98 项测试中。
- PR #39 run #331 与合并后 main run #332 均完整通过。main run #332 是本记录当前最新正式客户包来源。

### 最新 main 客户包（run #332，已实际下载与核验）
- Artifact `mainland-phase1-customer-package` ID `13942960955`，351,393,535 bytes；外层 ZIP SHA256 `588341643bdca9b17c8d7e13019023e15cd0f0d899f688505e351659afb2d381`，`ZipFile.testzip() = None`。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：351,294,521 bytes；SHA256 `9edf07de814526df45ffb6ebdf71eba6652e98ab6c18f50e70b7326accac4e93`；内层 ZIP CRC 通过。
- 内层 ZIP 48 个条目（46 个文件、2 个目录）：21 个 EXE（20 款业务工具 + 工具箱启动器）、21 份逐款中文说明书、1 份说明书索引、1 份大陆版 README、1 份分类套餐目录、1 份套餐说明 TXT。内层文件时间戳为 2026-11-12 11:58:24 UTC（北京时间 19:58:24）；artifact 创建时间 11:58:48 UTC（北京时间 19:58:48）。
- Manifest artifact ID `13942831110`，784 bytes；声明内层 ZIP 为 351,294,521 bytes、SHA256 `9edf07de814526df45ffb6ebdf71eba6652e98ab6c18f50e70b7326accac4e93`、19 个分片、每片 18 MiB；与实际下载文件的字节数和 SHA256 完全一致，manifest ZIP CRC 通过。
- 分类套餐 artifact `mainland-phase1-series-packages` ID `13941693873`，336,707,514 bytes；外层 CRC 通过，五个分类 ZIP 均 CRC 通过并逐一检查：A 办公效率 5 EXE/5 说明书；B 门店经营 6/6；C 财务与交易 4/4；D 合同工程物业 3/3；E 客户与个人事务 2/2。套餐说明中的建议价 A–D 各 29.9 元、E 19.9 元、F 全系列 39.9 元，明确注明“待市场验证”，不是实际成交数据。

### 最新 Autonomous Business Engine
- ABE run #426：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43213307783)，build/deploy 2/2 success；build job #131166125929 测试 `281 passed in 2.28s`，生成 12 个 Stripe checkout 产品页面和 12 个闲鱼目录条目。
- Pages artifact ID `13941723312`，47,768 bytes；已下载核验，外层 ZIP CRC 通过，内部 TAR 198 个条目，其中 17 个 product.json、12 个闲鱼 listing.txt、12 个交付页面。
- ABE 构建日志有一次实时外部 API HTTP 502，按现有 fallback 继续完成构建和部署；因此 workflow success 不代表该次外部 API 请求成功。ABE run #425（前一轮文档提交触发）也为 2/2 success、279 passed，并出现相同 fallback 记录。

### 当前授权与销售状态
- 生产公钥不一致问题未改变：客户端内嵌公钥 DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置公钥 DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。
- 未读取、上传、生成、猜测、替换或轮换生产私钥/公钥。客户包仍为 **待最终验收**，不是可正式销售版；真实 Windows GUI、卖家公钥匹配、签发/激活和退出重启后复验尚未完成。

## 2026-11-13 PR #40 合并与 main run #350 客户包核验

### 主线、PR 与失败记录
- PR [#40 Add offline food safety inspection and corrective-action closure assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/40) 已合并，squash merge commit：`2b5a8e85c6eaf858184029e55e1c6fa67e381633`。合并后 main HEAD 与该提交一致；当前 open PR：0。
- PR #40 最新候选 head：`f43fb02da9544c62a9023485a10eaa417f513204`；Mainland Windows EXE run #349：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43362609854)，23/23 jobs success（22 个产品/启动器 Windows 构建 + 1 个客户包任务）。门店食品安全巡检 job #131681124695：`73 passed`，源码自测 `SELF_TEST_OK`，冻结 EXE 自测 `FROZEN_EXE_SELF_TEST_OK`，退出码 0；客户包预上传检查和上传后重新下载复检均通过。
- PR #40 早期 run #342 中多个产品 job 因同一个共享测试夹具错误失败。失败日志定位到 `tests/test_mainland_package_inspection.py:48`：断言引用未定义变量 `include_series`，报 `NameError`；食品安全 job 为 1 failed / 67 passed，文件整理 job 为 1 failed / 50 passed。修正测试后，run #349 完整通过才合并。run #341 没有生成 job；run #347/#348 是分支更新后取消的旧矩阵，不计为通过。
- PR #40 新增离线“门店食品安全巡检与整改闭环助手”：17 项版本化清单、风险加权内部管理分、同门店同规则 90 天重复问题识别、责任人/整改期限约束、整改复查闭环、哈希链审计、多门店风险报表、CSV 导入导出、原子写入和备份恢复；新增独立中文说明书、启动器入口、授权路径测试及 ZIP 预上传检查器。它不依赖 VPN、ChatGPT 或外部 AI；清单及分数仅供内部管理，不是监管合规结论。
- PR #40 候选 artifact ID `14009157370` 曾下载核验，但它是 PR 候选包，不作为 main 当前交付来源。合并后的 main 客户包以下以 run #350 为唯一当前来源。

### 合并后 main Mainland Windows EXE run #350
- [Mainland Windows EXE run #350](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43415683885)，head SHA `2b5a8e85c6eaf858184029e55e1c6fa67e381633`，23/23 jobs success（22 个产品/启动器构建 + 1 个客户交付包任务），无失败 job。
- 食品安全巡检 job #131852856512：`73 passed in 1.63s`；源码自测 `SELF_TEST_OK`；冻结 EXE 自测 `FROZEN_EXE_SELF_TEST_OK`，退出码 0。其 Windows 独立 EXE artifact ID `14030818767`。
- 客户包 job #131853769287：分类套餐构建、客户 ZIP 检查、上传、重新下载、复检、分片和 manifest 生成均 success。日志两次出现 `MAINLAND_PACKAGE_INSPECTION_OK`，上传后重下载复检得到相同的内层 SHA256。
- 最新 main 客户包 artifact `mainland-phase1-customer-package` ID `14031796993`，366,196,186 bytes；外层 ZIP SHA256 `911aa3f4504ede772d8a30cf89b65d0188af521f07b9ba8f82934e221b81960a`，CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：366,091,032 bytes；SHA256 `a8fd43c910b8f618f242f0cd55a542c630dcd4411c582873bbd92c14ac5ef629`；ZIP CRC 通过。
- 内层共 50 个条目（48 个文件、2 个目录）：22 个 EXE（21 款业务软件 + 工具箱启动器）、22 份逐款中文说明书、1 份说明书索引、1 份大陆版 README、1 份分类套餐目录、1 份套餐说明 TXT、1 份客户包 inspection JSON。全部内层文件时间戳为 2026-11-13 11:18:42 UTC（北京时间 19:18:42）；artifact 创建时间 11:19:00 UTC（北京时间 19:19:00）。
- inspection JSON 确认 EXE=22、manual=22、entry_count=50、CRC passed；包含 A–F 六个套餐说明，价格均标注为待市场验证建议价。F 为 21 款业务软件 + 启动器的完整客户包，不是额外第六个分类 ZIP。
- Manifest artifact ID `14031348882`，2,567 bytes；声明内层 ZIP 为 366,091,032 bytes、SHA256 `a8fd43c910b8f618f242f0cd55a542c630dcd4411c582873bbd92c14ac5ef629`、20 个分片、每片 18 MiB；与下载内层包字节数及 SHA256 完全一致。Manifest ZIP CRC 通过。
- 分类套餐 artifact ID `14032355108`，351,512,109 bytes；外层 ZIP CRC 通过。五个分类 ZIP 均单独解压核验且 CRC 通过：A 办公效率 5 EXE/5 说明书；B 门店经营 7/7；C 财务与交易 4/4；D 合同工程物业 3/3；E 客户与个人事务 2/2。分类目录和套餐说明均包含新增食品安全巡检工具；F 完整包包含全部 21 款业务工具和启动器。
- 客户包、manifest、分类套餐均为合并后 main run #350 的真实 artifact，已下载、核对 ZIP 文件列表、CRC、EXE/说明书数量、套餐说明、文件时间戳和 SHA256；未使用 PR 候选包或历史包替代。

### 合并后 Autonomous Business Engine run #430
- [ABE run #430](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43415683925)，head SHA 与 main 一致，build/deploy 2/2 success。
- build job #131852855648：`317 passed in 2.43s`；Pages artifact ID `14031985656`，47,764 bytes；已下载核验，外层 ZIP CRC 通过，内部 TAR 198 个条目，包含 17 个 product.json 和 12 个闲鱼 listing.txt。
- 本轮机会数据实时请求返回 HTTP 502，日志明确为 `fallback: HTTPError`，引擎使用已有 fallback 数据完成后续产品页构建和部署；因此 ABE workflow success 不代表实时 API 请求成功。deploy job #131853002289 已报告 Pages deployment success。

### 授权与销售验收
- 客户端内嵌 Ed25519 公钥 DER SHA256 仍为 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置公钥 DER SHA256 仍为 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`，两者不一致。
- 本轮没有读取、上传、生成、猜测、替换或轮换任何生产私钥/公钥。卖家私钥不在仓库。
- **最新 main 客户包仍为“待最终验收”，不是可正式销售版。** CI 的冻结 EXE 自测不等同于用户真实 Windows GUI、真实授权签发/激活和退出重启后复验。还需在可信 Windows 电脑用本机原有卖家私钥导出公钥 PEM 或 SHA256 指纹供比对；只需要公钥或指纹，绝不上传私钥。

## 2026-11-13 PR #41 Windows ZIP 路径安全加固与 main run #355

### PR #41：客户 ZIP Windows 路径碰撞防护
- PR [#41 Harden customer ZIP inspection for Windows path collisions](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/41) 已合并，squash merge commit：`b82904efb6fff98c4b20a37e7b54ecd9e8919dd0`（本节对应的软件代码发布提交）；当前 open PR：0。随后 RELEASE_STATUS 文档提交另行更新，不改变本次 EXE 内容。
- 变更文件：`tools/inspect_mainland_package.py`、`tests/test_mainland_package_inspection.py`。检查器现在基于 ZIP 原始成员名校验，拒绝盘符路径、NTFS ADS、Windows 保留设备名、尾随点/空格、反斜杠路径、符号链接和特殊文件；重复路径按 Unicode NFC + casefold 检测，避免 Windows 大小写/Unicode 归一化碰撞。
- PR #41 最终候选 head `61148c74d7ded66e760c52be3c874a676258159c` 的 Windows run #354：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43417107641)，23/23 jobs success（22 个产品/启动器构建 + 1 个客户包任务）；客户包检查、上传、重新下载及复检全部通过。食品安全巡检 job #131857668336：`81 passed in 1.72s`，源码自测 `SELF_TEST_OK`，冻结 EXE 自测 `FROZEN_EXE_SELF_TEST_OK`，退出码 0。
- PR #41 的失败修复记录：run #351 的 11 个产品 job 因检查器重构时误删仍被使用的 `names` 列表而报 `NameError: names is not defined`；恢复名称列表后继续验证。run #353 的 22 个产品 job 因 Windows Python 的 `zipfile.ZipInfo.filename` 在读取时会把反斜杠归一化为正斜杠，普通 `writestr` 测试没有保留原始反斜杠而未触发拒绝逻辑；修正为检查 `orig_filename`，并通过修改 ZIP local/central header 构造真实反斜杠归档回归测试。run #352 是更新提交后取消的旧矩阵。最终 run #354 完整通过后才合并。
- PR #41 候选包 artifact ID `14032407221` 属于 PR 分支，不作为当前 main 客户包来源。

### 合并后 main Mainland Windows EXE run #355
- [Mainland Windows EXE run #355](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43417597085)，head SHA `b82904efb6fff98c4b20a37e7b54ecd9e8919dd0`，23/23 jobs success（22 个产品/启动器构建 + 1 个客户交付包任务），无失败 job。
- 食品安全巡检 job #131859327520：`81 passed in 1.58s`；源码自测 `SELF_TEST_OK`；冻结 EXE 自测 `FROZEN_EXE_SELF_TEST_OK`，退出码 0。该软件 EXE artifact ID `14032966197`。
- 客户包 job #131860225939：五个分类包构建、客户 ZIP 检查、上传、重新下载、重新校验、分片和 manifest 全部 success。新 Windows 路径检查器已在真实 22-EXE 客户包上运行通过。
- 最新 main 客户包 artifact `mainland-phase1-customer-package` ID `14032577421`，366,204,051 bytes；外层 ZIP SHA256 `d35ec0048ad794e714d5570d05e8ccde8845a1e19e8483b0538d0c2687a613a0`，CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：366,098,667 bytes；SHA256 `497507467d2855d7b688042feac461db7bdb0affdaad6870ca2e780dda6b6a6c`；ZIP CRC 通过。
- 内层 50 个条目（48 个文件、2 个目录）：22 个 EXE（21 款业务软件 + 工具箱启动器）、22 份逐款中文说明书、1 份说明书索引、1 份大陆版 README、1 份分类套餐目录、1 份套餐说明 TXT、1 份 inspection JSON。全部内层文件时间戳为 2026-11-13 11:32:54 UTC（北京时间 19:32:54）；artifact 创建时间 11:33:13 UTC（北京时间 19:33:13）。
- inspection JSON 确认 EXE=22、manual=22、entry_count=50、CRC passed；包含 A–F 六个套餐说明。F 为 21 款业务软件 + 启动器的完整客户包，不是额外分类 ZIP。
- Manifest artifact ID `14032906169`，2,564 bytes；声明内层 ZIP 为 366,098,667 bytes、SHA256 `497507467d2855d7b688042feac461db7bdb0affdaad6870ca2e780dda6b6a6c`、20 个分片、每片 18 MiB；与实际下载内层包字节数和 SHA256 完全一致，manifest ZIP CRC 通过。
- 分类套餐 artifact ID `14033190905`，351,516,921 bytes；外层 ZIP CRC 通过，五个分类 ZIP 均 CRC 通过并逐一核验：A 办公效率 5 EXE/5 说明书；B 门店经营 7/7；C 财务与交易 4/4；D 合同工程物业 3/3；E 客户与个人事务 2/2。B 系列已包含食品安全巡检工具。价格仍是待市场验证建议价，不是成交数据。
- 本轮三份最新 main 文件均已真实下载并核验：客户包、manifest、五个分类套餐；没有用 PR 候选包或历史包冒充最新 main。

### 最新 Autonomous Business Engine run #432
- [ABE run #432](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43417597116)，head SHA 与 main 一致，build/deploy 2/2 success。
- build job #131859325838：`325 passed in 2.22s`；生成 12 个 Stripe 产品页和 12 个闲鱼目录条目；本次 `error: null`，未触发外部 API fallback。
- Pages artifact ID `14033050972`，47,778 bytes；已下载核验，外层 ZIP CRC 通过，内部 TAR 198 个条目，其中 17 个 product.json、12 个闲鱼 listing.txt；deploy job 成功。

### 文档提交触发的最新 Autonomous Business Engine run #433
- [ABE run #433](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/43418203059)，head SHA `86551c1797ad97520a3e5286d0317501f756dd8f`，build/deploy 2/2 success。
- build job #131861313381：`325 passed in 1.86s`，生成 12 个产品页面和 12 个闲鱼目录条目；`error: null`，没有外部 API fallback。
- Pages artifact ID `14032637487`，47,775 bytes；已下载核验，ZIP CRC 通过，内部 TAR 198 个条目、17 个 product.json、12 个 listing.txt；deploy success。


## 2026-11-17 main run #430 客户包复核、PR #75 二手定价工具候选验收

### 当前主线与未完成 PR
- 当前 main HEAD：`1aff73c9534f495064824fcf71d8af2fff1e37d9`（提交说明：Add offline Xianyu order profit and after-sales assistant）。
- PR [#75 Add offline Xianyu second-hand pricing and negotiation assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/75) 已合并，squash merge commit：`b26c92c7531593ec294de9f84cb45308a3b47cb9`；合并前 head `5c18230c4dbdeaa085d17873e22dbc8f2b9f2216`。当前 open PR：0。
- PR #75（现已合并）新增离线“闲鱼二手商品定价与议价助手”：规则集 `XY-USED-PRICE-2026.11`，按品类/使用月数/成色给出透明估值；可选手工输入同类成交中位价，模型估值 40% + 手工样本 60%；把购入成本、整备、包装运费、售后预留、平台固定费、费率和目标利润计入最低接受价，再按议价空间给建议标价。支持本地 JSON 持久化、CSV 导入导出、SHA256 备份恢复、上架文案复制。规则系数仅为可解释的初始参考，不是闲鱼官方估价、实时行情或成交保证；不登录闲鱼、不抓取、不自动发布、不连接外部 AI。
- PR #75 Windows 候选 run #434：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44075602983)，29/29 jobs success（28 款业务工具 + 工具箱启动器构建及客户包 job）；新定价工具 job #134012720315：`103 passed in 2.16s`、`SELF_TEST_OK`、`FROZEN_EXE_SELF_TEST_OK`，退出码 0。客户包 job #134013958151 完成预上传检查、上传、重新下载和复检，日志有两次 `MAINLAND_PACKAGE_INSPECTION_OK`，重下载 SHA256 与上传值一致；分片检查 `MAINLAND_PACKAGE_CHUNKING_OK parts=23 bytes=469617838`。
- PR #75 候选客户包 artifact ID `14324712085`（469,752,344 bytes）；内层 ZIP 469,617,838 bytes，SHA256 `7182d4eec2e225fa0728d3571e8c4b844f99755a1735dafdac008a2dce71533b`，CRC 通过；64 个条目（62 个文件、2 个目录），29 个 EXE（28 款业务工具 + 启动器）、29 份逐款中文说明书（含工具箱说明书），另有说明书索引、README、分类目录、套餐说明和 inspection JSON。Manifest artifact `14324806883`；分类套餐 artifact `14325211527`，A/B/C/D/E 分别 5/9/7/4/3 款，每包 CRC 通过。候选套餐目录已把原来 C 系列重复的“闲鱼订单利润与售后成本核算助手”更正为新增的“闲鱼二手商品定价与议价助手”。
- PR #75 的产品、测试、说明书、启动器入口、产品 ID/授权路径和套餐计数已合并进入 main。artifact `14324712085` 仍是合并前的 PR 候选包，不是合并后 main 正式包；合并后应以 run #435 的新 main 客户包为准。

### PR #75 前序失败记录与修复结果
- run #431（PR #75 较早提交）失败日志定位到共享测试 `tests/test_mainland_packaging.py::test_every_standalone_delivery_zip_has_its_matching_chinese_manual`：新增说明书后实际数量为 29，旧断言仍写 28（1 failed / 79 passed）。PR #75 已更新相关期望数量；最终 run #434 29/29 jobs success。
- run #427 的共享客户包检查测试夹具仍构造 26 个 EXE，却以 28 个为预期，导致 `EXE 数量不符：期望 28，实际 26`，后续错误匹配断言也随之失败。PR #75 更新了包装/检查器测试夹具，最终候选包重新检查通过。
- run #425 的闲鱼订单利润工具曾有回归：`test_repeated_same_sku_lines_in_one_order_count_once` 断言 60.00，实际 40.00。后续修复已进入 main；合并后 main run #430 的该产品 job #133799291962 为 `97 passed in 0.90s`，源码自测及冻结 EXE 自测均通过。

### 最新 main Mainland Windows EXE run #430（当前唯一 main 客户包来源）
- [Mainland Windows EXE run #430](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44011488966)，head SHA 与 main 一致，29/29 jobs success（28 个 EXE 构建 job + 1 个客户交付包 job），无失败 job。
- 供应商应付账龄 job #133799291614：`108 passed in 4.38s`，冻结 EXE 自测成功；闲鱼订单利润 job #133799291962：`97 passed in 0.90s`，源码与冻结 EXE 自测成功。客户包 job #133800372927 的预上传检查、上传、重下载、CRC/SHA256 复检及分片生成均成功；上传后重下载 SHA256 与上传值一致，`MAINLAND_PACKAGE_INSPECTION_OK` 两次出现，`MAINLAND_PACKAGE_CHUNKING_OK parts=22 bytes=454846142`。
- 最新 main 客户包 artifact `mainland-phase1-customer-package` ID `14296648036`，454,976,893 bytes；外层 ZIP SHA256 `26edbe64e06ec62583194f4bc5551d77df63bc5aea3e42fe6c3d281b2c1c097a`，ZIP CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：454,846,142 bytes；SHA256 `8a51f6cb8ff0ef509e010791dd0dfb58dfd65b6ac3cf98e2e7f149571b512200`；内层 ZIP CRC 通过，62 个条目（60 个文件、2 个目录），28 个 EXE（27 款业务工具 + 工具箱启动器）、28 份逐款中文说明书，另有 1 份说明书索引、1 份 README、1 份分类套餐目录、1 份套餐说明和 1 份 inspection JSON。内层文件时间戳统一为 2026-11-17 03:40:50 UTC（北京时间 11:40:50）；artifact 创建时间 03:41:14 UTC（北京时间 11:41:14）。
- Manifest artifact ID `14297675001`，2,499 bytes；声明内层 ZIP 为 454,846,142 bytes、SHA256 `8a51f6cb8ff0ef509e010791dd0dfb58dfd65b6ac3cf98e2e7f149571b512200`、CRC passed、62 entries、28 EXE、28 manuals，与下载文件一致。
- 分类套餐 artifact ID `14297221083`，440,297,238 bytes；外层 CRC 通过，五个系列 ZIP 均已单独解压检查并 CRC 通过：A 办公效率 5 EXE/5 说明书；B 门店经营 9/9；C 财务与交易 6/6；D 合同工程物业 4/4；E 客户与个人事务 3/3。建议价仍是待市场验证价格，不是成交数据。
- **发现一个已知目录文案缺陷：**当前 main 客户包中的 `package/分类套餐目录.md`，C 系列清单重复列出“闲鱼订单利润与售后成本核算助手”，而没有正确列出六款中的唯一项；C 系列实际 ZIP 本身为 6 款且 CRC 正常。PR #75 已修正文案并把新增二手定价工具纳入 C 系列；需待 PR #75 合并后重新生成 main 客户包，才能让主包目录与真实套餐一致。不得用 PR 候选包替代当前 main 包。

### 最新 Autonomous Business Engine run #473
- [ABE run #473](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44042667124)，main HEAD `1aff73c9534f495064824fcf71d8af2fff1e37d9`，build/deploy 2/2 success。
- build job #133900749787：`542 passed in 3.46s`，机会数据字段 `error: null`，未触发外部 API fallback。Pages artifact ID `14309902533`，47,785 bytes；已下载核验，ZIP CRC 通过，内部 TAR 198 个条目，其中 17 个 `product.json`、12 个 `listing.txt`；deploy job #133900903850 成功。

### 授权与销售验收（仍未解除）
- 当前 main 的 `src/license.py` 内嵌 Ed25519 公钥与 `config/mainland_license_public_key.pem` 仍不同：内嵌公钥 DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；配置公钥 DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。
- 未读取、上传、猜测、生成、替换或轮换任何生产私钥/公钥。PR #75 只新增产品路径和测试，不改生产密钥。
- **当前 main 客户包及 PR #75 候选包均为“待最终验收”，不是可正式销售版。**还未在可信真实 Windows 电脑完成卖家公钥匹配、真实授权签发/激活、退出重启后复验，以及逐款 GUI/数据流程验收。最终只需用户在可信 Windows 电脑用本机原有私钥导出公钥 PEM 或 SHA256 指纹供比对；绝不上传私钥。


### PR #75 合并后 main 构建状态（2026-11-17 19:49 北京时间）
- PR #75 已以 squash merge 合入 main，merge commit `b26c92c7531593ec294de9f84cb45308a3b47cb9`；当前 open PR：0。
- 合并触发 Mainland Windows EXE run #435：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44077302010)，head SHA 为合并提交。最近一次检查时 29 个 EXE job 中 20 个 in progress、9 个 queued，package job 尚未生成，尚无合并后客户包 artifact；因此当前最后一个已完成且已下载核验的 main 包仍是 run #430 / artifact `14296648036`。run #435 完成后必须重新下载、核对新的 main artifact，再更新本记录，不能沿用 PR #75 的候选 artifact。
- 文档更新触发的 ABE run #474：[Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44077239047)，build/deploy 2/2 success，build job #134018306034 为 `542 passed in 3.55s`、`error: null`；Pages artifact `14324633175` 已下载核验，ZIP CRC 通过，内部 TAR 198 entries（17 个 `product.json`、12 个 `listing.txt`）。合并提交触发的 ABE run #475 已排队，等待后续检查。


## 2026-11-19 PR #93 合并、main run #466 最新客户包验收与 ABE run #498

### 当前 main、PR 与产品变更
- 当前 main HEAD：`384e78ed05e942fdf1cf2474ad8ef40ae0a1bbdd`（PR #93 squash merge）。
- PR [#93 Add separate next-follow-up dates to Xianyu return cases](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/93) 已合并；合并前 head `f87e5dfa718506037e7c89a4db6b5e2ad1802930`，merge commit `384e78ed05e942fdf1cf2474ad8ef40ae0a1bbdd`。当前 open PR：0。
- 闲鱼退货退款跟进助手新增独立的“下次跟进日期”，与“处理截止日期”分开提醒；列表显示提醒来源，行动 CSV 同时导出两种日期、提醒事项和触发日期。即使下次跟进日期更晚，也不会隐藏已逾期的处理截止日期；已完成/已关闭案件不提醒。
- 兼容性：旧版 v1 JSON 缺少新字段时按空值加载；旧版 CSV 表头（无“下次跟进日期”列）仍可导入；新版 CSV 使用新字段。产品 ID、授权路径、原子 JSON 写入、公式安全 CSV、SHA256 备份/恢复未改动。
- PR #93 修改 4 个文件：核心逻辑、回归测试、Tkinter 界面、中文说明书；不新增外部依赖，不调用闲鱼接口、外部 AI、ChatGPT 或 VPN。

### PR #93 候选 Windows 构建（仅候选，不作为 main 交付来源）
- [Mainland Windows EXE run #465](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44519033462)，head SHA `f87e5dfa718506037e7c89a4db6b5e2ad1802930`，33/33 jobs success。
- 退货退款工具 job #135542545743：`121 passed in 1.03s`；`SELF_TEST_OK`；PyInstaller EXE 构建成功；`FROZEN_EXE_SELF_TEST_OK`，退出码 0。
- 候选客户包 artifact ID `14527107466`，514,069,018 bytes；外层 SHA256 `0ccb64da11a8d248b70fdaa59b8739256168eff90573deaaa87402d8862caaeb`；内层 ZIP 513,922,362 bytes，SHA256 `0003785a36922994257b4b36ec0f1da0138d4aeced955b7e47ec676358564c1c`。70 entries / 68 files，32 EXE、32 份产品说明书；ZIP CRC 通过。候选 Manifest artifact `14527322298`、25 个分片 artifact `14527037628`；分片重组与内层 ZIP 逐字节一致。候选分类包 artifact `14527741504`，A/B/C/D/E 分别 5/9/10/4/3 个 EXE，逐包 CRC 通过。
- 以上为 PR 候选记录；合并后正式 main 包以 run #466 为准。

### 合并后 main Mainland Windows EXE run #466（当前 main 正式客户包来源）
- [Mainland Windows EXE run #466](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44520000302)，head SHA `384e78ed05e942fdf1cf2474ad8ef40ae0a1bbdd`，33/33 jobs success，无失败 job。
- 退货退款工具 job #135545851531：`121 passed in 1.23s`；源码自测 `SELF_TEST_OK`；PyInstaller 构建成功；冻结 EXE 自测 `FROZEN_EXE_SELF_TEST_OK`，退出码 0。独立 EXE artifact ID `14526339553`，29,556,251 bytes；外层 ZIP SHA256 `dc1e6c73a775e1b0561ab1ae8b5c148129b89054f015a3a048262204e2bedbea`；内含 EXE、单品 ZIP，单品 ZIP 含 EXE、README 与更新后的中文说明书。
- 客户包 job #135547187720：五个分类 ZIP 构建、上传、客户包构建、预上传检查、上传后重新下载、复检、分片和 manifest 生成全部 success；重下载包复检通过。
- 最新 main 客户包 artifact `mainland-phase1-customer-package` ID `14527312917`，514,072,296 bytes；外层 ZIP SHA256 `1ca5bda43f2148c02be3bb056fd69f06736b016f7bd687ffd5539cdd33b7ae6f`，CRC 通过。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：513,925,550 bytes；SHA256 `81830310fcd86253103d0184525d9011da4ebd53ea9cbd01ce2b703b2d9dfc0c`；CRC 通过。70 entries（68 files），32 个 EXE（31 款业务软件 + 工具箱启动器）、32 份逐款中文说明书；另含说明书目录 README、套餐说明、分类套餐目录、README 和 inspection JSON。ZIP 内全部文件时间戳为 2026-11-19 12:04:32 UTC；artifact 创建时间 12:04:58 UTC。
- inspection JSON 确认 `exe_count=32`、`manual_count=32`、`entry_count=70`、`crc=passed`。注意 `package/说明书/README.md` 是说明书目录文件，不计入 32 份产品说明书。
- 套餐说明：A 办公效率 5 款 / ¥29.9；B 门店经营 9 款 / ¥29.9；C 财务与交易 10 款 / ¥29.9；D 合同工程物业 4 款 / ¥29.9；E 客户与个人事务 3 款 / ¥19.9；F 全系列 31 款业务软件 + 工具箱启动器 / ¥39.9。均为待市场验证建议价，不是实际成交价。
- 分类套餐 artifact ID `14528031806`，499,404,668 bytes；外层 CRC 通过；A–E 五个内层 ZIP 均 CRC 通过，EXE/产品说明书数量分别为 5/5、9/9、10/10、4/4、3/3。
- Manifest artifact ID `14526933210`，2,606 bytes；声明内层 ZIP 513,925,550 bytes 和 SHA256 `81830310fcd86253103d0184525d9011da4ebd53ea9cbd01ce2b703b2d9dfc0c`，与下载文件一致。
- 分片 artifact ID `14526868505`，25 个分片；重组后 513,925,550 bytes，SHA256 与内层 ZIP 完全一致，逐字节比较通过。
- 客户包、manifest、分片和五个分类 ZIP 均已从 main run #466 的真实 artifact 下载并核验；未使用 PR 候选包或历史包替代。

### 最新 Autonomous Business Engine run #498
- [ABE run #498](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/44520000234)，head SHA 与 main 一致，build/deploy 2/2 success。
- build job #135545849794：`662 passed in 3.44s`；生成 12 个产品页和 12 个闲鱼 listing；本轮实时机会数据请求状态为 `fallback: HTTPError`，引擎使用内置 fallback 数据继续生成，故 workflow success 不代表实时源请求成功。
- Pages artifact ID `14527532084`，46,388 bytes；外层 ZIP CRC 通过，内部 TAR 198 entries，其中 17 个 `product.json`、12 个 `listing.txt`；deploy job #135546014875 已报告 Pages deployment success。

### 历史失败日志复盘及修复
- run #460 package job #135317816346：分片工具明确报错“客户包需要 25 个分片，超过上限 24 个”；后续 PR #88 将工作流上限调整为 48，run #463 与 main run #464 成功。
- run #462 的 29 个产品矩阵 job 因共享测试 `tests/test_mainland_packaging.py::test_package_chunking_uses_tested_bounded_splitter_and_uploads_only_actual_parts` 仍硬编码断言 `--max-chunks 24`，而工作流已配置 48，导致同一测试失败；不是 29 个产品各自的功能故障。PR #88 修正测试以读取实际工作流配置；PR 候选 run #463 与后续 main run #464 均成功。
- 本轮 run #465 候选和 run #466 合并后 main 均为 33/33 jobs success，当前无未解决构建失败。

### 授权与最终销售验收（仍然阻塞）
- 当前 main 的 `src/license.py` 内嵌 Ed25519 公钥 DER SHA256：`B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` DER SHA256：`7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。两者仍不一致。
- 未读取、上传、猜测、生成、替换或轮换任何生产私钥/公钥。卖家私钥不在仓库；本轮没有改动生产授权密钥。
- **当前 main 客户包仍为“待最终验收”，不是可正式销售版。**CI 冻结 EXE 自检不等同于可信真实 Windows 电脑上的 GUI、真实卖家密钥签发/激活、退出重启后复验和逐款数据流程验收。最终只需用户在可信 Windows 电脑使用本机原有卖家私钥导出公钥 PEM 或 SHA256 指纹进行比对；绝不上传私钥。

## 2026-11-24 PR #127/#128 合并后 main run #534 最新客户包核验

### 当前主线与本轮代码变更
- 当前 main HEAD：`81f0332bb8e1645bd3b1d7a57a48d76fa2bfd21c`；当前开放 PR：0。
- PR [#127 Preserve schedule text in safe CSV round trips](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/127) 已合并，merge commit `04dc55d88e7c22a26091a8ff82e7c72e782314de`。门店排班考勤助手的 CSV 导出/导入现在可逆还原公式安全前缀，并对原本以单引号开头、后接公式符号的普通文本增加转义层，避免员工姓名或备注丢失原始单引号。
- PR [#128 Preserve literal apostrophes in sales CSV round trips](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/128) 已合并，merge commit `81f0332bb8e1645bd3b1d7a57a48d76fa2bfd21c`。轻量销售客户跟进工具修复同类 CSV 往返问题；新增回归测试覆盖一个和两个前导单引号，更新中文说明书。
- 两个修复均未改变 JSON 数据格式、备份格式、产品 ID、授权密钥或外部依赖。

### 合并后 Mainland Windows EXE run #534（当前 main 正式客户包来源）
- [Mainland Windows EXE run #534](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45387149425)，head SHA 与当前 main 一致；38/38 jobs success，0 failed。
- 轻量销售客户跟进工具 job #138420926983：`123 passed in 1.72s`；源码测试成功；冻结 EXE 自检 `FROZEN_EXE_SELF_TEST_OK`，进程退出码 0。单品 artifact ID `14916592920`，29,525,565 bytes；artifact SHA256 `b8e5db707edfbd4329ee16fa8ccab7a09e9b49da175274a54836110cf58bb9b9`。实际下载后外层 ZIP CRC 通过，内层单品 ZIP CRC 通过，包含 EXE、README 和更新后的中文说明书；EXE 15,039,910 bytes，SHA256 `80ba4e3a259a8103cb4c6ffad76c9e777ca3fc4da451e8c7faa98090f4f3b39e`。
- 门店排班考勤助手 job #138420926969：`141 passed in 2.69s`；`SELF_TEST_OK`；冻结 EXE 自检 `FROZEN_EXE_SELF_TEST_OK`，退出码 0。单品 artifact ID `14916593119`，29,527,673 bytes。
- 客户包 job #138422280534：分类套餐构建成功；客户 ZIP 内容检查和 CRC/SHA256 检查成功；上传后重新下载复检成功（`POST_UPLOAD_PACKAGE_REDOWNLOAD_OK`）；分片工具记录 `MAINLAND_PACKAGE_CHUNKING_OK parts=29 bytes=600865152 sha256=9285589fd0e8221aafeec69b8982df422a8032ddca7215a6b8ec2e8b2f1423e4`。
- 最新 main 客户包 artifact `mainland-phase1-customer-package` ID `14915959586`，601,036,201 bytes；GitHub artifact digest SHA256 `3a245d9d3b2bba845d3e03d371a1bc4d191ed2bb1385c07bd79a1e542e01bc1e`。
- 内层 `Phase1-Mainland-Windows-Tools.zip`：600,865,152 bytes；SHA256 `9285589fd0e8221aafeec69b8982df422a8032ddca7215a6b8ec2e8b2f1423e4`；CRC passed；80 entries（78 files、2 directories）；37 个 EXE（36 款业务工具 + 工具箱启动器）；37 份逐款中文产品说明书，另有 1 份说明书索引 README、1 份大陆版 README、1 份套餐说明、1 份分类套餐目录和 inspection JSON。内层 ZIP 所有条目时间戳为 2026-11-24 11:49:06 UTC（北京时间 19:49:06）。
- Manifest artifact ID `14916019303`，4,404 bytes；声明内层 ZIP 600,865,152 bytes、SHA256 `9285589fd0e8221aafeec69b8982df422a8032ddca7215a6b8ec2e8b2f1423e4`、CRC passed、80 entries、37 EXE、37 manuals，与实际分片重组结果一致。
- 29 个分片分成 8 组上传；组 artifact IDs：01 `14916094096`、02 `14916643267`、03 `14916453536`、04 `14916473623`、05 `14916892585`、06 `14918130141`、07 `14915964421`、08 `14915869879`。本次实际下载 8 组和 Manifest，逐片校验 SHA256/字节数均通过，重组后大小和 SHA256 与 Manifest 完全一致，ZIP CRC 通过。
- 已从重组后的最新 main 包实际读取 `package/套餐说明.txt`、`package/分类套餐目录.md`、README 和两份本轮更新的说明书。套餐为：A 办公效率 5 款 / 建议 ¥29.9；B 门店经营 14 款 / 建议 ¥29.9；C 财务与交易 10 款 / 建议 ¥29.9；D 合同工程物业 4 款 / 建议 ¥29.9；E 客户与个人事务 3 款 / 建议 ¥19.9；F 全系列 36 款业务软件 + 工具箱启动器 / 建议 ¥39.9。均为待市场验证建议价，不是实际成交价。
- [最新 main 客户包 artifact](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45387149425/artifacts/14915959586)；[Manifest](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45387149425/artifacts/14916019303)。

### 最新 Autonomous Business Engine run #544
- [ABE run #544](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45387149273)，build/deploy 2/2 success；build job #138420924503 为 `848 passed in 3.38s`，数据结果 `error: null`，未触发 fallback。
- Pages artifact ID `14915864193`，46,372 bytes，SHA256 `84d283314343d243de3bb618d03cb4523b22ec68b61dd15450a06085e25812a5`；已实际下载，ZIP CRC 通过；内部 TAR 198 entries，其中 17 个 `product.json`、12 个 `listing.txt`。deploy job #138421108639 success。
- 同一 main push 的通用 Windows EXE Build run #299 [Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45387149161) success（2/2 jobs）。

### 最近失败记录与当前阻塞
- 本轮查询 main 最近 100 条 Actions runs，未发现 conclusion=failure 的运行；run #534 38/38 jobs success。没有新的失败 job 需要修复。
- 授权仍未解除：`src/license.py` 内嵌 Ed25519 公钥 DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`；`config/mainland_license_public_key.pem` DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`。两者仍不一致。
- 未读取、上传、猜测、生成、替换或轮换任何生产私钥/公钥。仍需用户在可信 Windows 电脑用原有本地私钥导出公钥 PEM 或 SHA256 指纹进行比对；绝不上传私钥。
- **当前 main 客户包仍标记为“待最终验收”，不是正式可销售版。**尚未在可信真实 Windows 电脑完成生产密钥匹配、真实签发/激活、退出重启后复验，以及逐款 GUI 和数据流程验收。CI 冻结 EXE 自检不等同于真实用户端最终验收。


---

## 2026-11-26 — PR #142 merged; current main Windows package and ABE verification

**Product-code main commit:** `33a3d938c86e938ad355b4effad8856ebc085e55`  
**Merged PR:** [#142 — Add offline Xianyu freight and package-size calculator](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/142)  
**PR merge method:** squash  
**PR candidate validation:** [Mainland Windows EXE run #565](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45748710869) — 40/40 jobs succeeded, 0 failed. Freight calculator job #139671057480: 144 tests passed, source self-test passed, PyInstaller succeeded, frozen EXE process exited 0. Candidate customer package artifact ID `15084423603` was independently reassembled from 31 chunks / 8 groups and checked against manifest SHA256 `54a5f4082ade743de130b00ee1daa393273307a3077e9a8d54d59c33512d6097`; CRC passed, 39 EXEs and 39 manuals.

### Main push release — Windows EXE

[Mainland Windows EXE run #566](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45749436307)  
- Main commit: `33a3d938c86e938ad355b4effad8856ebc085e55`
- Workflow result: 40/40 jobs succeeded; 0 failed; 0 unfinished.
- Freight calculator Windows job: #139673390650; 144 tests passed; `SELF_TEST_OK`; PyInstaller build succeeded; `FROZEN_EXE_SELF_TEST_OK`, process exit code 0.
- Standalone freight EXE artifact ID: `15084976862`, 29,618,319 bytes, artifact SHA256 `0cdaa20d05274b19fb0f38cc6d9ba3f75f86f9f85d6b9812f09c364d270aa0f5`. Downloaded ZIP CRC passed; it contains the EXE, mainland README and Chinese manual. EXE SHA256: `a7f66ed6f5b99e2c137255506eaec27266dd875c605cf15c9d6a4676f26a4fde`; nested delivery ZIP SHA256: `9653d2984511040afefd5ac0e39608cd7426804f587ab76989599f599ade9902`, CRC passed.
- Main customer package artifact ID: `15085207006`, 630,640,691 bytes, artifact SHA256 `f3f3f5174542d1fc736be2c9632a2b07d93b61379b6e2bb9633afd20ebc5e2af`.
- Manifest artifact ID: `15084967508`, 4,552 bytes, artifact SHA256 `4959bdd0ead8be7b679a5fcbc076416f4018d0671144e78d6970f437cce87860`.
- Independent category ZIP artifact ID: `15084557944`, 615,982,511 bytes, artifact SHA256 `7523f2cc6ecac3bab8c04a93e6a103129f87d686eb81dd83050366f03549b255`.
- Manifest inner customer ZIP: 630,461,069 bytes; SHA256 `e83b822545c632f9fefb836a13ed1429c03b328309c79ce8778e8ae6ade0906d`; CRC passed; 84 entries / 82 files; 39 EXEs / 39 product manuals. All 31 chunks across 8 groups were individually size/SHA256 checked and reassembled to the exact manifest byte count and SHA256. ZIP entry timestamps: 2026-11-26 03:34:42 UTC.
- Package job #139674300465 logged `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK` (uploaded artifact byte-for-byte matched the inspected ZIP) and `MAINLAND_PACKAGE_CHUNKING_OK`.
- Actual bundle catalog: A office efficiency 5 tools; B store operations 14; C finance/trading 12; D contracts/construction/property 4; E customer/personal 3; F 38 business tools + toolbox launcher. Suggested prices: A–D ¥29.9, E ¥19.9, F ¥39.9; all are unvalidated market-test suggestions, not proven sales prices.

### Main push release — Autonomous Business Engine

[Autonomous Business Engine run #558](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45749436348)  
- Main commit: `33a3d938c86e938ad355b4effad8856ebc085e55`
- Build/deploy: 2/2 succeeded.
- Build job #139673390102: 912 tests passed; product factory and Xianyu factory completed.
- Market-source status: `fallback: HTTPError`; HN RSS returned HTTP 502 and the engine used its built-in fallback data. This did not fail the build/deploy.
- Pages artifact ID: `15084222997`, 46,393 bytes, artifact SHA256 `82bee861c8d31a6f32f5c8716a2fb5e9370f52d64335e5cee5d0eb47a291df04`. Downloaded ZIP CRC passed; `artifact.tar` is 307,200 bytes, SHA256 `4cdebd36696c146696730fa2c13150f1d60bd7be752bd69268e9faaf9ecfa0d8`, with 198 tar entries (17 product.json and 12 listing.txt files).

### Remaining release blockers — pending final acceptance

- `src/license.py` embedded public key fingerprint remains `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` fingerprint remains `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The mismatch is intentionally unchanged; no seller private key or production public key was requested, uploaded, generated or replaced.
- Genuine Windows GUI/use-flow acceptance is not yet evidenced. Real seller-key match, license issue/activate, close/restart and post-restart verification remain incomplete.
- **Release status: PENDING FINAL ACCEPTANCE.** The successful main Windows package is technically verified, but it is not yet authorized for sale/listing until the GUI and seller-key/license acceptance gates pass.


---

## 2026-11-26 — PR #144 merged; current main package #574 independently verified

**Product-code main commit:** `a86d4b5cde358573a02908d326eb19320b510015`  
**Merged PR:** [#144 — Add offline Xianyu consignment settlement assistant](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/144)  
**PR candidate validation:** [Mainland Windows EXE run #573](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45814708041) — 41/41 jobs succeeded. The consignment assistant job #139891368972 completed 149 tests, `SELF_TEST_OK`, PyInstaller 6.22.3, and `FROZEN_EXE_SELF_TEST_OK` (exit code 0). Candidate package inspection reported 40 EXEs / 40 manuals and uploaded-package re-download matched byte-for-byte.  
**Merge commit:** `a86d4b5cde358573a02908d326eb19320b510015` (squash). No open PRs remain at this check.

### Main push release — Windows EXE

[Mainland Windows EXE run #574](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45815453400)  
- Product-code commit built by run #574: `a86d4b5cde358573a02908d326eb19320b510015`; run head matches this product-code commit. Current main later received only documentation commits `1818e8d620977f154d19b994654c1c8ce5e3d29d` and `9c057834a6688a3359d3ec098cde5a7ee1e19a10` (both `[skip ci]`); no product source changed after the verified build.
- Workflow result: 41/41 jobs succeeded; 0 failed.
- New consignment assistant job #139893927323: 149 tests passed in 1.80s; `SELF_TEST_OK`; PyInstaller 6.22.3; `FROZEN_EXE_SELF_TEST_OK`, process exit code 0.
- Single-product artifact ID `15115107166`, 29,609,890 bytes; artifact SHA256 `b12b197473b4151110dcf704136a5fa169d0fa3b5a6fa6852bc12a5916a54bf0`. Downloaded outer ZIP CRC passed. Nested delivery ZIP is 14,798,485 bytes, SHA256 `6f89e0dbe46b896a4aac4cc18a71f2039280d2cadd4f966ff8dc4fb9fd417ec2`, CRC passed; it contains the EXE, mainland README and the 5,001-byte Chinese manual. EXE is 15,082,267 bytes, SHA256 `a1873147177e39cb127451dcb237a7bc67fd582980449ebb9274e9304748f0b3`.
- Latest main customer package artifact ID `15116216072`, 645,433,392 bytes; GitHub artifact digest SHA256 `8d7505983ad7f2b966f0c194ada75d4bf306c0dd6e427f8ccda43c19dd83c1a6`.
- Manifest artifact ID `15115706905`, 4,584 bytes; artifact digest SHA256 `cdb0f3e75268ec93f3c839f629ede5c1d96668d122c4740a1ff7ae36d40b5ab4`.
- Inner `Phase1-Mainland-Windows-Tools.zip`: 645,249,943 bytes; SHA256 `c3ddb5288ab7764ee78ca4169a133c8dfed175570dbb842db643762118b6af0c`; CRC passed; 86 entries (84 files, 2 directories); 40 EXEs (39 business tools + toolbox launcher); 40 product/launcher manuals. All 31 chunks across 8 groups were downloaded, each group ZIP CRC checked, every chunk byte count and SHA256 matched the manifest, and the reassembled inner ZIP matched the manifest size and SHA256 exactly.
- Group artifact IDs: 01 `15116455685`, 02 `15116525624`, 03 `15115926721`, 04 `15116265848`, 05 `15115781756`, 06 `15116545655`, 07 `15116236046`, 08 `15115846839`.
- ZIP entry timestamps are all `2026-11-26 12:03:14 UTC` (20:03:14 China Standard Time).
- Package job #139895663475 logged `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK` (uploaded artifact byte-for-byte matched the inspected ZIP), and `MAINLAND_PACKAGE_CHUNKING_OK parts=31`.
- Actual package catalog: A office efficiency 5 tools / suggested ¥29.9; B store operations 14 / ¥29.9; C finance & trading 13 / ¥29.9; D contracts/construction/property 4 / ¥29.9; E customer/personal matters 3 / ¥19.9; F all 39 business tools + toolbox launcher / ¥39.9. These remain suggested prices pending market validation, not confirmed transaction prices.
- [Latest main customer package artifact](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45815453400/artifacts/15116216072); [Manifest](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45815453400/artifacts/15115706905).

### Latest Autonomous Business Engine — run #561

[Autonomous Business Engine run #561](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45815453471)  
- Build/deploy: 2/2 succeeded.
- Build job #139893927114: 947 tests passed in 6.24s; business/product/Xianyu factories completed.
- Market source: HN RSS returned HTTP 502; engine reported `fallback: HTTPError` and used its built-in fallback data. This did not fail the build or deployment.
- Pages artifact ID `15115716353`, 46,391 bytes; SHA256 `10b162145c14dfa16908a5a11a3a2dd73512275aff68a80b347365c143d5af40`. Downloaded ZIP CRC passed; internal TAR is 307,200 bytes with 198 entries, including 17 `product.json` and 12 `listing.txt` files. Deploy job #139894719395 succeeded.

### Failure review and corrections

- Historical run #560 had 39 matrix jobs fail on the same packaging regression test: `test_xianyu_freight_readme_discloses_manual_tariff_scope` raised `NameError: name 'workflow' is not defined` at `tests/test_mainland_packaging.py:679`. The test now reads the workflow file within its own function; subsequent main run #566 and #574 passed.
- PR run #571 failed one newly added CSV round-trip assertion because the product's existing input normalizer trims leading/trailing whitespace. The test was corrected to assert the normalized round-trip and separately test formula-prefix handling with leading spaces. The subsequent candidate run #573 passed 41/41 jobs, and main run #574 passed 41/41.
- Runs #570 and #572 were cancelled by newer commits; they are not source/build failures.
- At this check, no open PRs and no failing jobs remain in the latest main Windows or ABE runs.

### New product CSV improvements

- Consignment assistant imports UTF-8, UTF-8 BOM and GB18030 CSV.
- Formula-safe export prefixes are reversible on re-import, including original leading apostrophes.
- CSV size is checked before reading file bytes; regression test verifies oversized input is rejected without reading.
- Added tests for formula-like text, leading apostrophes, GB18030 Chinese text and pre-read size guard.
- JSON persistence, backup/restore format, product ID and license keys were not changed.

### Remaining release blockers — pending final acceptance

- `src/license.py` embedded Ed25519 public key DER SHA256: `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256: `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The mismatch remains unresolved. No private key was accessed, uploaded, guessed, generated, replaced or rotated.
- The seller must use the original private key on a trusted Windows PC to export only its public PEM or SHA256 fingerprint with `tools/export_license_public_key.py`; do not send the private key. If the original key is not available locally, recover its existing secure backup rather than creating a replacement.
- Real Windows seller-key match, license issue/activation, close/restart re-verification and GUI/data workflow acceptance remain incomplete.
- **Release status: PENDING FINAL ACCEPTANCE.** The current main package is technically built and independently verified, but it is not yet authorized to be listed or represented as fully sale-ready until the seller-key and real Windows activation gates pass.


---

## 2026-11-27 — PR #149 merged; CSV import memory guard and latest main package #589

**Current main HEAD / product-code commit:** `55c337cf53e4dae32f64a58d5751f6970209e3c8`  
**Merged PR:** [#149 — Guard Xianyu negotiation CSV imports against oversized files](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/149)  
**Merge commit:** `55c337cf53e4dae32f64a58d5751f6970209e3c8` (squash). Current open PRs: 0.

### PR candidate validation — Mainland Windows run #588

- [PR candidate Mainland Windows run #588](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45992401128): **43/43 jobs succeeded**, zero failed jobs.
- Xianyu negotiation-review job [140483260108](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45992401128/job/140483260108): **160 passed in 2.25s**, `SELF_TEST_OK`, PyInstaller 6.22.3, and `FROZEN_EXE_SELF_TEST_OK` (process exit code 0).
- Candidate customer package inspection and CRC/SHA checks succeeded; the uploaded package was re-downloaded and re-inspected; chunk manifest/group generation succeeded.
- The PR adds a 20 MiB CSV import limit. It checks file size before opening, caps the actual read at 20 MiB + 1 byte to defend against a file-size race, rejects oversized files without changing the ledger, adds a regression test proving the file is not opened, and documents the limit in the Chinese manual.
- Product ID, JSON data schema, backup format, license paths and production keys were not changed.

### Main push release — Windows EXE run #589

[Mainland Windows EXE run #589](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45993249813)

- Main commit: `55c337cf53e4dae32f64a58d5751f6970209e3c8`.
- Workflow result: **43/43 jobs succeeded**, zero failed jobs.
- Xianyu negotiation-review job [140486141176](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45993249813/job/140486141176): **160 passed in 2.09s**; `SELF_TEST_OK`; PyInstaller 6.22.3; `FROZEN_EXE_SELF_TEST_OK`, process exit code 0.
- Standalone product artifact [15193914450](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45993249813/artifacts/15193914450): 29,598,652 bytes; SHA256 `c9cbb0b93d088e1395ebc11adc11159d98994c05c55be5090613518d261b9125`. Downloaded outer ZIP CRC passed. Nested delivery ZIP: 14,792,634 bytes, SHA256 `c4eb27ab30aceeb8bb326983028af74090ed01dd857b03cfc267742a147fd002`, CRC passed; it contains the EXE, mainland README and the 5,159-byte Chinese manual. EXE: 15,076,171 bytes, SHA256 `ccc557dcabc89a27526ffa0f9a746178f2ecd3636780185a499e475f7bc05a89`.
- Main customer package artifact [15194557650](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45993249813/artifacts/15194557650): 675,027,941 bytes; GitHub artifact digest SHA256 `122c1099e6b1fc4defff3dca91a39facaedfc6fd4b6f96c38d9ade5414c778fc`.
- Manifest artifact [15195590141](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45993249813/artifacts/15195590141): 4,746 bytes; artifact digest SHA256 `c8fee625c1ab8281e05715d0b85a7c485dcd5e456fb8df49aa020f03196d5707`.
- Inner `Phase1-Mainland-Windows-Tools.zip`: **674,835,820 bytes**, SHA256 `7551ffa59c3e665c36ec1908d16962b1de24b6ba131a98c285fc205fb71943da`; ZIP CRC passed; 90 entries (88 files, 2 directories); **42 EXEs** (41 business tools + toolbox launcher) and **42 product/launcher manuals** (the separate manual-index README is not counted as a product manual).
- All 33 chunks across 8 group artifacts were downloaded. Each group ZIP CRC passed; every chunk byte count and SHA256 matched the manifest; the reassembled inner ZIP matched the manifest size and SHA256 exactly.
- Group artifact IDs: 01 `15194902822`, 02 `15194563184`, 03 `15194682549`, 04 `15194437992`, 05 `15194627623`, 06 `15195027143`, 07 `15195112012`, 08 `15194328168`.
- All package ZIP entry timestamps are `2026-11-27 11:50:50 UTC` (19:50:50 China Standard Time).
- Package job #140487542854 logged `MAINLAND_PACKAGE_INSPECTION_OK`, `POST_UPLOAD_PACKAGE_REDOWNLOAD_OK` (uploaded artifact matched the inspected package byte-for-byte), and `MAINLAND_PACKAGE_CHUNKING_OK parts=33 bytes=674835820 sha256=7551ffa59c3e665c36ec1908d16962b1de24b6ba131a98c285fc205fb71943da`.
- Actual package catalog: A office efficiency 5 tools / suggested ¥29.9; B store operations 15 / ¥29.9; C finance & trading 14 / ¥29.9; D contracts/construction/property 4 / ¥29.9; E customer/personal matters 3 / ¥19.9; F all 41 business tools + toolbox launcher / ¥39.9. These are suggested prices pending market validation, not confirmed transaction prices.
- [Latest main customer package artifact](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45993249813/artifacts/15194557650); [Manifest](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45993249813/artifacts/15195590141).

### Latest Autonomous Business Engine — run #568

[Autonomous Business Engine run #568](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45993249804)

- Build/deploy: **2/2 succeeded**.
- Build job #140486138772: **1,024 tests passed in 6.69s**; business/product/Xianyu factories completed; data source status reported `error: null`.
- Pages artifact [15194203120](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45993249804/artifacts/15194203120): 46,384 bytes; SHA256 `307cb55bc45f0e8319c7a9912b041929f5f9c9be9cb1d75910710778aaefa36e`. Downloaded ZIP CRC passed; internal TAR is 307,200 bytes, SHA256 `c4a9005773905480435c36da4762c51295919e4bbdffabd2990d5f680a160b5a`, with 198 entries (17 `product.json` and 12 `listing.txt` files). Deploy job #140486303385 succeeded.

### Failure review

- Historical Mainland run #581 failed in the package job, not in product code. The actual failing step was grouping 33 chunks with an 80 MiB group limit while group-01 contained 100 MiB: `ValueError: 分片组超过最大字节限制：group-01 104857600 > 83886080`.
- PR #147 had already raised the workflow group cap to 125 MiB. The latest #587 and #589 package jobs now complete grouping successfully; #589 generated all 33 parts in 8 groups and passed post-upload re-download verification.
- PR run #588 and main run #589 both passed all 43 jobs; no current open PRs or failed jobs remain in these latest workflows.

### Remaining release blockers — pending final acceptance

- `src/license.py` embedded Ed25519 public key DER SHA256 remains `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`.
- `config/mainland_license_public_key.pem` DER SHA256 remains `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`.
- The mismatch remains unresolved. No seller private key was accessed, uploaded, guessed, generated, replaced or rotated.
- The seller must use the original private key on a trusted Windows PC to export only its public PEM or SHA256 fingerprint with `tools/export_license_public_key.py`; do not send the private key. If the original key is unavailable locally, recover its existing secure backup rather than creating a replacement.
- Real Windows seller-key match, license issue/activation, close/restart re-verification and GUI/data workflow acceptance remain incomplete.
- **Release status: PENDING FINAL ACCEPTANCE.** The current main package is technically built and independently verified, but it is not authorized to be listed or represented as fully sale-ready until the seller-key and real Windows activation gates pass.


### Follow-up documentation-only Autonomous Business Engine run #569

[Autonomous Business Engine run #569](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45994499215)

- Triggered by the release-ledger-only commit `625e6fe3dd4a0fdab336dcf75ed071c2cb23a152`; it did not change product source or the already verified Main #589 binaries.
- Build/deploy: **2/2 succeeded**.
- Build job #140490363702: **1,024 tests passed in 14.03s**; market/source status `status: live`, `error: null`; product and Xianyu factories completed.
- Pages artifact [15195710433](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/45994499215/artifacts/15195710433): 46,398 bytes; SHA256 `db12f9e275c532e98c7c69fec8a3daeb6cce6c4a5932454617d37812a1752df6`. Downloaded ZIP CRC passed; internal TAR is 307,200 bytes, SHA256 `6b8a05060251aa8209bf090bf34970501d5920242cd4a1af9c586d10f4d9fd43`, with 198 entries (17 `product.json` and 12 `listing.txt` files). Deploy job #140490657621 succeeded.
- This was a documentation-only follow-up run; the current product-code build and customer package remain Main #589 / commit `55c337cf53e4dae32f64a58d5751f6970209e3c8`.


---

# Automation checkpoint — 2026-12-10 (Main #696 package reverified; PR #202 quarterly summary review)

- Main product-code commit built by Mainland Windows [#696](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48216162759): `4ea6b197a32a8704d2a5ebf5ceeb7c8e906be6b7`. Main #696 jobs: **30/30 succeeded**, no failed or incomplete jobs. Profit ledger and frozen EXE checks were successful as recorded in the prior checkpoint.
- Main #696 customer package artifact [16243792132](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48216162759/artifacts/16243792132); manifest [16243792188](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48216162759/artifacts/16243792188). All 8 group artifacts were downloaded: `16243887059`, `16244016897`, `16243392841`, `16243602459`, `16243802199`, `16243577302`, `16243947005`, `16243522521`.
- Independent local reconstruction on 2026-12-10: all **37/37 chunks** matched manifest byte counts and SHA256; all group ZIP CRCs passed; reconstructed ZIP CRC passed. Inner ZIP **774,750,669 bytes**, SHA256 `f314c6396592802f6d89085a6b5a9768a45e8d05ea27323ba4815897542f7d8d`; **100 entries, 98 files, 47 EXEs, 47 product manuals**. All archive entries timestamped `2026-12-09 02:54:20 UTC` (10:54:20 China time). Catalog/notes inspected: A 5 / ¥29.9; B 17 / ¥29.9; C 17 / ¥29.9; D 4 / ¥29.9; E 3 / ¥19.9; F 46 business apps + launcher / ¥39.9. Suggested prices are not validated sales prices.
- ABE [#626](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48216162922): build/deploy **2/2 succeeded**. Its historical Pages artifact ID was recorded as `16241884297`, but a fresh artifact-list/download attempt on 2026-12-10 returned no artifacts / 404; do not claim a new independent download/CRC verification in this checkpoint.
- Open product PR [#202 — Add quarterly profit summary to Xianyu ledger](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/202). Review found the quarter report UI had doubled newline escape sequences, causing literal `\\n` text. Fixed in commit `43e3b5be0ccb517c5b60242255603c10a7910b93` on `feature/xianyu-quarterly-profit-summary`; PR comment [7584151631](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/202#issuecomment-7584151631) records the finding. Push triggered Windows EXE Build [run 48533470187](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48533470187): test job succeeded, build job remained queued at checkpoint. No full 30-job Mainland Windows PR matrix is yet evidenced; PR #202 is **not approved for merge**.
- Current open product PR: #202 only. No failed jobs were present in Main #696 or ABE #626. The latest main product code remains #696's `4ea6b197a32a8704d2a5ebf5ceeb7c8e906be6b7`; current main also includes documentation-only checkpoints.
- Authorization remains **PENDING FINAL ACCEPTANCE**. The embedded key in `src/license.py` and `config/mainland_license_public_key.pem` remain different. No private key was accessed, generated, guessed, replaced, or requested. Genuine seller-key matching and real Windows GUI issue/activate/restart acceptance remain outstanding.


---

# Automation checkpoint — 2026-12-11 (Main #698 package independently reconstructed; ABE #633 passed)

- Current main product-code HEAD at this checkpoint: `fb4040a777656ecac3c6b3ebfc1ffa64de0353eb` (`docs: record verified Main #696 package (#201)`). Open PRs at inspection: #202 (quarterly profit summary), #203 (this release-checkpoint documentation PR), and #204 (monthly aggregate CSV export). Mainline commit #698 was built from the above HEAD.
- Main Mainland Windows [#698](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48533481560): **30/30 jobs succeeded**, zero failed/incomplete jobs. Profit-ledger job #149106637359 completed source self-test, PyInstaller standard EXE build, frozen EXE self-test (`FROZEN_EXE_SELF_TEST_OK`, exit 0), standalone delivery ZIP creation and artifact upload. Profit-ledger artifact [16399922097](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48533481560/artifacts/16399922097).
- Main #698 full customer package artifact [16401205389](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48533481560/artifacts/16401205389), outer artifact size **774,963,090 bytes**, GitHub artifact digest `sha256:4cf0ea40181bd0ab54bde9ad0ebd36bd37b86c1ed1cd9deeb1c50f694f0c80df`. Manifest artifact [16401170551](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48533481560/artifacts/16401170551). Group artifacts 01–08: `16401205485`, `16399992517`, `16401115740`, `16400222465`, `16400527246`, `16400167521`, `16400930824`, `16401145680`.
- Independently downloaded manifest and all eight group ZIPs, tested every group ZIP CRC, extracted all **37/37 chunks**, checked each chunk's byte count and SHA256 against `package-chunks/chunk-groups.json`, then reconstructed the inner ZIP. Result: **774,742,559 bytes**, SHA256 `1a181ef73113bb0134c700bd158a6915d658435e3fe4d628e261c209fda5686b`; ZIP CRC passed and byte count/SHA256 exactly match manifest. Archive: **100 entries, 98 files, 47 EXEs, 47 product manuals** (the manuals directory additionally has its index README). All entry timestamps: `2026-12-10 11:19:22 UTC`.
- Manifest `Phase1-Mainland-Windows-Tools.inspection.json` was checked against archive paths: all 47 executable paths and all 47 product-manual paths match exactly. Bundle notes/catalog inspected: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full suite 46 business apps + launcher / ¥39.9. These are unvalidated suggested prices. Do not imply any actual sales.
- Latest scheduled ABE [#633](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48666393154): build/deploy **2/2 succeeded**, `1,201 passed in 7.69s`. Pages artifact [16465531714](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48666393154/artifacts/16465531714), 46,392 bytes, digest `sha256:465a19fd79b6e293ffe2816c208f92ed72ec7848b6c5f7fd331b8336441f38cc`. Downloaded ZIP CRC passed; inner TAR 307,200 bytes, SHA256 `6c9fabef841550e8de5dcda9f4ececaf99fa548ea310df9c5aa723c072c07cf7`, 198 entries including 17 `product.json` and 12 `listing.txt` files.
- PR [#202 — Add quarterly profit summary to Xianyu ledger](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/202) remains open. UI newline escape defect was fixed in commit `43e3b5be0ccb517c5b60242255603c10a7910b93`. The observed Windows EXE Build [#384](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48533470187) ran `tests/test_freelancer_toolkit.py` and built `FreelancerInvoiceKit`; artifact `16399394933` is unrelated to the quarterly profit ledger. It therefore provides **no validation evidence for PR #202**. No full Mainland Windows matrix for PR #202 is evidenced; PR #202 remains unmerged.
- New PR [#204 — Export privacy-safe monthly profit summary CSV](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/204) adds a monthly aggregate-only UTF-8 BOM CSV export, desktop toolbar action, Chinese manual instructions, self-test coverage, and regression tests for privacy, empty data and atomic failure. No order IDs, SKU names, buyer notes or per-order detail are exported. PR #204 has no completed Actions run yet and is not mergeable/approved for merge pending Windows full-matrix and frozen EXE validation.
- The release artifacts above represent main HEAD `fb4040a777656ecac3c6b3ebfc1ffa64de0353eb`; they do **not** include the open PR #202 or #204 changes. Latest main package is technically built and independently inspected, but it is not final listing authorization.
- Authorization remains **PENDING FINAL ACCEPTANCE**. `src/license.py` embedded Ed25519 public-key DER SHA256 remains `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; `config/mainland_license_public_key.pem` remains `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. No seller private key was accessed, requested, uploaded, generated, guessed or replaced. Genuine Windows GUI/use acceptance, seller public-key match, real issue/activate and close/restart verification remain incomplete.



---

# Correction and checkpoint — 2026-12-11 (PR #202 merged; post-merge Main #700 queued)

- **Correction to the previous Dec 11 section:** Mainland Windows run [#698](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48533481560) was triggered by `pull_request` for PR #202, head `43e3b5be0ccb517c5b60242255603c10a7910b93` on `feature/xianyu-quarterly-profit-summary`. It was a **PR candidate**, not a main-branch build. The candidate run completed **30/30 jobs successfully** with zero failures. The prior section's label “Main #698” is incorrect; this correction supersedes it.
- PR [#202 — Add quarterly profit summary to Xianyu ledger](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/202) passed candidate Windows #698 and was squash-merged to main as `1b9fb74438757c16d0be4401eb08e351333fa4e3`. In profit-ledger job #149106637359, **154 tests passed in 1.73s**, `SELF_TEST_OK`, PyInstaller **6.22.3**, and frozen EXE self-test exited 0 (`FROZEN_EXE_SELF_TEST_OK`).
- PR #202 candidate customer package artifact [16401205389](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48533481560/artifacts/16401205389), manifest [16401170551](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48533481560/artifacts/16401170551); group ZIP artifact IDs 01–08: `16401205485`, `16399992517`, `16401115740`, `16400222465`, `16400527246`, `16400167521`, `16400930824`, `16401145680`. Independently downloaded manifest and all groups, validated each group ZIP CRC, all **37/37** chunk sizes/SHA256, reconstructed the **774,742,559-byte** inner ZIP, verified ZIP CRC and exact manifest SHA256 `1a181ef73113bb0134c700bd158a6915d658435e3fe4d628e261c209fda5686b`. Archive has **100 entries, 98 files, 47 EXEs, 47 manuals**; all executable and manual paths match manifest. All ZIP entries timestamped `2026-12-10 11:19:22 UTC`. Manual 27 includes the quarterly summary section. Bundle catalog: A Office 5 / ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F 46 business apps + launcher / ¥39.9. These are suggested prices, not actual sales.
- Post-merge main Mainland Windows [#700](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48698015402), head `1b9fb74438757c16d0be4401eb08e351333fa4e3`, was **in progress** at latest inspection (30 matrix jobs; 21 completed successfully, 9 pending, zero failures). No post-merge main customer-package or manifest artifact was available. Do not label PR candidate #698 as the post-merge main package.
- Post-merge ABE [#636](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48698015197): build/deploy **2/2 succeeded**, **1,203 tests passed in 7.43s**. Pages artifact [16478489696](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48698015197/artifacts/16478489696), 46,377 bytes, digest `sha256:390d1ef919ead18b391e2f726815c192478f338fa9cd5869001a4cd09623cf08`. Downloaded ZIP CRC passed; inner TAR 307,200 bytes, SHA256 `11b0c891ad00855850b4ba8c0eee5ec1db0280005e212817d70b4880eef938b1`, 198 entries including 17 `product.json` and 12 `listing.txt` files.
- Old monthly-export PR [#204](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/204) is closed as superseded because it was based on pre-PR-202 main and was not mergeable. Its candidate Mainland Windows [#699](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48697708182) reached **30/30 successful jobs**; profit-ledger job #149689079332 ran **154 tests passed**, source self-test, PyInstaller 6.22.3 and frozen EXE self-test exit 0. Its individual product artifacts were uploaded, but no full customer package/manifest artifact was available at inspection. It is not a main release.
- Rebased monthly-export PR [#206 — Export privacy-safe monthly profit summary CSV](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/206) is based on post-#202 main `1b9fb74438757c16d0be4401eb08e351333fa4e3`. It adds a UTF-8 BOM aggregate-only monthly report CSV, desktop action, privacy/empty/atomic-failure regression tests and Chinese manual section 12. Its own Mainland Windows [#701](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48698184087) was **in progress** at the last check (30 jobs, 0 completed, 30 pending, zero failures); PR #206 remains unmerged pending its own full matrix and frozen EXE validation.
- Release remains **PENDING FINAL ACCEPTANCE**. Current main product commit is `1b9fb74438757c16d0be4401eb08e351333fa4e3`; main still awaits post-merge Mainland Windows #700 package verification. Public-key mismatch remains: `src/license.py` DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; `config/mainland_license_public_key.pem` DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. No seller private key was accessed, requested, uploaded, generated, guessed or replaced. Genuine Windows GUI/use acceptance and real seller-key match/issue/activate/restart remain incomplete.
---

# Automation checkpoint — 2026-12-12 (PR #209 merged; post-merge Main #704 in progress)

- Current main HEAD: 761e0a160f577dcf1ee83d0d3383fb2c1b4245cb (squash merge of PR #209). PR #209, quarterly profit CSV export, passed its full Mainland Windows candidate matrix **30/30**, zero failures, and was merged. Candidate Windows run [#48918365250](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48918365250); profit-ledger job #150451007354 passed **158 tests in 2.15s**, PyInstaller completed, and frozen EXE self-test returned exit 0. Candidate standalone artifact ID 16591697222. PR #209 merge commit: https://github.com/Ldc-12/Chatgpt-business-automatic/commit/761e0a160f577dcf1ee83d0d3383fb2c1b4245cb.
- Post-merge Mainland Windows run [#48918687210](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48918687210) was in progress at this checkpoint: 18 jobs in progress, 12 queued, zero failures observed; no post-merge full customer-package artifact available yet. The earlier main customer package artifact 16515654977 corresponds to pre-PR-209 main commit 1c3e7656a0d5ab06161ea50c5aa0ca9fa2be7601 and must not be presented as the current package after this merge.
- Post-merge ABE [#48918687112](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48918687112) was still running; no completed test result or Pages artifact was available at checkpoint. Windows EXE Build [#48918687111](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48918687111) was also running.
- Before the PR #209 merge, main commit 1c3e7656a0d5ab06161ea50c5aa0ca9fa2be7601 had Mainland Windows [#48773176031](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48773176031) 30/30 successful, and ABE [#48773175984](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/48773175984) 2/2 successful with 1,205 tests. Its 47-EXE package was independently reconstructed and manifest-verified as recorded in the preceding checkpoint, but it is now a historical pre-PR-209 package.
- PR #209 changes quarterly profit summary CSV export, adds UTF-8 BOM aggregate-only output, desktop save action, privacy/empty-ledger/atomic-failure tests and Chinese manual section 13. It contains no license key changes and adds no network, VPN, ChatGPT, external AI or cloud dependency.
- Open PRs observed after merge: #208 and #210 are older documentation checkpoints; #211 (this checkpoint) is the replacement release record. Do not treat any earlier package as the post-merge release.
- Release remains PENDING FINAL ACCEPTANCE. Embedded key in src/license.py DER SHA256: B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741. Config key in config/mainland_license_public_key.pem DER SHA256: 7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961. Genuine Windows GUI/use acceptance and seller-key match plus real issue/activate/close/restart verification remain incomplete. No seller private key was accessed, requested, uploaded, generated, guessed or replaced.- Progress refresh after the initial post-merge checkpoint: Mainland Windows #48918687210 now shows 19 jobs in progress and 11 queued, with zero failures and no package artifacts yet. ABE #48918687112 shows its build job succeeded and deploy waiting; no Pages artifact yet. Windows EXE Build #48918687111 shows test succeeded and build queued. These remain incomplete, so no current post-PR-209 customer package is available.


# Release checkpoint — 2026-12-24 (Main #736 package independently reconstructed)

- Current main HEAD: `55c74393e33e2b504c389dc5742416e9b4331284`, squash merge of [PR #238](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/238). Only open PR at inspection: [PR #239](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/239), documentation-only release checkpoint; all earlier PRs #232–#238 are closed (with #237/#238 merged).
- Main Mainland Windows [#736](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51319539744), event `push`, exact HEAD above: **30/30 jobs succeeded, zero failures**. Xianyu profit job `158538946443`: **172 tests passed in 2.56s**, `SELF_TEST_OK`, PyInstaller 6.22.3, standard EXE build succeeded, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0), UTF-8 README and standalone ZIP creation succeeded. Profit artifact [17656886488](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51319539744/artifacts/17656886488) was downloaded and inspected: outer ZIP CRC passed; inner delivery ZIP 14,805,264 bytes, SHA256 `59f764d84c8451683e3951ac79a78fac635a310c6bc2205282690e7c54ecb2c8`, CRC passed, contains EXE, README and Chinese manual 27. EXE size 15,087,201 bytes, SHA256 `01b9337cc7c012d083b43230923b572105defd71efbc1057fca7d9319fd0fcb5`.
- Full customer package artifact [17656073194](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51319539744/artifacts/17656073194), outer artifact 774,988,163 bytes; manifest artifact [17656762279](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51319539744/artifacts/17656762279). Direct customer artifact download was not needed: all eight package-parts artifacts were downloaded and inspected: 01 `17655713957`, 02 `17655878616`, 03 `17655404560`, 04 `17656073258`, 05 `17657178358`, 06 `17657875998`, 07 `17657128544`, 08 `17657462502`. All eight group ZIP CRC checks passed; all **37/37 chunks** matched manifest byte counts and SHA256. Reconstructed inner ZIP size **774,767,403 bytes**, SHA256 **`c76759ddd3294b9ec410a03b0bab18fdeda50f73251030886541f7d26d952be5`**, exactly matches manifest; reconstructed ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals**, plus the manuals index README. All 47 executable paths and 47 product-manual paths exactly match manifest. All entries timestamped **2026-12-23 11:25:26 UTC**. Six bundle descriptions verified: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. Suggested prices are not sales evidence.
- ABE push [#680](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51319539637) on this main SHA: build/deploy **2/2 succeeded**. Latest scheduled ABE [#682](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51458683640): build/deploy **2/2 succeeded**, **1,221 tests passed in 4.99s**; business engine, product factory and Xianyu factory steps succeeded. The run recorded an external source HTTP 502 and used its explicit fallback path; this was non-fatal but is not a claim of successful live market data retrieval. Pages artifact `17715588448`, digest `sha256:a1e7e08f18c434ebdbfe0b23271fccf85467bfc0aa87fc0de683f9e357cf2294`.
- This is the latest complete main Windows package for HEAD `55c743...`; the full package was independently reconstructed from chunks and checked rather than relying only on manifest claims. The package is technically built and inspected, but **not final listing acceptance**.
- Authorization remains **PENDING FINAL ACCEPTANCE**. The embedded Ed25519 public key in `src/license.py` DER SHA256 remains `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; configured key in `config/mainland_license_public_key.pem` DER SHA256 remains `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. No private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI/data/backup restore acceptance and seller-key match plus real issue/activate/close/restart remain outstanding.


# Follow-up — 2026-12-24 (PR #240 monthly rate feature in Windows validation)

- Documentation checkpoint [PR #239](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/239) was squash-merged to main as `c95a3411e3d75896582259959df4d535ac26926e`; it changes only `docs/RELEASE_STATUS.md`. Product code remains exactly at the source tree built by Main #736 (base product commit `55c74393e33e2b504c389dc5742416e9b4331284`). No product source changes occurred between that build and the documentation-only merge.
- Latest ABE push after the docs-only main commit: [#683](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51490370116), head `c95a3411e3d75896582259959df4d535ac26926e`: build/deploy **2/2 succeeded**, **1,221 tests passed in 8.20s**, both product factories and Xianyu factory succeeded. External market source returned HTTP 502 and the engine used its fallback; this is non-fatal but not evidence of live-source retrieval. Pages artifact `17729505420` was downloaded: ZIP CRC passed, one `artifact.tar` of 307,200 bytes, SHA256 `b28bcfc022c7e47396bd98a8b76eb75b90ca55f614db7fe5b4311617fb068e69`; TAR CRC is not applicable, TAR listing has 198 entries including 17 product.json and 12 listing.txt files.
- New [PR #240](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/240), head `2a437a399d615b51624e212ce4e5e574c924a466`, adds monthly after-sales order rate and net profit margin to the Xianyu profit assistant UI and aggregate-only CSV; adds regression tests for unique-order counting across SKU lines, after-sales status/refund detection, zero-net-revenue margin guard, and CSV headers; Chinese manual section 21 documents the calculation. Candidate Mainland Windows [#737](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51490477065) is running. At latest inspection: 30 jobs total, 20 in progress, 10 queued, zero completed and zero failures; Xianyu profit job is still installing dependencies, so no test/build result or candidate artifact is claimed. Do not merge until all required Windows matrix jobs pass, Xianyu regression tests and source self-test pass, PyInstaller build succeeds, and frozen EXE self-test exits 0.
- Current package verification remains Main #736 for product source commit `55c743...`: customer artifact `17656073194`, manifest `17656762279`, 8 group artifacts `17655713957`, `17655878616`, `17655404560`, `17656073258`, `17657178358`, `17657875998`, `17657128544`, `17657462502`. All 8 group CRCs and 37 chunk byte-count/SHA256 checks passed; reconstructed archive SHA256 matches manifest `c76759ddd3294b9ec410a03b0bab18fdeda50f73251030886541f7d26d952be5`; reconstructed ZIP CRC passed; 100 entries / 98 files / 47 EXEs / 47 product manuals plus README, all executable/manual paths match manifest, timestamp 2026-12-23 11:25:26 UTC. This product package does not include PR #240 because it is still unmerged.
- Status remains **PENDING FINAL ACCEPTANCE**: embedded and configured Ed25519 public keys remain mismatched (fingerprints recorded in the preceding 2026-12-24 checkpoint). Genuine Windows GUI/data/backup restore acceptance and seller-key match plus real issue/activate/close/restart remain outstanding. No private key was accessed, requested, generated, guessed, uploaded or replaced.


- Candidate Mainland Windows [#737](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51490477065), initial head before fixture correction, exposed a **test-fixture expectation error**, not a production calculation failure: 172 tests passed and one new monthly-margin test failed because it inherited packaging, shipping, promotion, compensation and return-freight defaults from the shared sample helper. The fixture expected 75.00 profit while those unzeroed costs correctly reduced it to 59.00. The test now explicitly zeros every non-item cost on both lines to isolate the intended 80.00 - 5.00 = 75.00 aggregation case. This correction is in the PR #240 branch and triggers a fresh full Windows matrix; no merge until that run completes green.


# Release checkpoint — 2026-12-24 (PR #240 merged; candidate package independently reconstructed)

- Main HEAD after product merge: `40d9a91a0566094b40c59d50d066b2bd15bb9db9`, squash merge of [PR #240](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/240). PR #240 adds monthly after-sales order rate and net profit margin to the offline Xianyu ledger monthly summary, desktop UI and aggregate-only UTF-8 BOM CSV. It counts unique order IDs across multi-SKU rows, recognizes after-sales/refund details, leaves margin blank when monthly net revenue is non-positive, adds regression tests and Chinese manual section 21. No network/VPN/ChatGPT/external AI dependency added.
- Candidate Mainland Windows [#737](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51490694856), PR head `d58d070dda05ed1275319f8fa15f7ce31f249069`: **30/30 jobs completed successfully**, zero failed. Xianyu profit job `159125566330`: **173 tests passed in 2.92s**, `SELF_TEST_OK`, PyInstaller 6.22.3, standard EXE build succeeded, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0), standalone delivery ZIP uploaded. Candidate customer package artifact `17729990606`; manifest artifact `17729646335`; package-part group artifacts: 01 `17728179172`, 02 `17729571399`, 03 `17728797908`, 04 `17728758105`, 05 `17730000632`, 06 `17729576445`, 07 `17729077293`, 08 `17730245255`.
- Manifest artifact was downloaded and inspected. All 8 group ZIPs passed CRC; all **37/37 chunks** matched declared byte counts and SHA256. Reconstructed customer ZIP size **774,769,432 bytes**, SHA256 **`df9fff367047398dd8b27c907b95709b2dd9964f573dbafeed3ce889b1d2ddcf`**, exactly matches manifest; reconstructed ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals**, plus manuals index README. All 47 EXE paths and all 47 manual paths match the manifest. All archive entries timestamped **2026-12-24 02:26:36 UTC** (10:26:36 China time). This is the PR candidate package; it is not yet a post-merge main package.
- Candidate package catalog: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. Prices are suggestions, not confirmed sales.
- ABE on immediately preceding docs-only main HEAD `c95a3411e3d75896582259959df4d535ac26926e`: [#683](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51490370116), build/deploy **2/2 successful**, **1,221 tests passed in 8.20s**; Pages artifact `17729505420`. External market source returned HTTP 502 and fallback was used; not evidence of live-source success. Post-PR-240 main-push workflow runs have not yet been returned by the commit-run lookup; post-merge main Windows package is not yet evidenced.
- Authorization remains **PENDING FINAL ACCEPTANCE**. The embedded Ed25519 public key in `src/license.py` and configured key in `config/mainland_license_public_key.pem` remain different (DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741` vs `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`). No private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI issue/activation/close/restart and real-user backup/restore acceptance remain outstanding.


# Release checkpoint — 2026-12-25 (post-merge main build and package verified)

- Current main HEAD: `40d9a91a0566094b40c59d50d066b2bd15bb9db9` (PR #240 merged as `62c63fe0ba61b709f6ad447660068689971a31e9`; product source includes monthly after-sales order rate and net profit margin). The only open documentation PR at checkpoint creation was #241; new product PR #242 was subsequently opened from this main commit and remains unverified.
- Post-merge Mainland Windows [run #51579032455](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51579032455): **30/30 jobs successful, zero failed**. Xianyu profit job `159416163391`: **173 tests passed in 2.89s**, `SELF_TEST_OK`, PyInstaller 6.22.3, standard EXE built, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0), standalone ZIP uploaded. Xianyu standalone artifact `17764329138` (29,620,171 bytes; artifact ZIP SHA256 `6ce61a681f4c20859c5a011c06f9ee84f199283158ee6251db2877a881f1b162`). Downloaded outer ZIP CRC passed; inner delivery ZIP 14,804,214 bytes, CRC passed, SHA256 `aa9b2cfe2858b9ad9ab3c2e9ba24b6db60b22c105206ea428286a83032934bbd`; contains EXE (15,086,106 bytes, SHA256 `98a53891937092d031a8c0fa1c019718bb1ce2d23f8881da5f88a76f1669ef2b`), UTF-8 README and Chinese manual section 21. These are build/self-test results, not a genuine interactive Windows user acceptance test.
- Post-merge main customer package artifact `17765573040` (774,979,166 bytes; GitHub artifact digest `sha256:d918a6060729d8035cc659cb42ddec15666d66e1b15854ae44e45c17d5140ea4`); manifest artifact `17766216009`. Direct download of the 775 MB outer artifact was attempted but failed; instead all 8 chunk-group artifacts were downloaded: 01 `17764818809`, 02 `17765911808`, 03 `17766310503`, 04 `17765253950`, 05 `17765951755`, 06 `17764968459`, 07 `17765214282`, 08 `17765777084`. Each group ZIP CRC passed. All **37/37** 20 MiB chunks (last chunk smaller) matched the manifest byte counts and SHA256. Reconstructed customer ZIP size **774,758,588 bytes**, SHA256 **`338682f0c306e4d8c312f3f0bf75c6c7c2c5e6da52e3b573f4a30b992efd3aac`**, matching the Manifest SHA256 exactly; reconstructed ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals** (plus manuals index README). All executable/manual paths are enumerated in Manifest and the reconstructed archive; bundle descriptions/catalog contain six series: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. Prices remain suggestions, not sales evidence. All archive entries have timestamp **2026-12-24 11:55:40 UTC**.
- Latest ABE scheduled [run #51682285947](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51682285947): build and deploy **2/2 successful**, **1,222 tests passed in 6.82s**, Pages artifact `17805804854` (47,513 bytes; digest `sha256:6a0b83af1bf3b405ff5d6985adc19945f4921aa12484b29061e41c4a8c8350a1`). The earlier main-push ABE #51579032489 also succeeded 2/2 with 1,221 tests; no failed jobs in latest inspected runs.
- Latest product development PR [#242](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/242) adds SKU average net profit per unique SKU-order to the SKU summary UI/CSV and manual section 22; Windows run [#51713590022](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51713590022) was queued at this checkpoint, so no test/build result or merge is claimed.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Embedded Ed25519 key in `src/license.py` DER SHA256 remains `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; configured key in `config/mainland_license_public_key.pem` DER SHA256 remains `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. No private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI/data/backup restore acceptance and seller-key match plus real issue/activate/close/restart remain outstanding.


# Follow-up — 2026-12-25 (PR #242 Windows partial evidence)

- PR [#242](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/242), head `545bd767156b3d3071a771427e61a08f85a7e3f1`, adds per-SKU average net profit per unique SKU-order to the SKU summary result, desktop display and aggregate-only CSV, with Chinese manual section 22 and regression assertions. Candidate [Mainland Windows #51713590022](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51713590022) has 30 jobs; at latest inspection 7 succeeded, 18 running, 5 queued, zero failures. The Xianyu profit job `159863252832` completed successfully: **173 tests passed in 2.18s**, `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test completed successfully (exit 0), standalone artifact uploaded as `17820710273` (29,627,055 bytes; SHA256 `58369fd9e680d5f15fb322247bd772241b21320394b81627fd17f1a1f0fc2585`). Downloaded artifact outer ZIP CRC passed; inner delivery ZIP 14,807,707 bytes, CRC passed, SHA256 `a932bee57acb00b9ad624a74bb347f19e8e0ac68dd2a31c910cc9298cfbc7b6b`; contains EXE 15,089,716 bytes (SHA256 `db8d0857da8f6492b63cba644c1a94ce5b4c6728b5eb3cf5e9aa3e80ea4cb2d0`), UTF-8 README and updated manual. This is a PR candidate artifact; do not call it a main release. PR #242 remains unmerged until all 30 Windows matrix jobs pass.


# Follow-up — 2026-12-25 (PR #242 merged; Main #742 queued)

- Repository main before merge was `6c6a68ede37f186e9987204a396b69cedb96b9df`; open PR list was empty. PR [#242 — add average net profit per unique SKU order](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/242) added `单均净利润(元)` to SKU summary, desktop summary, aggregate CSV, and Chinese manual section 22. Calculation is cumulative SKU net profit divided by unique SKU-order count; repeated rows for the same SKU in one order count once in the denominator while all row amounts remain accumulated.
- Candidate Mainland Windows [#741](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51713590022), head `545bd767156b3d3071a771427e61a08f85a7e3f1`, completed successfully. Full jobs endpoint: **48/48 successful, zero failed**. Xianyu profit job `159863252832`: **173 tests passed in 2.18s**, `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0); standalone EXE/ZIP artifact `17820710273`. Candidate full-package artifacts include manifest `17820970288`, package `17820318321` (series archive) and eight chunk artifacts; candidate artifacts are not main release artifacts.
- PR #242 squash-merged as `6c6a68ede37f186e9987204a396b69cedb96b9df`. New main HEAD is this merge commit. Post-merge Mainland Windows [#742](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51780058390) and ABE [#690](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51780058433) were queued at checkpoint time; do not treat PR #741 candidate package as a post-merge main customer package.
- Latest completed pre-merge main Mainland Windows [#740](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51579032455) succeeded. Manifest artifact `17766216009` independently downloaded and inspected: declared ZIP size **774,758,588 bytes**, SHA256 `338682f0c306e4d8c312f3f0bf75c6c7c2c5e6da52e3b573f4a30b992efd3aac`, CRC passed, 100 entries / 98 files / 47 EXEs / 47 manuals, all package timestamps `2026-12-24 11:55:40`. Bundle catalog: A Office 5 / ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customers & Personal Affairs 3 / ¥19.9; F Full Series 46 apps + launcher / ¥39.9 (price unvalidated). The main package artifact is `17765573040` (774,979,166 bytes), but direct artifact download failed in this run; therefore the full ZIP itself was **not** independently reconstructed or CRC-checked here. Manifest values are not a substitute for the ZIP inspection.
- Latest completed ABE [#689](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51736591098) succeeded: Build and Deploy both successful; Pages artifact `17829596785`.
- Final acceptance remains pending: embedded Ed25519 key and configured PEM mismatch; do not guess or replace either key. Real Windows GUI activation, restart persistence, and seller-key correspondence are not verified. User must provide only the public PEM or SHA256 fingerprint exported locally from the original seller private key; never request or transmit the private key.


- Package ZIP reconstruction completed after downloading all eight Main #740 chunk artifacts: `17764818809`, `17765911808`, `17766310503`, `17765253950`, `17765951755`, `17764968459`, `17765214282`, `17765777084`. All 8 outer ZIP CRC checks passed; all 37 inner chunk byte counts and SHA256 values matched `chunk-groups.json`; reconstructed ZIP size **774,758,588 bytes**, SHA256 `338682f0c306e4d8c312f3f0bf75c6c7c2c5e6da52e3b573f4a30b992efd3aac`, matching manifest. Final ZIP CRC passed; **100 entries / 98 files / 47 EXEs / 47 product manuals** plus `说明书/README.md`; exact EXE/manual paths match inspection manifest. All file timestamps are `2026-12-24 11:55:40`. The manifest artifact is `17766216009`; package artifact `17765573040`. This is Main #740 (PR #240 code), not the post-PR #242 main package.
- At the next check, post-merge main Mainland Windows [#742](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51780058390) was still running/queued (no failures reported yet; no final customer package artifact yet). ABE [#690](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51780058433) completed Build and Deploy successfully; Pages artifact `17845878403`.
- Follow-up CSV import usability fix PR [#244](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/244) adds a bounded duplicate-ID error summary (first 10 IDs plus total count) and an all-or-nothing regression test for 12 duplicates. Commit head `a0cb5447f90cf7c97151d10120c7fced13421606`; candidate Mainland Windows [#743](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51780223020) was queued at checkpoint time. Not merged.

- Latest post-merge main #742 follow-up: at `2026-12-25T11:50Z`, REST reports **47/48 jobs successful, 1 customer-delivery package job still in progress, zero failed**. Xianyu profit job `160077181312`: **173 tests passed in 2.75s**, `SELF_TEST_OK`, frozen EXE self-test passed (exit 0), product artifact `17846610945`. No completed full customer package artifact was available at this checkpoint.
- PR #244 candidate Mainland Windows [#743](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51780223020): at `2026-12-25T11:50Z`, **28 successful, 18 in progress, 1 queued, zero failed** (47 total jobs). Xianyu profit job `160077715254`: **174 tests passed in 3.20s**, `SELF_TEST_OK`, frozen EXE self-test passed (exit 0), product artifact `17846896615`. Candidate not yet complete and not merged.
- ABE #690 Build/Deploy both succeeded; Build job `160077180226` reports **1,222 tests passed in 6.73s**. One external source returned HTTP 502 and was handled by the documented fallback; do not interpret fallback output as fresh live market data.

- Main #742 Xianyu profit product artifact `17846610945` was downloaded and inspected independently while the full-series package job remained in progress. Outer ZIP CRC passed; contains EXE (15,088,270 bytes, SHA256 `538431676f4b7f6a6a54f21d09f28c947266758b1998b54ab07bd7cb0525b7dc`) and nested delivery ZIP (14,806,468 bytes, SHA256 `df9cdd06a48787afc984935bb2b78cc6a21bf70c394a836d3379d1344885cf3e`). Nested ZIP CRC passed and contains EXE, `README-mainland.txt`, and manual `说明书/27-闲鱼订单利润与售后成本核算助手-用户说明书.md`. This is a product-specific Main #742 build artifact, not proof that the full 47-product package job has completed.

- Subsequent artifact listing for Main #742 shows `mainland-phase1-customer-package` artifact `17846771244` (774,983,640 bytes) and `mainland-phase1-series-packages` artifact `17845324688` (760,339,849 bytes). However, the workflow remains `in_progress` with package job `160078477038` still running; no matching final manifest/chunk artifacts are yet listed. Do not declare #742 package verified or complete until the job concludes and the actual ZIP/manifest checks finish.


# Release checkpoint — 2026-12-26 (Main #742 package independently reconstructed; PR #244 extended)

- Current main HEAD: `6c6a68ede37f186e9987204a396b69cedb96b9df`, merge of [PR #242](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/242). Open PRs at this checkpoint: [#243](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/243) documentation checkpoint and [#244](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/244) CSV import duplicate-message usability fix.
- Post-merge Mainland Windows [#742](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51780058390), head `6c6a68ede37f186e9987204a396b69cedb96b9df`: **30/30 jobs successful, zero failures**. Xianyu profit job `160077181312`: **173 tests passed in 2.75s**, `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test passed (exit 0), standalone artifact `17846610945`. Downloaded product ZIP outer CRC passed; outer SHA256 `3ffa3a74998d834fa3ad99f91a53c902458fe9188a1ad5e75df5588d4cc372f1`. Nested delivery ZIP size 14,806,468 bytes, CRC passed, SHA256 `df9cdd06a48787afc984935bb2b78cc6a21bf70c394a836d3379d1344885cf3e`; contains one EXE (15,088,270 bytes, SHA256 `538431676f4b7f6a6a54f21d09f28c947266758b1998b54ab07bd7cb0525b7dc`), UTF-8 README and Chinese manual section 27. This is the product-specific artifact, not a substitute for the full customer package.
- Main #742 customer package artifact `17846771244` (774,983,640 bytes; GitHub artifact digest `sha256:630415404c0b94fd42f7ae44b6176b43140af9b6d00bd867981aab41d15e5b93`); manifest artifact `17847090186`. Direct download of the 775 MB artifact failed in this run; all 8 package-part group artifacts were downloaded and verified: 01 `17845404778`, 02 `17847095130`, 03 `17846027873`, 04 `17845359754`, 05 `17846389433`, 06 `17847310374`, 07 `17846298149`, 08 `17847155776`. Each group ZIP CRC passed; all **37/37** chunks matched manifest byte counts and SHA256. Reconstructed customer ZIP size **774,762,439 bytes**, SHA256 **`531334f129d9a8631e9119f28227bfea65fda3156dab6a8d153f6819d34be2e4`**, exactly matches Manifest; reconstructed ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals**, plus the manuals index README. All EXE paths and all 47 manifest-listed manual paths match. All ZIP entries timestamped **2026-12-25 11:51:04 UTC**. Manifest bundle descriptions: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. Suggested prices are not sales evidence.
- Latest scheduled ABE [#692](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51860803506), head `6c6a68ede37f186e9987204a396b69cedb96b9df`: Build and Deploy **2/2 successful**; Build job `160335101201` reports **1,222 tests passed in 10.38s**; Pages artifact `17877846001` (47,513 bytes; SHA256 `b8c613102b8a7b6cb2036330e1c2325a72f4733cbeb244b03ecd80f14dd431d0`). The business engine recorded an external source HTTP 502 and used its documented fallback; this is not evidence of fresh live-source data.
- PR [#244](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/244) was extended on branch `fix/xianyu-csv-duplicate-import-summary-20261225`, latest commit `57524cabad94595e115eda6c9ab7dcb8d829e6fe`. In addition to bounding duplicate IDs already present in the local ledger, the import path now detects repeated IDs within the incoming CSV in O(n) time, reports the duplicate count and at most 10 examples, and preserves all-or-nothing persistence. Added a regression test proving an internal duplicate batch does not change the existing JSON ledger, plus Chinese manual section 23. Candidate Mainland Windows [#744](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/51883245269) was queued when checked; no test or EXE result for this updated head is claimed. Do not merge until all required Windows jobs and frozen EXE checks pass.
- Authorization remains **PENDING FINAL ACCEPTANCE**. The embedded Ed25519 public key in `src/license.py` and configured key in `config/mainland_license_public_key.pem` remain mismatched (DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741` vs `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`). No private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI/use and backup/restore acceptance, seller-key match, and real issue/activate/close/restart verification remain outstanding.


# Release checkpoint — 2026-12-29 (Main #754 full package independently reconstructed)

- Main HEAD: `5bcb4b2c1dc8edbacd4f8500e913a9eb0ab91acd`, current main push run [Mainland Windows #754](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52282919477). The main commit includes the quarterly zero-denominator regression test from [PR #250](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/250); the PR is merged. At initial checkpoint, #251 (Main #749 release note), #252 (manual field-list correction from pre-PR #250 base), and #253 (Main #751 release note) were open but stale; they were subsequently closed as superseded. Current open PRs are #254 (weighted quarterly refund-ratio regression plus manual correction) and this documentation PR #255.
- Main #754 [Actions](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52282919477): **30/30 jobs successful, zero failed**. Xianyu profit job `161687332382`: **177 tests passed in 2.92s**, source self-test passed, PyInstaller 6.22.3 standard EXE build succeeded, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0), standalone delivery ZIP uploaded as artifact `18044718541`. Downloaded and inspected: outer ZIP CRC passed; nested mainland delivery ZIP CRC passed, size **14,808,242 bytes**, SHA256 **`3858d3ad593ea8e6d320a61864ec76f7ada66c9e750e85e8e8421d64ab67ea4d`**; contains EXE, README and manual 27. EXE size **15,089,894 bytes**, SHA256 **`a8cacea122539ec78125e7970c475acdc5965055e6457cabf3a5ae92b9234818`**. The manual includes quarterly refund-ratio explanation and CSV export, but its section 13 field list omitted the ratio; PR #254 corrects that documentation and adds a weighted-aggregation regression.
- Main #754 customer package artifact `18043424202` (outer artifact size **774,995,855 bytes**, GitHub artifact digest `sha256:823f330eded6d19908f43fe54eac3e64ff555a94bbb6f186d887d9b99a50b8fd`); manifest artifact `18046110071` (5,096 bytes, digest `sha256:2245d093fe2f80490237f1d43fc6fcf04afd475bbe87953e51e115eb204b8fcd`). Direct download of the 775 MB customer artifact failed, so the exact eight group artifacts were downloaded and independently checked: 01 `18043513848`, 02 `18043768778`, 03 `18044967211`, 04 `18045745763`, 05 `18044787404`, 06 `18043519083`, 07 `18043524022`, 08 `18044183389`. All **8/8 group ZIP CRCs passed**; all **37/37 chunk lengths and SHA256 values matched** `chunk-groups.json`. Reconstructed archive size **774,774,153 bytes**, SHA256 **`552399b2f85615d33c0723dc1301f1109053ae00d8fc213c3e5293922f120d38`**, exactly matching manifest. Final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals**, plus the manual index README. All package timestamps are **2026-12-28 11:16:58 UTC**. Bundle descriptions in `package/套餐说明.txt` and `package/分类套餐目录.md`: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. Prices remain suggestions, not sales evidence. The downloaded package includes the corrected manual content from the quarter-refund feature but section 13's explicit field list still needs the PR #254 wording update.
- Latest scheduled ABE [#706](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52399560052), head `5bcb4b2c1dc8edbacd4f8500e913a9eb0ab91acd`: Build and Deploy **2/2 successful**; Build job `162084250290`: **1,226 tests passed in 6.40s**, business engine and both product factories completed, Pages artifact `18094256251` (47,518 bytes; digest `sha256:25974ac3e5bfbe87ecc73c6d28dbbc77cb18b1d899845cc84b14bcb35dd6d719`). The business-engine log reports a non-fatal external source HTTP 502 and documented fallback; this is not live-source success.
- Current key mismatch is still documented and unchanged: `src/license.py` embedded Ed25519 public key DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; `config/mainland_license_public_key.pem` DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. No private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI/use, backup/restore, seller-key match, and real issue/activate/close/restart acceptance remain incomplete. Release remains **PENDING FINAL ACCEPTANCE**.


# Release checkpoint — 2026-12-29 (PR #254 merged; post-merge main workflows queued)

- Main HEAD after PR [#254](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/254) squash merge: `9f5ef033e7f2169801f1c9b694e94b6ef3ef2cdb`. The PR adds a weighted quarterly refund-ratio regression: two detail rows for one order plus a second order produce 30.00 refund / 500.00 buyer-paid = **6.00%**, rather than an unweighted mean; it also verifies unique order count, CSV output and omission of private order/record IDs. Manual 27 section 13 now explicitly lists `售后退款占比(%)`, the aggregate formula, two-decimal rounding and zero-denominator blank behavior.
- PR #254 candidate Mainland Windows [#755](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52435995750), head `41a4469f979fdb653954d385e4f97b9f6071cb06`: **30/30 jobs successful, zero failed**. Xianyu profit job `162207112211`: **178 tests passed in 2.71s**, source self-test `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0), standalone ZIP artifact `18108434586`. Only after those checks passed, PR #254 was squash-merged as the main HEAD above.
- Main push Mainland Windows [#754](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52282919477) was built from parent main `5bcb4b2c1dc8edbacd4f8500e913a9eb0ab91acd` before PR #254; it completed **30/30 jobs successfully**. Xianyu profit job `161687332382`: **177 tests passed in 2.92s**, `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test passed. Because PR #254 changes tests/manual only, product source in #754 is unchanged by the merge, but #754 is not a build whose head SHA equals current main `9f5ef033...`. Post-merge exact-HEAD builds are queued below; do not relabel #754 as an exact-HEAD build.
- Main #754 customer package artifact `18043424202` (outer artifact 774,995,855 bytes; GitHub artifact digest `sha256:823f330eded6d19908f43fe54eac3e64ff555a94bbb6f186d887d9b99a50b8fd`); manifest artifact `18046110071`. Direct customer artifact was not used as the final archive. Downloaded the eight package-part artifacts: 01 `18043513848`, 02 `18043768778`, 03 `18044967211`, 04 `18045745763`, 05 `18044787404`, 06 `18043519083`, 07 `18043524022`, 08 `18044183389`. All **8/8 group ZIP CRCs passed**; all **37/37 chunks** matched manifest byte counts and SHA256. Reconstructed ZIP size **774,774,153 bytes**, SHA256 **`552399b2f85615d33c0723dc1301f1109053ae00d8fc213c3e5293922f120d38`**, exactly matching manifest; final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals**, plus `package/说明书/README.md` index. All archive entries timestamped **2026-12-28 11:16:58 UTC**. The reconstructed package is independently verified for parent main #754, not exact post-merge main #756.
- Main #754 catalog: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full suite 46 business apps + launcher / ¥39.9. These remain suggested prices, not sales evidence. The package states local Windows operation without VPN, ChatGPT or external AI, and default user data under `%LOCALAPPDATA%\\MainlandBusinessTools`.
- ABE [#705](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52282919332), on parent main `5bcb4b2c...`: Build/Deploy **2/2 successful**; Build job `161687330615`: **1,226 tests passed in 5.65s**; Pages artifact `18043473618` (47,498 bytes; digest `sha256:032738569c2d8f68f4233e4fb6f1de4ff74bf0011363d0528d99ba4609148bd3`).
- Exact post-merge main runs are now queued: Mainland Windows [#756](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52507709725) and ABE [#709](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52507709734), both for head `9f5ef033...`. No completion or artifact claim is made for these queued runs yet.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Current `src/license.py` embeds an Ed25519 public key whose DER SHA256 is `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; `config/mainland_license_public_key.pem` has DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. No seller private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI issue/activate/close/restart and real-user backup/restore acceptance remain outstanding.


# Release checkpoint — 2026-12-30 (Main #756 exact product source package independently verified)

- Repository main HEAD at this checkpoint: `ef07a49b0361d9ec2981ba624a2cff95522c1a3b`, documentation-only merge of [PR #256](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/256). The product-code parent remains `9f5ef033e7f2169801f1c9b694e94b6ef3ef2cdb` (PR #254 merged). Mainland Windows [#756](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52507709725) completed successfully for that product-code SHA; the workflow job listing returned **30 jobs, 30 successful, zero failed**. Because #256 changed only release documentation, #756 is valid evidence for the unchanged product code but is not an Actions run whose head SHA equals documentation HEAD `ef07a49...`.
- Main #756 standalone Xianyu profit artifact `18138248019` (29,629,648 bytes; GitHub artifact digest `sha256:827caccb7464d8522aa7557d25207bc30aee3966c99ee5355a7f8c1838f949e0`) was downloaded and inspected. Outer ZIP CRC passed. Nested delivery ZIP: 14,809,263 bytes, SHA256 `41ddf68157fba785aba2b10e62d4bc0c12d207b639b0569af4a833d65efd244e`, CRC passed; contains EXE (15,090,699 bytes, SHA256 `002bbaadaf544cfbfb862519b588e39843a8309ccc2791fdefbe993afcfb8765`), README and Chinese manual 27. This run's job-list page did not expose a distinct Xianyu profit job row, so no per-product test count is newly asserted here.
- Main #756 full customer artifact `18138877197` (774,985,384 bytes; GitHub digest `sha256:5c7e782d9692b459809a92c00330b585a4458591528171c7114d5c304ee7402a`); manifest artifact `18139256902` (5,097 bytes; digest `sha256:6323b35ff12a99aaec2e703cb3090953acdbe9edd8e9c0380af7fc2d14cfbff9`). Direct download of the full customer artifact was not relied upon. Downloaded and inspected all eight package-part artifacts: 01 `18140025370`, 02 `18139921107`, 03 `18139541876`, 04 `18140085284`, 05 `18139546137`, 06 `18139271945`, 07 `18140320204`, 08 `18139477019`. All **8/8 group ZIP CRCs passed**; all **37/37 chunks** matched the manifest's byte counts and SHA256. Reconstructed ZIP size **774,764,470 bytes**, SHA256 **`546bffafd5e96c0235d80c8ec4987690a47e693818c69843594551048fda9299`**, exactly matching the manifest; final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 manifest-listed product manuals**, plus the manual index README. All EXE paths and all 47 manual paths match the manifest. All ZIP entries timestamped **2026-12-29 11:13:24 UTC**.
- Bundle catalog from the reconstructed archive: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. These are suggested prices, not verified sales.
- Latest ABE on current main documentation HEAD: [#710](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52507800679), head `ef07a49...`: Build and Deploy **2/2 successful**; Build job `162445897348` log reports **1,227 tests passed in 7.96s**, product factories completed, Pages artifact `18137913513` (47,533 bytes; digest `sha256:2a1168c0f1c931fb1716bf302b3528d3b27056453901d2c8e4efe04d5118ebb6`). External market source returned HTTP 502 and the documented fallback was used; this is not live-source success.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Embedded public key in `src/license.py` and configured key in `config/mainland_license_public_key.pem` remain different (DER SHA256 prefixes `B64663DA` vs `7AEA3764`). No seller private key was accessed, requested, uploaded, generated, guessed or replaced. Genuine Windows GUI/use, real backup/restore, seller-key match and real issue/activate/close/restart acceptance remain outstanding.


# Follow-up — 2026-12-30 (PR #258 merged; candidate package independently verified)

- PR [#258](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/258) was squash-merged after candidate Mainland Windows [#758](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52664841362) completed. Candidate head: `3914b97e82597cfc0becd304cc70008416391974`; merge commit: `7d8f27d065c89bbcbd0c647f8ade78de619b61ae`. The Actions jobs endpoint returned **30 jobs, 30 successful, zero failed**. Artifact `mainland-xianyu-profit-windows` is present as artifact `18205049059`; the first-page jobs response did not expose a distinct Xianyu profit job row, so this checkpoint does not assert an exact Xianyu test count.
- PR #258 bounds local ledger startup reads to 50 MiB, checks actual bytes read after stat, and rejects more than 100,000 records before normalization or replacement. Added regression tests verify oversized files and row-count overflow are rejected without modifying the source ledger. Manual 27 documents the limits and safe recovery. No external network or AI dependency was added.
- PR #258 candidate full customer artifact `18205376833`; manifest artifact `18204882786`; package-part artifacts 01–08: `18205726186`, `18203854805`, `18204179246`, `18205406700`, `18204119429`, `18204274055`, `18206095497`, `18204757961`. All **8/8 group ZIP CRCs passed**, all **37/37 chunks** matched manifest byte counts and SHA256. Reconstructed candidate ZIP size **774,776,180 bytes**, SHA256 **`4730c6fdf0b55ad8b1b9df0f20597c466a77176360eb641c6bc19a79f3182118`**, matching the manifest; final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals**, plus the manual index. All entries timestamped **2026-12-30 02:47:14 UTC**. This is a PR #258 candidate package, not yet a post-merge main push package.
- Candidate bundle catalog: A Office 5 / ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. Prices remain suggested, not verified sales.
- The latest pre-merge exact product-source main package remains Main #756 (head `9f5ef033...`), independently reconstructed as documented above. No post-merge Main Windows run for merge commit `7d8f27d...` was returned by the commit-workflow lookup in this checkpoint; do not relabel the PR #258 candidate as a post-merge main package.
- ABE [#710](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52507800679) on documentation main `ef07a49...`: Build/Deploy **2/2 success**, **1,227 tests passed in 7.96s**, Pages artifact `18137913513`. The external market source returned HTTP 502 and the documented fallback was used; not a live-data success.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Embedded key and configured PEM still differ (DER SHA256 prefixes `B64663DA` vs `7AEA3764`). No private key accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI issue/activate/close/restart and real-user backup/restore acceptance remain outstanding.


# Release checkpoint — 2026-12-31 (Main #759 package independently reconstructed; PR #260 in validation)

- Current main HEAD at inspection: `8798e2c4606befcf132a6b331886292dba9ca2ea`, documentation-only merge of PR [#259](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/259). Latest product-code main commit: `7d8f27d065c89bbcbd0c647f8ade78de619b61ae`, merged from [PR #258](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/258). Main Mainland Windows [#759](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52743666783) ran on that exact product commit; **30/30 successful, zero failed**. Xianyu profit job `163242913101`: **180 tests passed in 3.05s**, `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0), standalone artifact `18238366834`.
- Downloaded and inspected standalone Xianyu artifact `18238366834`: outer ZIP **29,630,209 bytes**, SHA256 `2178b6758e66ab57620f0c73fc908632d6dddfe09c6e3f285ee391f258c6d33e`, CRC passed. Inner delivery ZIP **14,809,637 bytes**, SHA256 `40e625593b2725269d1aa991f4d6740279e311fc0326beea8ef49d266fcc0c46`, CRC passed; contains EXE **15,090,930 bytes**, SHA256 `0a0b693251ec2dcb3c80cb38bb8fa0b89e3e718fd73cbe0648ac21fb31b146ef`, UTF-8 README and manual 27.
- Main #759 customer artifact `18237383020` (774,990,341 bytes; GitHub artifact digest `sha256:f7e94ef138882721b94b3db1c011aff846ad66f9231ae79359c85599dd1a9eef`); manifest artifact `18237173556` (5,096 bytes; digest `sha256:aba2b4c1ae431d5bff28103efaf46239caed30d2ff34d985287ca44da62d9eb8`). Direct download of the 775 MB customer artifact failed; downloaded all eight package-part artifacts instead: 01 `18236789359`, 02 `18236574716`, 03 `18238181796`, 04 `18238470923`, 05 `18238685563`, 06 `18237268233`, 07 `18238077062`, 08 `18238331420`. All **8/8 group ZIP CRCs passed**, and all **37/37 chunks** matched manifest byte counts and SHA256. Reconstructed archive **774,769,565 bytes**, SHA256 **`77346700f786f6a3654db9eb880f21565df33964026d42320bc2a0fbdea4acb3`**, exactly matching manifest; final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals** plus manual index README. All 47 EXE paths and 47 manual paths match manifest; all entries timestamped **2026-12-30 11:53:10 UTC**. The 48th Markdown file is the package manual index, not a product manual.
- Bundle catalog inspected from `package/分类套餐目录.md` and `package/套餐说明.txt`: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. Prices remain suggestions, not sales evidence. Manifest bundle descriptions and archive catalog agree.
- ABE [#714](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52743924722) on documentation main `8798e2c...`: Build/Deploy **2/2 successful**; Build job `163243786632`: **1,229 tests passed in 7.08s**, business engine and both product factories completed, Pages artifact `18238172711` (47,515 bytes; digest `sha256:ba86beab1b237836bcee7078d0ed72d85f4d2d9609f1ef07f3f982886dee92c4`).
- New [PR #260](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/260) adds monthly average net profit per unique order to the Xianyu monthly summary model, Windows desktop summary and monthly CSV, with a multi-SKU/unique-order regression test, privacy assertions and manual 27 section 25. It is open; candidate Mainland Windows [#760](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52889900113) was queued at inspection. Do not merge until all 30 jobs, Xianyu regression tests, source self-test, PyInstaller and frozen EXE self-test pass.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Embedded Ed25519 public key in `src/license.py` has DER SHA256 `B64663DA16A11E9E927D2FAE897973373ADBEA81B45D300C208ACF4F2896E741`; configured key in `config/mainland_license_public_key.pem` has DER SHA256 `7AEA3764E5D59B0C2502CCD302CBBBBC79CD96555AE2D5472477B5E473A2E961`. No seller private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI/use, real backup/restore, seller-key match and real issue/activate/close/restart acceptance remain outstanding.

# Automation checkpoint — 2026-12-31 (PR #262 merged; post-merge Main #763 queued)

- Main HEAD after merge: `97e11297e71fa9d07a9e3d5b132268fa11f7259e`, squash merge of [PR #262](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/262). The PR adds monthly average net profit per unique order to the monthly summary model, desktop summary and aggregate-only monthly CSV; manual 27 section 25 documents the definition. Regression fixture covers a two-line multi-SKU order plus a second order, UTF-8 BOM and privacy-safe aggregate export.
- PR #262 candidate Mainland Windows [#762](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52890127094), exact head `c1b4b7e48e10bd1dcc61729e1b72c61a0001912e): **30/30 jobs successful, zero failed**. Xianyu profit job `163739860783`: **181 tests passed in 2.67s**, source self-test and PyInstaller 6.22.3 succeeded, frozen EXE self-test exited 0, standalone artifact `18298747565` uploaded. PR #262 was squash-merged only after the full matrix passed; merge commit `97e11297e71fa9d07a9e3d5b132268fa11f7259e`.
- Previous candidate [#760](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52889900113) was cancelled/replaced after its Xianyu job `163739098618` exposed one test-fixture mismatch: 180 passed, 1 failed; the expected monthly net profit was 180.00 but actual was 156.00 because shared sample rows retained default expense/recovery values. The test fixture was corrected to explicitly zero all relevant expense/recovery fields on all three rows; product calculation code was unchanged. Replacement candidate #762 passed all tests. The cancelled #760 failure is resolved, not an outstanding mainline defect.
- Latest full main customer package available at this checkpoint is Main [#759](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52743666783), product head `7d8f27d065c89bbcbd0c647f8ade78de619b61ae`, before PR #262. Main #759 had **30/30 successful jobs**; Xianyu profit job `163242913101`: **180 tests passed in 3.05s**, `SELF_TEST_OK`, PyInstaller 6.22.3, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0). Customer artifact `18237383020`; manifest artifact `18237173556`; group artifacts 01–08: `18236789359`, `18236574716`, `18238181796`, `18238470923`, `18238685563`, `18237268233`, `18238077062`, `18238331420`.
- **Correction to the previous Main #759 package note:** in this run the eight group artifacts were freshly downloaded and independently checked. All 8 group ZIP CRCs passed; all 37 parts matched the manifest byte counts and SHA256. Reconstructed ZIP size **774,767,288 bytes**, SHA256 **`5c97fc552fcf7cb8b95f4547afe5efcb0805072b29148c51b6f1710af30caecc`**, exactly matching the current manifest; final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs and 47 manifest-listed product manuals**, plus manual index README. All entries timestamped **2026-12-31 03:02:52 UTC**. This verified archive supersedes the inconsistent size/hash values in the earlier Main #759 note.
- Bundle catalog read from the reconstructed ZIP: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. The package README says local Windows execution and default data path `%LOCALAPPDATA%\\MainlandBusinessTools`; these are suggested prices, not sales evidence.
- Post-merge Mainland Windows [#763](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52954354334), Windows EXE Build [#409](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52954354379), and ABE [#718](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52954354418) were queued at latest inspection on the exact new main HEAD. No post-merge customer package exists yet; do not label Main #759 as built from PR #262 merge commit. Latest completed ABE [#717](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52915805807) on pre-merge main `bdfde849f3ebb5e6741221259623d852abe5fd79`: build and deploy both succeeded; Pages artifact `18309431638` (48,132 bytes). This is pre-merge ABE evidence, not a post-merge run.
- PR #262 is merged; no other open PR was present in the open-PR listing immediately before merge. No seller key material was accessed or changed.
- Authorization remains **PENDING FINAL ACCEPTANCE**. Embedded Ed25519 public key in `src/license.py` and configured key in `config/mainland_license_public_key.pem` remain known to differ (DER SHA256 prefixes `B64663DA` vs `7AEA3764`). No seller private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI issue/activate/close/restart and real-user backup/restore acceptance remain outstanding.


# Automation checkpoint — 2027-01-01 (PR #264 open; current main audited)

- Current main HEAD at this checkpoint: `b06ff67e30e10a2e9bae2d594d67dd1e436c7ae2` (PR #263 documentation-only release record). Open PR audit: **none** before this run's new PR #264.
- Latest completed Mainland Windows workflow on main: [#763](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/52954354334), product head `97e11297e71fa9d07a9e3d5b132268fa11f7259e` (one docs-only commit behind current main). Jobs: **30/30 success, zero failed**. All 30 job records were inspected; there were no failed jobs and therefore no failed-job logs to retrieve. Customer artifact `18325187460` (`mainland-phase1-customer-package`, 774,995,010 bytes), Manifest artifact `18324369202`; group artifacts 01–08: `18324219496`, `18323924915`, `18325885995`, `18324673478`, `18326165272`, `18324369217`, `18325476993`, `18326165285`.
- The customer ZIP itself was downloaded as eight group artifacts and reconstructed in numeric part order. All 8 group ZIP CRC checks passed; 37/37 part byte counts and SHA256 values matched `package-chunks/chunk-groups.json`. Reconstructed customer ZIP: **774,773,278 bytes**, SHA256 **`781973d9bb07647aa3d52e886d318573d1d34b7672a9ab509276f2d96fca9d5a`**, exactly matching `Phase1-Mainland-Windows-Tools.zip.sha256` and the inspection JSON. Final ZIP CRC passed; inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals** plus a manual index README. All ZIP entry timestamps: **2026-12-31 11:17:38 UTC**. Both `package/套餐说明.txt` and `package/分类套餐目录.md` were read and inspected; six bundle descriptions and product counts/prices agree (A 5, B 17, C 17, D 4, E 3, F 46 business apps + launcher; prices remain suggested, not sales evidence).
- Latest ABE run: [#720](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53028682005), exact current main `b06ff67e30e10a2e9bae2d594d67dd1e436c7ae2`, scheduled run. Build and deploy **2/2 success**; artifact `18356016474` (`github-pages`, 47,294 bytes). Jobs inspected; no failed job logs were required.
- New [PR #264](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/264) adds quarterly average net profit per unique order to the quarterly model, desktop summary and aggregate-only UTF-8 BOM CSV; adds a regression test for a two-line multi-SKU order plus a second order; and documents the metric in manual 27 section 26. PR head `47637afa75cf8682e595b09f16fb49e894635620`, based on current main. The push triggered Windows EXE Build [#410](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53075214732), currently **in progress** at checkpoint. Do not merge until the Mainland Windows full matrix, Xianyu regression tests, source self-test, PyInstaller and frozen EXE self-test all pass.
- Main #763 predates current main by the documentation-only PR #263 commit, and predates PR #264's product change. It is a verified package for product head `97e11297...`, **not** a package containing PR #264. A new customer package for PR #264/main must be generated and independently checked after merge.
- Authorization remains **PENDING FINAL ACCEPTANCE**. The embedded Ed25519 public key in `src/license.py` and `config/mainland_license_public_key.pem` remain mismatched (previously recorded DER SHA256 prefixes `B64663DA` vs `7AEA3764`). No seller private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI/use, actual backup/restore, seller-key match, and real issue/activate/close/restart acceptance remain outstanding.


# Automation checkpoint — 2027-01-01 (PR #264 merged; candidate package independently verified)

- Main HEAD after merge: `5b6d8007328ed1d5e3c65e298870189b24c11e8c`, squash merge of [PR #264](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/264). PR adds quarterly average net profit per unique order to quarterly aggregation, Windows desktop summary and aggregate-only UTF-8 BOM CSV; manual 27 section 26 documents the calculation and detail-date quarter assignment.
- PR #264 validation: Windows EXE Build [#410](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53075214732) test and build jobs both succeeded. Mainland Windows candidate [#765](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53075553316) completed **30/30 jobs successfully, zero failed**. Xianyu profit job `164353002769`: **182 tests passed in 3.17s**, `SELF_TEST_OK`, standard PyInstaller EXE built, frozen EXE self-test exited 0, standalone artifact `18375382000`. Candidate was built from PR head `0164ea99725ef7fd6030271a1fb6fa4d76231985`, whose product code is the code merged to main. PR #264 was merged only after these checks passed; merge commit `5b6d8007328ed1d5e3c65e298870189b24c11e8c`.
- Initial candidate [#764](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53075229708) stopped by fail-fast: freight calculator test job reported **9 failed / 1,221 passed**. Job log showed the shared test fixture's default freight rate ended on 2026-12-31, while the run date was 2027-01-01; production rule-expiry logic correctly rejected it. PR #264 updates only the shared test fixture end date to 2099-12-31 and adds an explicit 2027-01-01 validity regression test; the test that verifies genuinely expired rules remains unchanged. Replacement candidate #765 passed the full 30-job matrix. The original failure is resolved in the merged test fixture, not a production freight calculation change.
- Candidate full customer package artifact from #765: `18374694755` (`mainland-phase1-customer-package`, GitHub artifact ZIP 774,987,041 bytes; artifact digest `sha256:d158fa635135c41218e1f4ecfe555ca0f7c66f03b07686451fcb443ab5c24a07`). Manifest artifact `18376250862`; group artifacts 01–08: `18376250865`, `18375598614`, `18376087012`, `18376176696`, `18375901709`, `18375652356`, `18374948912`, `18376310485`.
- Direct download of the 775 MB outer customer artifact was unavailable, so all eight group artifacts were downloaded and checked, then their 37 constituent parts were reassembled in manifest order. All 8 group ZIP CRC checks passed; all 37 part byte counts and SHA256 values matched `package-chunks/chunk-groups.json`; reconstructed customer ZIP **774,766,283 bytes**, SHA256 **`92e76062f4ec10122cd91bcc8d5ad6d5618904a58a7d3d7ca503b4ddce9db267`**, matching the manifest and inspection JSON; final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals**, plus README/manual index and package catalog. ZIP entry timestamps: **2027-01-01 02:29:02–02:29:04 UTC**. The package's `套餐说明.txt` and `分类套餐目录.md` were read; bundle counts/prices agree: A 5 / suggested ¥29.9; B 17 / ¥29.9; C 17 / ¥29.9; D 4 / ¥29.9; E 3 / ¥19.9; F 46 business apps + launcher / ¥39.9. Prices are suggestions, not sales evidence. This is a PR #264 candidate package; it is not labeled as a post-merge main run package.
- Post-merge Main [#767](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53133188442) was queued on the merge commit and was still running at checkpoint; several jobs remained in progress. Do not claim a post-merge main customer package until #767 completes and its artifact is independently verified.
- ABE [#721](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53103790369) on the pre-merge main failed at pytest: **9 failed / 1,221 passed**, same expired shared freight test fixture. The fix is included in merged PR #264. Post-merge ABE [#722](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53133188509) on exact main `5b6d8007...`: Build and Deploy **2/2 success**, **1,232 tests passed in 6.78s**, business engine and product factories completed; Pages artifact `18399496497` (47,305 bytes, digest `sha256:dd84f58c0cf03cc420d320527834feb912194c67005955727c8c1f7e7260d5ad`).
- Open PR audit after #264 merge: **none**. Windows EXE Build [#411](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53133188462) on the merge commit: test and build jobs both succeeded.
- Authorization remains **PENDING FINAL ACCEPTANCE**. The embedded Ed25519 public key in `src/license.py` and configured key in `config/mainland_license_public_key.pem` remain mismatched (previous DER SHA256 values begin `B64663DA` and `7AEA3764`). No seller private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI activation, close/restart persistence and real-user backup/restore acceptance remain outstanding.


# Automation checkpoint — 2027-01-02 (post-merge Main #767 package independently verified)

- Current main HEAD: `5b6d8007328ed1d5e3c65e298870189b24c11e8c`, squash merge of [PR #264](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/264). [PR #265](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/265) was closed as superseded by this corrected audit. Current open PRs: [#266](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/266) (quarterly loss-order rate feature; validation pending) and [#267](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/267) (this updated release record).
- Post-merge Mainland Windows [#767](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53133188442) ran on exact main HEAD `5b6d8007328ed1d5e3c65e298870189b24c11e8c`: **30/30 jobs successful, zero failed**. Xianyu profit job `164534097398`: **182 tests passed in 2.74s**, `SELF_TEST_OK`, PyInstaller **6.22.3**, standard EXE build successful, frozen EXE self-test `FROZEN_EXE_SELF_TEST_OK` (exit 0), standalone artifact `18398558569` (29,630,728 bytes; GitHub artifact digest `sha256:c87b3f42d5876a65f236b1362cccb66373e2059c57ad547bc8ec5cfec203252f`). Its ZIP was downloaded and CRC-checked: EXE 15,091,089 bytes; inner delivery ZIP 14,810,029 bytes; inner ZIP contains EXE, UTF-8 README and manual 27. Inner ZIP SHA256 `f6249244e065a7f8f9d2446ff2a1b3d7b76ea27860d46c2e7962c01ffe2074a1`.
- Main #767 customer package artifact `18399273541` (`mainland-phase1-customer-package`, 774,985,982-byte GitHub artifact ZIP; artifact digest `sha256:01274b12cae4ab5185f27967fbe59464ef040fcd8258a7aaef1269ee98da2002`); manifest artifact `18399293457` (5,094 bytes; digest `sha256:b9119cd34ca9888f560bf68811b70021918e1091499de966c5d763a765470a22`). Eight package-part artifacts 01–08: `18399945018`, `18399188861`, `18397904809`, `18399306485`, `18398189054`, `18398024642`, `18398368742`, `18399341624`.
- Direct full customer artifact was not needed: all eight part artifacts were downloaded and independently checked. All **8/8 group ZIP CRCs passed**; all **37/37 constituent parts** matched manifest byte counts and SHA256. Reconstructed archive **774,765,080 bytes**, SHA256 **`a29668f73ea628d69101ee54555ee473361640a23c4bee48d4c2cde84627d0c8`**, exactly matching the manifest and inspection JSON; final ZIP CRC passed. Inventory: **100 entries, 98 files, 47 EXEs, 47 product manuals** plus manual-index README and package catalogs. All entries timestamped **2027-01-01 11:43:22 UTC**. Exact executable and manual path lists match the manifest. Bundle descriptions agree: A Office 5 / suggested ¥29.9; B Store 17 / ¥29.9; C Finance & Transactions 17 / ¥29.9; D Contracts/Construction/Property 4 / ¥29.9; E Customer & Personal 3 / ¥19.9; F full series 46 business apps + launcher / ¥39.9. Prices remain suggestions, not sales evidence.
- ABE [#722](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53133188509) on exact main HEAD: Build and Deploy **2/2 successful**; build job `164534096635`: **1,232 tests passed in 6.78s**, business engine, product factory and Xianyu factory all completed. Pages artifact `18399496497` (47,305 bytes; digest `sha256:dd84f58c0cf03cc420d320527834feb912194c67005955727c8c1f7e7260d5ad`). Windows EXE Build [#411](https://github.com/Ldc-12/Chatgpt-business-automatic/actions/runs/53133188462) on the same HEAD: test and build jobs **2/2 successful**, artifact `18399167397` (11,124,948 bytes; digest `sha256:140b5c49610ced908f8051f2ed0153ac61b41b7bdce7085ce9387af52e33cc15`). No failed jobs were present in #767, #722 or #411; no failed-job log was applicable. The only previously observed failures for this product line were the #764/#721 stale test freight-rate fixture, corrected in merged PR #264; the replacement candidate and post-merge workflows passed.
- New [PR #266](https://github.com/Ldc-12/Chatgpt-business-automatic/pull/266) adds quarterly loss-order count/rate by first summing each order's detail-row net profit within a quarter, then counting only negative aggregate orders. It updates desktop summary, aggregate-only UTF-8 BOM CSV, adds a multi-SKU/zero-profit/privacy regression test and Chinese manual 27 section 27. PR head latest commit `cb64ec5415d19debcdd053176adf62a109ebd830`; the first draft test expectation was corrected from 0.00 to 10.00 after manually reconciling the fixture math. **No Actions run/check has yet been returned for this final PR head; do not merge until the full Mainland Windows matrix, product tests, source self-test, PyInstaller and frozen EXE self-test pass.**
- Authorization remains **PENDING FINAL ACCEPTANCE**. The embedded Ed25519 public key in `src/license.py` and configured key in `config/mainland_license_public_key.pem` remain mismatched (previously verified DER SHA256 values begin `B64663DA` and `7AEA3764`). No seller private key was accessed, requested, generated, guessed, uploaded or replaced. Genuine Windows GUI/use, actual backup/restore, seller-key match, and real issue/activate/close/restart acceptance remain outstanding.
