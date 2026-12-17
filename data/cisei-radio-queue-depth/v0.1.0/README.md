# Transmit-queue depth of a 900 MHz FHSS radio — measurement data

Version 0.1.0 · License CC BY 4.0 (repository `LICENSE`) · Report: `docs/experiments/radio-queue-depth-900mhz-2026-12-17.md`

Measurements of the transmit queue of an industrial frequency-hopping radio in the 902–928 MHz
band, taken on one radio hop of a six-radio star between the access point (N4) and one remote (N1).
Each run drives the hop into saturation with five 20 s overload steps and captures the same UDP
flow on the wire on both sides of the hop; the queue depth is inferred from the waiting time of
each packet and the egress rate. Hypotheses, decision rules and contrasts were published before
the first run (report, version 0.1).

| Arm | Queue under test | Runs | Payload sizes (bytes) |
| --- | --- | --- | --- |
| A — downlink | N4 (access point) | R1–R5 | 200, 700, 80, 500, 200 |
| B — uplink | N1 (remote) | R6–R9 | 200, 700, 80, 500 |

All runs on 2026-12-17 between 07:03Z and 08:53Z. Radios are designated N1–N6; addresses,
equipment identifiers and firmware are not included.

Files:

- `runs.csv` (9 rows): one per run, with the pre-registered validity checks and whether the run
  passes all of them (`valid_strict`);
- `episodes.csv` (45 rows): one per overload step;
- `counters.csv` (9 rows): change of radio and switch counters over each run;
- `codebook.yaml`: definitions of every column;
- `manifest.json`: SHA-256 of every file.

The packet captures and the per-packet tables are retained by the laboratory and are not part of
this package.

## Citation

Dantas, Fernando (Pontifícia Universidade Católica do Paraná (PUC-PR) — CISEI Lab). *Transmit-queue
depth of a 900 MHz FHSS radio — measurement data*, version 0.1.0. Persistent identifier: assigned at
release.
