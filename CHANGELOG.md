# Firmware releases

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
