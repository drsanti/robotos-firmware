# RobotOS prebuilt firmware

Canonical public distribution of the RobotOS board application for **es3c28p**
(microphone/RGB LED) and **ws28p** (IMU/RTC). Firmware source remains in the
private `drsanti/firmware-esp32-s3-dev` repository.

Current release: **0.3.6**, wire protocol **3**.

## Flash a board

With RobotOS Edge **0.2.4 or newer**:

```sh
robotos flash-firmware --port COM5 --board es3c28p
robotos flash-firmware --port COM17 --board ws28p
```

The CLI reads `fw/<board>/manifest.json`, prints the version and verifies SHA-256
checksums before flashing. Files come from the manifest's version tag, so an
update to `main` cannot mix files from different releases. Older CLIs do not
automatically use this repository; upgrade the SDK first. Serial ports differ
between computers; pause Studio automatic connection before using the CLI.

For an offline bundle, clone/download the **v0.3.6** tag and use:

```sh
robotos flash-firmware --board es3c28p --port COM5 --from-dir ./fw/es3c28p
```

Each board directory includes only the application, bootloader, partition table,
flash arguments and public capability/version/checksum metadata. No device flash
backups, NVS credentials, personal models, trained weights or build trees belong
in this repository. Flashing writes the three listed image regions; it does not
run a whole-chip erase. Follow the actual partition layout when upgrading.

## Release procedure

1. In the firmware source repository, bump the version and build **both** boards.
   Export using `scripts/install-prebuilt-to-firmware-repo.ps1` or `.sh`.
2. Verify with `python tools/manifest.py`. Inspect the diff and validate the
   affected hardware behavior before publishing. Reusing an existing version
   tag for different image bytes is prohibited.
3. Commit the two complete bundles and metadata together. Tag that commit
   `v<version>` and push the tag **before** pushing `main`. The CLI follows the
   manifest's tag rather than downloading binaries from mutable `main` paths.
4. Verify both published manifests and all listed checksums over HTTPS.

The initial 0.3.6 bundles are the existing exported board-application builds.
Source `main` at publication is `c19fd1a` (network startup reliability merge).
The original build-time commit was not embedded in these exports; this reference
is not a claim of a newly reproduced build. Previous USB and user-confirmed
five-minute nRF Connect tests passed on both boards. Computer BLE instability
remains a separate investigation. Standalone Motion model inference is not
provided by this firmware.
