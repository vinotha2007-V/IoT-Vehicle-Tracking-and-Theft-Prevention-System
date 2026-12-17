# Development Phase Checklist

## Phase 0: Requirements and Design

### Deliverables

- [ ] Requirements finalized.
- [ ] MQTT topic convention finalized.
- [ ] JSON telemetry and supporting schemas finalized.
- [ ] GPS validity, freshness, and stale-state rules finalized.
- [ ] Security and safe low-voltage hardware requirements finalized.
- [ ] Development phases and acceptance criteria finalized.

### Acceptance criteria

1. `requirements.md`, `mqtt-contract.md`, `gps-data-policy.md`, `security-and-safety.md`, and this checklist contain no conflicting field names or topic names.
2. The topic pattern and JSON field names are consistent.
3. GPS default thresholds are documented and configurable.
4. Security and prohibited-control boundaries are explicit.
5. No application code, dependency installation, or Phase 1 work has started.

## Phase 1: Local Infrastructure

### Deliverables

- Mosquitto local deployment.
- Broker authentication and topic ACLs.
- Basic publish/subscribe validation.

### Acceptance criteria

- An authorized test publisher can publish to its own telemetry topic.
- A test subscriber can receive authorized topics.
- Unauthorized publish/subscribe attempts are denied.
- Anonymous access is disabled or separately documented for throwaway-only use.
- Broker restart does not expose credentials or fail open.

## Phase 2: GPS and Telemetry Simulator

### Deliverables

- Deterministic route generator.
- MQTT publisher.
- Normal, no-fix, stale, stop, geofence, and jump scenarios.

### Acceptance criteria

- Repeated runs produce documented, repeatable payload sequences.
- Valid and invalid GPS payload examples conform to `mqtt-contract.md`.
- Simulator supports topic, sequence, timestamp, and synthetic route variation.
- No real location or credential is required for repeatable tests.

## Phase 3: Node-RED Core

### Deliverables

- MQTT ingestion and schema validation.
- Live vehicle state.
- Geofence and unauthorized-movement flows.
- Alert deduplication.

### Acceptance criteria

- Valid telemetry updates live state.
- Invalid/stale/offline telemetry is visibly distinguished.
- Geofence entry/exit tests use deterministic simulator routes.
- Unauthorized movement requires the configured arming state and corroborated movement.
- Duplicate alerts are suppressed according to documented de-duplication rules.

## Phase 4: Dashboard 2.0

### Deliverables

- Live map.
- Speed, GPS quality, freshness, status, route, and alert panels.

### Acceptance criteria

- Dashboard shows both last known valid position and freshness/current state.
- Stale/offline/invalid locations are not labeled as live.
- Map and panels update from simulator telemetry.
- Alert and acknowledgement state are visible.
- Dashboard behavior is usable after Node-RED restart using retained state or clearly defined reset state.

## Phase 5: ESP32 Firmware Using Simulated Source

### Deliverables

- Modular firmware interfaces.
- Simulated GPS source.
- MQTT publish/subscribe and reconnection behavior.
- Status and command acknowledgement.

### Acceptance criteria

- Firmware test mode emits the telemetry contract used by the simulator.
- Wi-Fi/MQTT reconnect and credential failures are observable.
- Command validation and acknowledgement match `mqtt-contract.md`.
- Simulated-source firmware passes host/hardware-independent tests where applicable.

## Phase 6: Physical NEO-6M Integration

### Deliverables

- NMEA parsing and fix-quality handling.
- GPS serial/power testing.
- Real GPS telemetry from approved test location.

### Acceptance criteria

- Valid fix produces the final telemetry schema.
- No-fix, low-satellite, and poor-HDOP cases are classified per `gps-data-policy.md`.
- Cold/warm-start and antenna-placement observations are documented.
- Real GPS telemetry is repeatable and pass/fail evidence is recorded.

## Phase 7: Safe Hardware Demonstration

### Deliverables

- LED or low-voltage motor/load circuit.
- Safe command state machine.
- Timeout and acknowledgement behavior.

### Acceptance criteria

- Only approved low-voltage loads are used.
- Output has startup, timeout, MQTT-loss, and reset safe states.
- Command allowlist, TTL, and acknowledgement are enforced.
- No real ignition or immobilization interface exists.
- Test evidence demonstrates the output cannot remain energized indefinitely beyond the configured limit.

## Phase 8: Route History and Analytics

### Deliverables

- Local route history and basic analytics.
- Optional later InfluxDB integration design.

### Acceptance criteria

- Valid fresh route points are stored and reviewable.
- Invalid/stale points are not silently added to normal route history.
- Route filtering and timestamps are documented.
- Basic distance or dwell analytics are reproducible.
- InfluxDB remains optional and does not block core route-history function.

## Phase 9: Integration Hardening

### Deliverables

- Replay/offline/malformed payload tests.
- Broker recovery tests.
- Runbooks and operator documentation.

### Acceptance criteria

- Broker disconnect/reconnect recovers predictably.
- Malformed payloads do not corrupt live state or route history.
- Replay and expired commands are rejected.
- Alert noise, stale location, and offline behavior are acceptable under the test plan.
- Credentials and private keys are absent from deliverables and logs.
- Operator runbook covers startup, shutdown, reset, and troubleshooting.

## Phase 0 Document Traceability

| Topic | Primary document | Cross-check |
|---|---|---|
| Functional and non-functional scope | `requirements.md` | Phase checklist |
| Topics and payload fields | `mqtt-contract.md` | Requirements and GPS policy |
| GPS validity/freshness | `gps-data-policy.md` | MQTT and requirements |
| Security/safety | `security-and-safety.md` | MQTT and checklist |
| Phase deliverables/exit criteria | `phase-checklist.md` | Requirements and all policy documents |

