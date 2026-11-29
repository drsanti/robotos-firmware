# RobotOS prebuilt firmware

Canonical public distribution of the RobotOS board application for **es3c28p**
(microphone/RGB LED) and **ws28p** (IMU/RTC). Firmware source remains in the
private `drsanti/firmware-esp32-s3-dev` repository.

Current release: **0.3.16**, wire protocol **3**.

The on-board HOME page follows the hardware inventory: es3c28p shows Voice + RGB,
microphone levels and speech status; ws28p shows Motion + RTC, acceleration,
rotation rate and RTC time. Unsupported sensor/LED indicators are omitted.
Battery and link counters are shared. WAVE is removed from the LCD; startup
rainbow generators are stopped and the LED page provides OFF.

ws28p adds an **ML** tab for Motion predictions from a compatible RobotOS Studio
host: source, class, confidence, model fingerprint, runs and latency. It reports
waiting/stale data when Live updates are absent. Motion inference executes in
Studio; the tab does not claim an installed on-board Motion model.

HOME, KWS, ML and IMU use shared text colors: muted labels, cyan values, lavender
model identity, green recognition/healthy states, amber waiting/stale states and
red faults. X/Y/Z use fixed coral/mint/light-blue colors. Status words accompany
the colors.

ws28p has two complementary motion views: **IMU** shows a green-bubble level
with concentric guides and acceleration cards; **AXES** shows all six signed
sensor channels with centered zero markers. Gyroscope bars use a ±20 rad/s
display range. Negative bars grow left and positive
bars grow right, separate from fixed-width numbers. These are sensor-local views,
not a world-frame orientation estimate. Live text fields reserve their positions
so changing digit counts do not move adjacent measurements. HOME uses a shared
X/Y/Z sensor table, an RTC/battery information row where supported, and a TX/RX
USB table with separate packet/error counts. Speech HOME retains microphone,
RMS/Peak and recognition information in fixed fields.

## KWS and ML visual layouts

Tap the result area of **KWS** or **ML** to cycle Instrument Panel → Compact
Gauges → Signal First → Instrument Panel. Three dots indicate the current view.
Gauges, bars and swatches retain the exact user-defined RGB. Dark text uses a
lighter tint of its class color; black text uses white for contrast.
Each page remembers its own layout across tab changes and restarts. Dragging a
control never changes layout.

KWS replaces the old action buttons with microphone gain (0–100%) and the speech
recognition threshold (10–90%). Preview changes apply during a drag; persistence
happens once on release. The threshold is not a VAD setting. The signal view
shows measured microphone RMS history, not a reconstructed PCM waveform.

ML remains explicitly **Studio / USB**. Compatible Studio hosts send the actual
class score vector, class IDs and display colors. Both Compact Gauges and Signal
First show the highest-scoring three classes, or both classes for a two-class
model. A heading such as Top 3 of 10 states how many outputs are shown. Scores
keep their original values; the displayed subset is not renormalized. Ties follow
model order, and row geometry remains fixed as rankings change. Scores are quantized
to 8 bits for display and are not an accuracy measurement. Older hosts retain
the top result with an explicit unavailable-scores message. Missing updates are
marked stale after three seconds. Wire protocol stays 3; metadata uses bounded,
nonpersistent `motion.classes` and `motion.scores` string parameters.

## User-defined classes

Firmware 0.3.14 supports 2–16 classes in the current TensorFlow speech model
format. Compatible Studio Motion also uses dynamic classes and roles. Names do
not imply colors, actions or background behavior. Users choose class colors and
map actions explicitly. Motion inference remains on the Studio host.

New model packages separate class display color from LED actions. The TFT shows
a class-color swatch with readable text; existing model packages remain supported.
Compact TFT class IDs are 1–15 ASCII characters. Full display names are shown in
Studio. Background is a role and can appear anywhere in model output order.
Model/arena capacity checks still apply; legacy centroid packages retain their
five-class capacity. Wire protocol stays at version 3.

## Analyze MCU memory

With RobotOS Edge **0.2.6 or newer**:

```sh
robotos memory-firmware --port COM5
robotos memory-firmware --build-only --board es3c28p --web
robotos memory-firmware --build-only --board ws28p --version 0.3.8
robotos memory-firmware --source studio --runtime-only --web
robotos memory-firmware --port COM5 --watch
robotos memory-firmware --port COM5 --web
robotos memory-firmware --port COM17 --json
robotos memory-firmware --port COM17 --check-integrity
```

Reports allocator-managed internal RAM, PSRAM, the overlapping DMA-capable pool,
minimum free space, largest blocks, block counts, task stack low-water marks and
flash partition capacity. The optional integrity check reads allocator metadata;
it does not stress RAM or dump its contents. Task IDs avoid expired task-name
pointers. Stack allocation sizes, CPU load and filesystem/NVS utilization are not
reported. The firmware uses bounded static diagnostic buffers and trace support,
so its memory baseline includes that instrumentation overhead.

`--web` opens a local-only dashboard with a live timeline, pool selection,
pause-view and JSON export. Keep the terminal running. `--demo --web` provides
clearly labelled synthetic data without opening a board. Build-only reports never
access USB or Studio. Runtime defaults to Studio's existing serial owner when it
is connected; direct USB needs an available port. Update Studio to use shared
diagnostics, or pause its connection before selecting `--source usb`.

Each bundle's manifest includes optional `buildMemory` summary and SHA-256 metadata
for `memory-report.json`. Reports contain sanitized linker regions, sections,
components and object-file contributions generated from the matching compiler
outputs. No ELF, map, private source paths or model data is published. Old flashing
clients remain compatible. Static allocations are separate from runtime usage.
Firmware 0.3.8 exposes its ELF identifier for exact running-image verification;
custom images with the same version are not assumed to match published reports.
Use `--bundle PATH` for local/offline reports; verified cached reports also work
when the network is unavailable. Older tags without build reports remain valid
flash releases and are explicitly reported as lacking compiler analysis.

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

For an offline bundle, clone/download the **v0.3.7** tag and use:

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
