# Firmware distribution

This is the canonical public prebuilt firmware repository. Keep both board
bundles at the same release version. Publish only the six files named by
`tools/manifest.py`, each board manifest, and public documentation/tooling.
Never copy flash backups, NVS, personal models, private source or build folders.

Run `python tools/manifest.py` before every commit. Preserve version tags;
different image bytes require a new version. Push a new version tag before
updating main, then verify remote checksums. Do not flash attached hardware
without the user's instruction. No CI or package publishing setup is required.
