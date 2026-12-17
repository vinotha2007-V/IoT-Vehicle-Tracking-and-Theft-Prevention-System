# Project Requirements

## 1. Purpose and Scope

This project implements an IoT vehicle tracking and theft-prevention demonstration for the ESP32, NEO-6M GPS, MQTT, Mosquitto, Node-RED Dashboard 2.0, and future InfluxDB analytics. The system shall use simulated GPS data until the approved simulator, firmware, and Node-RED phases are complete.

The system is a safety and security demonstration. It shall not implement real ignition control, vehicle immobilization, starter control, or other vehicle safety-critical actuation. Physical hardware demonstrations shall be limited to an LED or appropriately protected low-voltage motor/load.

## 2. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | Collect GPS latitude and longitude from the NEO-6M or approved simulated source. |
| FR-02 | Determine and report GPS fix status and quality indicators. |
| FR-03 | Calculate or report vehicle speed in km/h and apply invalid-data rules. |
| FR-04 | Publish telemetry and status to Mosquitto MQTT using the final topic and JSON contracts. |
| FR-05 | Subscribe to approved demonstration commands and publish acknowledgements. |
| FR-06 | Present live location, speed, GPS quality, freshness, device status, and alerts in Node-RED Dashboard 2.0. |
| FR-07 | Display the vehicle location on a map and maintain the recent valid route for the live session. |
| FR-08 | Configure geofences and detect entry and exit. |
| FR-09 | Detect unauthorized movement only after the configured armed state and rules are satisfied. |
| FR-10 | Generate deduplicated theft alerts and expose acknowledgement state in the dashboard. |
| FR-11 | Retain route history for local review; InfluxDB is a future optional analytics phase, not a Phase 0 dependency. |
| FR-12 | Support safe remote relay demonstration commands for an LED or low-voltage motor/load with timeout and fail-safe behavior. |

## 3. Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR-01 | Update telemetry at a configurable interval and report sample age and freshness. |
| NFR-02 | Survive broker and network loss without corrupting telemetry or silently presenting stale data as live. |
| NFR-03 | Validate required fields, ranges, units, timestamps, and GPS fix before processing. |
| NFR-04 | Avoid credentials in source control and use least-privilege MQTT identities and topic ACLs. |
| NFR-05 | Use TLS or mTLS for exposed networks; local isolated development must document whether plain TCP is permitted. |
| NFR-06 | Keep firmware and Node-RED logic modular and beginner-readable. |
| NFR-07 | Use synthetic coordinates in tests and repository examples where real-person or real-vehicle location privacy applies. |
| NFR-08 | Alert operators with explicit valid/stale/invalid/offline states rather than hiding data-quality problems. |
| NFR-09 | Log actionable diagnostic information without logging passwords, private keys, or unnecessary location data. |

## 4. Actors and States

- **Vehicle device:** ESP32 and optional GPS; it is named `vehicle-001` in examples.
- **Broker:** local Mosquitto instance.
- **Control/display:** Node-RED flows and Dashboard 2.0.
- **Operator:** arms/disarms monitoring and acknowledges alerts.
- **Device states:** `valid`, `stale`, `invalid`, `unknown`, `offline`.
- **Arming states:** `armed`, `disarmed`, `unknown`.

## 5. Data and Interface Scope

- Telemetry contract: `vehicles/{vehicleId}/telemetry`.
- Status contract: `vehicles/{vehicleId}/status`.
- Event contract: `vehicles/{vehicleId}/event`.
- Command contract: `vehicles/{vehicleId}/command`.
- Command acknowledgement: `vehicles/{vehicleId}/command/ack`.
- Exact field names and schemas are defined in [mqtt-contract.md](mqtt-contract.md).
- GPS validity and freshness are defined in [gps-data-policy.md](gps-data-policy.md).

## 6. Acceptance Criteria

The project requirements are considered finalized when:

1. All required features have a traceable requirement ID.
2. MQTT topic and payload names in this document match `mqtt-contract.md`.
3. GPS states and thresholds match `gps-data-policy.md`.
4. Security and safety requirements match `security-and-safety.md`.
5. Every development phase in `phase-checklist.md` has measurable acceptance criteria.
6. No real ignition, starter, immobilizer, or high-energy control is in scope.

