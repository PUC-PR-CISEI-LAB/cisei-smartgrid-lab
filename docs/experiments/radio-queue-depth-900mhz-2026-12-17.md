# Transmit-Queue Depth of a 900 MHz FHSS Radio

| Field       | Value                                                                                        |
| ----------- | -------------------------------------------------------------------------------------------- |
| Author      | Fernando Dantas — PUC-PR, CISEI Lab                                                          |
| Execution   | 2026-12-17, 07:03Z–08:53Z (nine runs)                                                        |
| Version     | 0.2 — results                                                                                |
| Status      | Sections 1–6 declared before data collection and unchanged; results in sections 7–10         |
| Environment | Physical (radio bench), passive capture at both ends of one radio hop                        |

Version 0.1 is published before the first run. Hypotheses, decision rules, the smallest
difference treated as meaningful, and the contrasts are fixed here; results will be added
in a later version without changing them. Any deviation will be reported as a deviation.
Version 0.1.1 shortens the title; nothing else changes. Version 0.1.2 adds section 3.3, the
values the simulation model uses today; hypotheses, rules and contrasts are unchanged. Version 0.2
adds the results (sections 7–10) and the data package; sections 1–6 are unchanged.

---

## 1. Research definition

### 1.1 Context

A frequency-hopping spread-spectrum (FHSS) radio that receives traffic on its Ethernet port
faster than it can send it over the air holds the excess in a transmit buffer and discards
what does not fit. How many packets that buffer holds decides how a burst of supervision or
metering traffic is delayed and lost at a congested radio, and it is a parameter of every
simulation model of the backhaul.

For the radios of this testbed the manufacturer documents no buffer size, and the
configuration exposes no setting for it. It exposes a second discard limit instead: a packet
that has waited longer than a configured time is dropped. The simulation model of the
backhaul used in this laboratory therefore carries the buffer as an assumed value of
100 packets, while a calibration of the same model against bench measurements of delay and
loss fitted values between 13 and 17 packets. Neither number is a measurement.

### 1.2 Research questions

- **RQ1 — Depth.** How many packets does the radio hold waiting for transmission when one
  hop is saturated, and is that limit reached before the age limit discards packets?
- **RQ2 — Unit.** Is the limit counted in packets or in bytes?
- **RQ3 — Location.** Where in the radio are the excess packets discarded: in the medium
  access control (MAC) transmit queue, or before it, at the Ethernet ingress?
- **RQ4 — Uniformity.** Do the access point and a remote radio behave alike, and does the
  traffic class (DSCP) change the depth?

### 1.3 Scope

One radio hop between the access point and one remote, both directions, at a fixed modem
rate. The buffer is inferred from packet timing on the wire on both sides of the hop; the
radio's internal state is not read. Multi-hop relaying, rate adaptation and other radio
models are outside the scope.

## 2. CIMO framing

The study is framed by the context–intervention–mechanism–outcome logic [Denyer2008], with
the mechanism read as an observable mediator between intervention and outcome rather than
as the generative mechanism of the original formulation. That reading obliges the study to
state the assumptions the mediator rests on and the controls that separate it from other
pathways to the same outcome.

| Element | This study |
| --- | --- |
| **Context** | One hop of a six-radio star (section 3.1) at a fixed 1.25 Mbit/s modem rate, with packet concatenation, a 1500 ms age limit, DSCP-based priority, and in-band network management sharing the radio. The field situation it stands for: a burst of supervision or metering traffic reaching a radio faster than the air can carry it. |
| **Intervention** | Controlled overload pulses: five 20 s steps at about twice the hop capacity, separated by light probe steps that let the queue empty. Packet size and direction vary between runs; two optional arms lift the age limit and change the traffic class. |
| **Mechanism (observable mediator)** | Occupancy of the radio's transmit queue under saturation. The radio does not report it, so it is observed on the wire: the waiting time of each packet and the egress rate, from passive captures paired packet by packet on both sides of the hop. |
| **Outcome** | The queue depth, with its unit (RQ2), the place where packets are discarded (RQ3), and the comparison between roles and classes (RQ4); downstream, a measured buffer parameter for the simulation model. |

**Assumptions the mediator rests on, each with the check that can refute it:**

| Assumption | Check |
| --- | --- |
| The radio is the only bottleneck between the two capture points | The switch port facing the radio does not support flow control and reports no output drops; the offered rate on the ingress capture equals the generator's rate |
| Service is first-in first-out | No reordering among delivered packets of the flow |
| A full queue discards arriving packets (tail drop) | Losses spread as many short runs through each pulse, not clustered at the head of the queue |
| Probe steps empty the queue | The waiting time of probe packets returns to the empty-queue level within 5 s |

**Controls of mediation (pathways that would produce loss or delay without the queue filling):**

| Alternative pathway | Control |
| --- | --- |
| Discard by age instead of a full queue | Classification of each pulse (section 5.2); optional arm with the age limit raised |
| Radio losses and retransmissions | Hop with large margin (section 3.1); MAC failure and retry counters recorded per run |
| A queue in the switch | Flow control unsupported and off on the switch port; port drop counters per run |
| A queue elsewhere in the radio | Radio counters of Ethernet ingress discards, radio egress discards and MAC queue-full events, per run (RQ3) |
| Generator falling short of the overload rate | Offered rate measured on the ingress capture |
| Other traffic in the same queue | No other payload traffic during the campaign; foreign frames counted per pulse on both captures; management frames counted from a mirror of the management plane |
| Clock artefacts | Offset and drift fitted per run; the two depth estimates (section 5.1) must agree |

## 3. Environment

### 3.1 Radio network

Six industrial FHSS radios in the 902–928 MHz ISM band form a star: one access point (N4)
and five remotes (N1, N2, N3, N5, N6), all at one hop. The modem rate is fixed at
1.25 Mbit/s with rate adaptation disabled. All radios share the configuration relevant to
this study: packet concatenation enabled (at most 4 packets and 600 bytes per frame), age
limit 1500 ms, 7 MAC retransmissions per frame, DSCP-based priority enabled. The age limit
and concatenation settings were read on all six radios before the campaign.

The hop under test is N4 → N1, chosen as the strongest link of the star at the start of
the campaign:

| Direction | Average RSSI (dBm) | Margin over −95 dBm (dB) | Average SNR (dB) |
| --- | --- | --- | --- |
| N4 → N1 (received at N1) | −50 | 45 | — |
| N1 → N4 (received at N4) | −61 | 34 | 46 |

### 3.2 Traffic and capture

A core server, attached to the access point through a switch, and an edge computer, attached
to the Ethernet port of N1, run the laboratory traffic agent: UDP packets that carry a run
identifier, a step number and a sequence number. The downlink arm sends from the core
server to the edge computer through the queue of N4; the uplink arm sends in the opposite
direction through the queue of N1.

Three passive captures run during each run, each with its own host clock:

| Capture | Point | Role |
| --- | --- | --- |
| C1 | Payload interface of the core server | Ingress (downlink), egress (uplink) |
| C2 | Payload interface of the edge computer | Egress (downlink), ingress (uplink) |
| C3 | Switch mirror of the management plane | Management frames that share the radio queue |

Captures keep the first 128 bytes of each frame and apply no capture filter on the payload
interfaces, so that any other traffic is counted rather than hidden. Payload traffic is
never mirrored; it is captured at the endpoint interfaces. Radio and switch counters are
read before and after each run over the wired management path, which does not cross the
radio.

### 3.3 Simulation counterpart

The laboratory's ns-3 model of this radio carries the parameters below. Each has a declared
origin: *configuration* when it was read on the radios, *assumed* when no source documents it.
The experiment replaces the assumed queue depth with a measured one and tests the two
modelling choices marked with H2 and H4.

| Parameter | Value in the model | Origin | How the model applies it |
| --- | --- | --- | --- |
| Transmit queue | 100 packets, tail drop, one queue per radio | Assumed | A packet arriving at a full queue is discarded; the depth is counted in packets (H2) |
| Age limit | 1500 ms | Configuration (H4) | The wait is measured from queue entry; at the start of each transmission, a packet that has waited longer is discarded, including one already in retransmission |
| Concatenation | Up to 4 packets and 600 bytes per frame | Configuration | Only packets already queued when the medium is granted, in order, with the same next hop; a packet larger than the limit goes alone; the radio does not wait to fill a frame |
| Delimiter per concatenated packet | 2 bytes | Assumed | The format is not documented |
| Attempts per frame and hop | 8 (1 transmission + 7 retransmissions) | Configuration | The frame is discarded after the last failed attempt |
| Fragmentation threshold | 800 bytes | Configuration | A larger frame is discarded and counted; fragmentation is not modelled |
| Per-frame MAC overhead | 24 bytes | Assumed | Added to every frame on the air, concatenated or not |
| Dwell | 100 ms | Configuration | A frame does not cross a channel change |
| Arbitration among radios with queued frames | Round robin | Assumed | Alternative: service in order of arrival |

A calibration of this model against bench delay and loss fitted the queue at 13 to 17
packets, but that value was not adopted: the model still carries the assumed 100. A second,
open ns-3 module for the same class of radio, under development by the author, has the
same two parameters, queue depth and age limit, with no values yet; this experiment
supplies them.

## 4. Protocol

### 4.1 Load profile

Each run lasts 380 s: 19 steps of 20 s. Three probe steps, then five cycles of one overload
step followed by two probe steps, then one probe step.

| UDP payload (bytes) | Overload offered (kbit/s) | Overload (packets/s) | Probe offered (kbit/s) |
| --- | --- | --- | --- |
| 80 | 1500 | 2344 | 16 |
| 200 | 1024 | 640 | 16 |
| 500 | 1024 | 256 | 16 |
| 700 | 1024 | 183 | 24 |

The measured one-hop capacity of this network is about 416–481 kbit/s, so the overload is
about twice the capacity. At 80 bytes the overload is higher, because concatenation
multiplies the packet rate a frame can carry. The largest packet, 728 bytes with IP and UDP
headers, stays below the 800-byte fragmentation threshold and is never concatenated.

### 4.2 Arms and runs

| Arm | Queue under test | Sizes, in run order | Runs |
| --- | --- | --- | --- |
| A — downlink (primary) | N4 | 200, 700, 80, 500, 200 | 5 |
| B — uplink | N1 | 200, 700, 80, 500 | 4 |
| C — age limit lifted (conditional) | N4 | 200 | 1 |
| D — priority class (optional) | N4, DSCP 46 | 200 | 1 |

The size order was shuffled once and fixed; the repeated 200-byte run at the end of arm A
checks for drift over the session. Arm C runs only if arm A is classified age-bound
(section 5.2); the age limit is then raised on N4 for that run only and restored after it.
Runs are separated by 60 s. No other payload traffic runs on the bench during the campaign;
the in-band network management keeps running and is counted.

## 5. Analysis

### 5.1 Estimates

The two captures pair packet by packet by run identifier and sequence number. For each
packet, the one-way transit is the difference between its capture times on the two sides,
in two host clocks. A straight line fitted to the minimum transit of each probe step
removes the clock offset, the drift and the empty-queue transit together; what remains is
the packet's waiting time *d*. No clock synchronization is required.

For each overload step, over its steady part (the first 3 s excluded):

- **μ**: delivered packets per second;
- **Little's law estimate**: Q = μ × mean(*d*) [Little1961];
- **drain estimate**: the packets of the step that leave the queue after the sender has
  already dropped back to probe load.

Both count the packets waiting in the queue. The frame in service, 1 packet or up to 4 with
concatenation, comes on top: the queue depth is reported as Q to Q + 4 packets.

### 5.2 Classification and validity checks

Each overload step is classified as:

- **not saturated** if the offered rate is less than 1.1 × μ;
- **age-bound** if the longest wait reaches 90 % of the 1500 ms age limit;
- **buffer-bound** otherwise.

A run is used only if all of the following hold:

- every overload step is saturated;
- the generator's packet count equals the ingress capture count, and the captures report no
  drops;
- no packet appears only at the egress;
- the two estimates agree within 2 packets;
- there is no reordering;
- the probe waits return to the empty-queue level;
- the clock fit has at least 10 points.

### 5.3 Hypotheses and decision rules

| ID | Hypothesis | Supported when |
| --- | --- | --- |
| H1 | On one saturated hop the queue fills before packets reach the age limit | At least 4 of 5 overload steps are buffer-bound in every run of arm A |
| H2 | The limit is counted in packets | Across packet sizes, the coefficient of variation of Q in packets is below 0.15 and that of Q in bytes is above 0.30; the reverse supports bytes; otherwise undetermined |
| H3 | Excess packets are discarded in the MAC transmit queue | The radio's MAC queue-full count grows by at least 90 % of the packets lost in the overload steps. Growth of the Ethernet ingress discard count with no MAC queue-full events places the discard before the MAC queue |
| H4 | The age limit is the same on every radio | Configuration read on all six radios (done before the campaign: 1500 ms on all six) |

**Observation before the campaign, declared because it bears on H3.** On N4, the MAC
queue-full counter read 0 after about 5.4 million transmissions that included saturated
load in earlier campaigns. Over the same counter period, the Ethernet ingress discard
counter read 29 019.

### 5.4 Contrasts and smallest meaningful difference

The smallest difference treated as meaningful is 3 packets. It is larger than the
resolution of the estimates (about 1 packet) and comparable to the concatenation term.

- **Calibration.** Measured Q against the calibrated 13–17 packets: confirmed if the median
  of arm A lies within 15 ± 3.
- **Assumed value.** Measured Q against the assumed 100 packets: rejected if Q + 4 < 50.
- **Roles.** Access point (arm A) against remote (arm B): different if their medians differ
  by more than 3 packets.
- **Traffic class.** DSCP 46 against DSCP 0 (arm D): different if they differ by more than
  3 packets.

## 6. Validity conditions

- **Internal state.** The queue is inferred from timing on the wire, not read. Several
  queues inside the radio cannot be separated by timing alone; RQ3 relies on the radio's
  own counters.
- **Frequency hopping.** With a 100 ms dwell and access windows, the egress is bursty.
  Estimates are averages over 17 s of saturation per step and five steps per run.
- **Clock offset.** The probe minimum includes some access delay, so the offset is
  uncertain by about the spread of that minimum: roughly one packet at the measured egress
  rates.
- **Generator.** The edge computer may not sustain the highest packet rate in the uplink
  arm. The offered rate is measured, not assumed, and a run that does not saturate is
  repeated at a higher load or reported as such.
- **Generalization.** The result holds for this radio configuration and modem rate. Other
  rates, firmware versions or concatenation settings are other conditions.

## 7. Execution record

All nine runs of arms A and B were executed on 2026-12-17 between 07:03Z and 08:53Z, in the
declared order, with no other payload traffic on the bench. Arm C was not run: it was conditional
on an age-bound result, which did not occur. Arm D, optional, was not run.

| Run | Arm | Queue | Payload (bytes) | Q, Little's law | Q, drain | Egress (packets/s) | Mean wait (ms) | Passes every check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | A | N4 | 200 | 17.5 | 18 | 101 | 174 | yes |
| R2 | A | N4 | 700 | 16.6 | 17 | 44 | 389 | no |
| R3 | A | N4 | 80 | 16.9 | 19 | 137 | 123 | no |
| R4 | A | N4 | 500 | 17.1 | 16 | 56 | 303 | yes |
| R5 | A | N4 | 200 | 17.6 | 18 | 101 | 174 | no |
| R6 | B | N1 | 200 | 18.9 | 21 | 193 | 98 | no |
| R7 | B | N1 | 700 | 17.8 | 18 | 58 | 305 | no |
| R8 | B | N1 | 80 | 22.2 | 21 | 432 | 51 | no |
| R9 | B | N1 | 500 | 17.8 | 18 | 75 | 236 | no |

Q values are medians over the five overload steps of each run. Every one of the 45 overload steps
was saturated and buffer-bound. In every run:

- no packet appeared only at the egress;
- the captures dropped no packet;
- the clock fit used 14 probe steps;
- the probe waits returned to the empty-queue level, at most 1.1 ms.

Section 9 explains why seven runs fail a check.

## 8. Results

**The radio holds 17 packets waiting in its transmit queue, counted in packets, not bytes.** With
the frame in service, the queue is 17 to 21 packets. It fills long before the age limit discards
anything: the longest wait in 45 overload steps was 442 ms, against 1500 ms.

The declared rules leave two runs that pass every check, R1 and R4. They are the primary result.
The analysis of all nine runs is reported beside them as a sensitivity analysis, and no
conclusion changes between the two.

| | Primary (R1, R4) | All runs |
| --- | --- | --- |
| H1 — the queue fills before the age limit | Supported: 10/10 steps buffer-bound | Supported: 45/45 |
| H2 — counted in packets | Supported: CV 0.013 in packets, 0.386 in bytes | Supported: arm A 0.021 against 0.611; arm B 0.093 against 0.573 |
| H3 — discards in the MAC queue | Not supported | Not supported |
| H4 — same age limit on all radios | Supported (read before the campaign) | — |
| Calibration, 15 ± 3 packets | Confirmed: median 17.3 | Confirmed: arm A 17.1 |
| Assumed value, 100 packets | Rejected: Q + 4 ≈ 21 < 50 | Rejected |
| Access point against remote | Not assessable: no uplink run passes every check | No difference: 18.4 − 17.1 = 1.3 < 3 |
| DSCP 46 against DSCP 0 | Not run | — |

**H3, and what replaces it.** Between 10 894 and 213 650 packets per run were lost inside the
transmitting radio during the overload steps. The radio's Ethernet port counted every one of them
in. None of these counters moved in any of the nine runs:

- the MAC queue-full counter;
- the radio interface's output discards;
- the MAC transmit failures.

On the access point, the Ethernet input discards grew by a constant 20 to 21 per run, unrelated
to the load; on the remote they did not grow at all. The radio discards congestion traffic
without reporting it in any counter it exposes. Its own management therefore cannot see this
loss, which shows only from outside the radio: traffic counted on the wire, or loss measured at
the endpoints.

**Observations outside the hypotheses:**

- In some overload steps the radio drained about three times faster than in the others (345
  against 101 packets/s at 200 bytes downlink). The wait shrank in the same proportion, and Q
  stayed at 17.5. A fixed packet-count buffer served at two rates behaves exactly this way. What
  sets the rate was not studied.
- The remote drained faster than the access point: 193 against 101 packets/s at 200 bytes, and
  432 against 137 at 80 bytes.
- Concatenation is visible in the counters: at 200 bytes downlink the radio sent about 2.9
  packets per frame on the air.

**For the simulation model (section 3.3).** The measured value replaces the assumed one: the
queue holds 17 waiting packets, counted in packets. The model removes the packets of a frame from
the queue when its transmission starts, which matches what the measurement counts. The age limit
of 1500 ms is confirmed and does not act at these loads.

## 9. Deviations from the protocol

- **Generator count.** In seven runs the traffic generator counted more packets as sent than
  appeared on the ingress wire: from 3 to 6 543, at most 2.7 % at 2 344 packets/s. The captures
  dropped nothing, so these packets never left the sending host. The estimates use only packets
  seen on the wire, and the offered rate is measured there, so the shortfall does not bias them.
  The declared rule nevertheless excludes these runs, and it was applied as written.
- **Estimator agreement.** In R3 and R6 the two estimates differ by 2.06 and 2.07 packets, just
  over the declared 2-packet limit. With 80-byte packets the drain count scatters more, because
  the frame in service holds up to four packets.
- **Reordering.** R5 and R8 reordered 2 and 6 packets out of about 20 000 delivered.
- **Bench state.** Background loads unrelated to this study were stopped before the first run.
  In-band network management kept running and was counted, as declared.
- **Capture window.** Captures covered 540 s per run instead of the planned 440 s, to absorb
  set-up delays found in a rehearsal; the load profile did not change.

## 10. Data

The run, overload-step and counter tables are published as
[`data/cisei-radio-queue-depth/v0.1.0/`](../../data/cisei-radio-queue-depth/v0.1.0/), with a codebook
and a manifest of SHA-256 hashes. The packet captures and the per-packet tables are retained by
the laboratory.

## References

DENYER, David; TRANFIELD, David; VAN AKEN, Joan Ernst. Developing design propositions
through research synthesis. **Organization Studies**, v. 29, n. 3, p. 393–413, 2008. DOI:
10.1177/0170840607088020. `[Denyer2008]`

LITTLE, John D. C. A proof for the queuing formula: L = λW. **Operations Research**, v. 9,
n. 3, p. 383–387, 1961. DOI: 10.1287/opre.9.3.383. `[Little1961]`
