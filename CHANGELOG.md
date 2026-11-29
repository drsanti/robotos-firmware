# Firmware releases

## 0.3.16 — 2026-11-29

- Both ML score layouts display the actual top three classes, with Top N of M
  context for 2–16 model outputs. Two-class models use two rows. Scores retain
  their original values; no combined Other class or subset renormalization.
- Equal scores follow model order. Labels, bars and percentage columns occupy
  fixed slots; class names/colors remain metadata-driven.
- Fix blue/dark class gauges being replaced with white. Gauge/bar graphics keep
  exact RGB; text uses a brighter tint for dark hues and white for pure black.
- Native regressions cover every supported count, ranked selection and ordering,
  long IDs, bounds, tie handling, and exact-blue gauge pixels.
- Both boards rebuilt/flashed and passed image verification and heap integrity.
  Model partitions remain byte-identical. Configuration is retained, including
  the changed KWS layout preference; ws28p refreshed its PHY calibration data.
  Existing Studio Motion Live was restored at 50 Hz without display warnings.
  Physical TFT appearance remains a user acceptance check.

## 0.3.15 — 2026-11-29

- Three tap-to-cycle HMI layouts on KWS and ML, with independent persistent
  preferences, fixed numeric slots and dynamic class labels/colors.
- KWS gain and 10–90% recognition-threshold controls replace action buttons.
  Slider drags do not switch layouts; settings persist only on release.
- KWS Signal First shows measured RMS history. ML reports Studio/USB execution,
  real ranked scores, waiting/stale states, latency and inference count.
- Add bounded, nonpersistent Motion class/score telemetry using existing ParamCmd
  strings. Score vectors match the model and inference run; old hosts remain
  compatible with top-result display. Protocol remains 3.
- Both board builds and flashes passed image identity/heap-integrity checks.
  Model and NVS partitions are byte-identical to pre-flash backups. Native
  layout/touch/2–16-class regressions and 21 host tests passed (2 ignored).
  Existing Motion model runs in Studio Live at 50 Hz with no display warning.
  Physical touch/appearance confirmation remains a user acceptance check.

## 0.3.14 — 2026-11-29

- Metadata-driven class names, roles, order and colors; no RGB-word recognition
  assumptions. Current TensorFlow paths support 2–16 total classes.
- RTM2 format 2 adds independent display RGB and a no-action flag. Format 1 and
  existing persistent models remain supported. Background role suppresses action;
  no action differs from explicit LED-off. Tensor dimensions are checked.
- KWS uses model color metadata; Motion accepts optional host-supplied class color.
  Both show exact swatches with readable text for dark/black colors. Compact TFT
  IDs remain 1–15 ASCII characters. Protocol remains 3.
- Both boards rebuilt/flashed and passed image identity and heap-integrity checks.
  Native UI and host/package regressions passed. A synthetic 16-class model ran
  on es3c28p and returned class 15 plus all 16 scores; ws28p accepted custom
  name/color snapshots. These tests do not measure model accuracy.
- Original model partitions and es3c28p NVS are byte-identical. ws28p refreshed
  its PHY calibration blob; all user configuration entries remain unchanged.
  Studio model artifacts are unchanged. Synthetic models/backups are not published.

## 0.3.13 — 2026-11-29

- Implement the approved HOME alignment: ws28p sensor readings share X/Y/Z
  columns with fixed units; RTC and battery occupy a compact information row.
- Both boards show USB packets/errors under aligned TX/RX columns. Counters
  reserve room for full 32-bit values. Speech HOME keeps microphone and speech
  status in fixed value columns and retains the fixed RMS/Peak fields.
- Missing sensor/time/battery readings are explicit; oversized vector values
  show OVR. Error colors apply independently to TX and RX values.
- Cached rows redraw only when their contents change. Native HOME tests cover
  both board inventories, text bounds, digit growth, unavailable readings and
  unchanged-state redraws.
- Both board builds and flashes passed image identity and heap-integrity checks;
  NVS/model partitions and Studio model artifacts remain unchanged.

## 0.3.12 — 2026-11-29

- User confirmed the new IMU/AXES layouts and fixed RMS/Peak positions look good.
- Narrow gyroscope bars to −20..+20 rad/s for a more useful visual scale.
  Values remain raw sensor-local rad/s; only bar scaling and labels change.
- Native rendering tests verify the updated scale as well as signed/invalid
  readings and fixed text positions. Both boards built, flashed and passed
  matching-image and heap-integrity checks; NVS/model partitions are unchanged.

## 0.3.11 — 2026-11-29

- ws28p separates a visual IMU level from an AXES page. The level keeps the moving
  green bubble, adds concentric guides and three acceleration cards; AXES shows
  six signed bars with visible zero markers and independent numeric columns.
- Bubble travel is bounded within the circle, including diagonal acceleration.
  Invalid readings show unavailable values; out-of-range bars show endpoint marks.
- HOME acceleration/rotation, microphone RMS/Peak and link counters reserve fixed
  numeric positions. Changing digit counts no longer shift neighboring fields.
- Wire protocol, partition layout, sensor units and model processing are unchanged.
- Both board builds and native layout/render tests passed, including digit growth,
  signed/zero/invalid/clipped bars and bubble bounds. Both boards were flashed and
  passed running-image identity and heap-integrity checks. NVS and model partitions
  remained byte-identical. User subsequently confirmed both new layouts look good.

## 0.3.10 — 2026-11-29

- Both boards omit WAVE. Legacy wave generators boot stopped; es3c28p no longer
  continuously runs a startup rainbow. LED color pads and OFF remain available.
- ws28p ML tab shows real Studio Motion predictions, confidence, model fingerprint,
  latency and run count. Source is explicit; waiting/stale states avoid presenting
  old results as current. This is a host-result display, not MCU Motion inference.
- Bounded, validated, volatile display updates use the existing ParamCmd protocol.
  Old hosts can continue IMU streaming; a compatible Studio host provides results.
- Shared text palette separates labels, measurements, model identity and states.
  Motion axis colors stay consistent and blue text is bright enough on black.
- Both board builds, native UI/protocol regressions and Studio tests passed.
  Physical checks confirmed WAVE removal, quiet startup and live ML results.
- Final colored images passed running-image identity and allocator integrity
  checks. Both NVS/model partitions and the existing Studio model artifacts
  were unchanged. A live Studio IMU window retained 501 samples at 50 Hz
  without missing grid samples while sending inference display updates.

## 0.3.9 — 2026-11-29

- Board-aware HOME overview replaces the generic wave/LED demo dashboard.
  es3c28p shows real microphone/speech information; ws28p shows real motion and
  RTC readings. Hardware inventory is derived from board capability flags.
- RGB title indicator is absent on ws28p. Node names use their actual board
  model instead of the fixed `imu_01`. WAVE is labelled as a software tool.
- Cached text updates avoid continuously redrawing synthetic wave traces.
- Both boards built, flashed with written-hash verification, and passed live
  memory identity/integrity checks. NVS and model partitions were byte-identical
  before and after this update. User confirmed both physical HOME screens match.
- Host HOME profile/text-bound/redraw tests, tab navigation and existing five
  communication/network regression suites passed. No new speech-accuracy or
  long-duration phone BLE claim.

## 0.3.8 — 2026-11-29

- Compiler memory summaries and detailed component/object contributions in
  checksum-verified manifest-linked reports for both boards.
- Application ELF SHA-256 exposed as two bounded read-only diagnostic fields.
  Wire protocol and flash layout remain unchanged.
- SDK 0.2.6 adds port-free compiler analysis and shared runtime access through
  Studio, plus offline bundles/cache, identity checks and combined web reports.
- Both board builds and live Studio-owned runtime reads verified. Published
  reports contain sanitized names rather than private build paths.
- Both boards' NVS and model partitions were byte-identical before and after
  this update. No new phone BLE duration or speech accuracy claim.

## 0.3.7 — 2026-11-29

- Versioned memory diagnostics through the existing ParamCmd/ParamEvent wire
  protocol: allocator pools, block statistics, task stack low-water marks and
  physical flash/partition layout.
- Optional, explicitly requested heap integrity read check. Normal polling
  changes no configuration, models, network settings or persistent data.
- Bounded static task snapshots, scalar task IDs, generation validation and
  guarded diagnostic state. No raw memory or credentials are exposed.
- Both board builds passed; both USB boards flashed with written-hash checks.
  Heap integrity passed on each. Repeated memory polling passed on both boards;
  the SDK handles missing replies with bounded retries and discards consumed
  sensor frames to keep host queues bounded.
- Existing serial-control, BLE-fragmentation, uplink, network-worker and Wi-Fi
  scan regression suites passed. Partition layouts and model partitions remain
  unchanged. The ws28p updated RF calibration data at boot; other NVS values
  were preserved. No new long-duration phone BLE or speech-accuracy claim.

Use SDK 0.2.5+ for `robotos memory-firmware`. Stack totals/usage percentages,
CPU accounting, heap allocation tracing and filesystem utilization are not
available from this diagnostic schema. Scattered free space includes separate
heap regions and is not a definitive fragmentation or leak diagnosis.

## 0.3.6

Initial canonical publication of the existing network startup reliability builds
for es3c28p and ws28p. The original source build-time commit was not embedded in
those exports; source main at publication was c19fd1a.
