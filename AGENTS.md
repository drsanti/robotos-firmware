# Firmware distribution

This is the canonical public prebuilt firmware repository. Keep both board
bundles at the same release version. Publish only the six files named by
`tools/manifest.py`, each board manifest, and public documentation/tooling.
Never copy flash backups, NVS, personal models, private source or build folders.

Run `python tools/manifest.py` before every commit. Preserve version tags;
different image bytes require a new version. Push a new version tag before
updating main, then verify remote checksums. Do not flash attached hardware
without the user's instruction. No CI or package publishing setup is required.

## AGT-007 — risk-based milestone review (owner direction 2026-12-05)
At every new or resumed session, read the [canonical Platform AGT-007 rule](https://github.com/drsanti/ternion-platform/blob/main/agents/rules/agent-autonomy.md#agt-007--risk-based-review-at-milestone-boundaries). Until the canonical amendment merges, read [Platform PR #210](https://github.com/drsanti/ternion-platform/pull/210) at its current exact head and record pending adoption. Self-review ordinary approved implementation batches and continue automatically; do not require independent review or repeated owner confirmation merely because a batch finished. Routine nonsemantic documentation and strictly isolated cosmetic UI may self-review when eligible. Substantive features, shared SDK/API/contracts, migration, architecture, hardware, firmware, safety and security retain applicable independent review at milestone/PR gates. Parallelize review with unrelated authorized work when safe. Preserve AGT-005 owner-controlled verification, AGT-006 exact-revision merge gates, existing specialist/hardware/release/publication requirements and owner scope. Do not use GitHub Actions for this work or alter existing workflows. Until canonical adoption, do not bypass existing required merge gates. Record risk, review evidence and pending checks honestly.
