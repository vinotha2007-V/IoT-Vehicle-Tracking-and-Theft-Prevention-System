# Security and Safety Requirements

## 1. MQTT Security

### Authentication

- Every MQTT client shall use an assigned identity and strong credential.
- ESP32 and Node-RED credentials shall be unique where practical.
- Credentials shall not be committed to firmware source, Node-RED export files, repository examples, screenshots, or logs.
- Local secrets shall use a local environment or secret store appropriate to each component.
- Example files shall contain placeholders only.
- Default/public Mosquitto passwords and anonymous access shall not be used outside isolated throwaway test setups.

### Authorization

- Publish ACL: an ESP32 may publish only to its own:
  - `vehicles/{vehicleId}/telemetry`
  - `vehicles/{vehicleId}/status`
  - `vehicles/{vehicleId}/event`
  - `vehicles/{vehicleId}/command/ack`
- ESP32 subscribe ACL: its own `vehicles/{vehicleId}/command`.
- Node-RED shall use a dedicated account with only the topics required for ingestion and command publication.
- Dashboard operators shall not receive broker credentials directly.
- Production or cross-network deployments shall use TLS or mTLS. Local loopback/LAN plain TCP may be used only in an explicitly isolated development environment.

## 2. Command Security

- Commands shall use the allowlist and schema in `mqtt-contract.md`.
- Initial demonstration actions are only `OUTPUT_ON`, `OUTPUT_OFF`, and `OUTPUT_PULSE`.
- Commands shall expire after `ttlSeconds`, bounded to 1–30 seconds.
- Firmware shall reject replayed or previously processed `commandId` values.
- Where replay prevention cannot be guaranteed with sequence-only state, a nonce/random identifier plus an authenticated broker and retained recent command-ID cache shall be used.
- Command acknowledgements shall report `accepted` and `result`.
- Node-RED shall not publish commands directly from untrusted dashboard input without validation.
- Output commands shall require the vehicle to be in an allowed demonstration mode.

## 3. Secrets and Repository Practices

- `gitignore`/repository rules shall exclude private keys, certificates, password files, and runtime secret files when they are introduced.
- Certificate examples shall use test-only certificates.
- Logs and Node-RED exports shall be reviewed for credentials and private location data.
- Revoke and replace exposed credentials; deleting a credential from history is not sufficient for a previously committed secret.

## 4. Safe Low-Voltage Hardware Demonstration

Permitted demonstration hardware:

- LED with a suitable resistor and correctly rated driver.
- A low-voltage DC motor or low-voltage load with suitable supply, switch/transistor/relay module, flyback protection where applicable, and current limits.

Required safeguards:

- ESP32 GPIO shall not directly drive an inductive load or a load above its rated pin current.
- Use a common ground and documented supply separation when needed.
- The low-voltage supply shall have fusing or appropriate current protection.
- `durationMs` is bounded to 100–5000 ms for pulses.
- Any `OUTPUT_ON` implementation shall have an additional maximum-on timeout.
- Firmware shall default the output to OFF on startup/restart, MQTT loss according to policy, watchdog reset, and command timeout.
- Hardware output shall be fail-safe and shall not latch on when communication is lost.
- Motor and relay modules shall be bench-tested before any vehicle-adjacent use.
- Disconnect power before wiring changes.

## 5. Explicit Prohibited Controls

The project shall not control or interface with:

- vehicle ignition;
- starter or crank circuits;
- fuel shutoff;
- immobilizer or anti-theft bypass;
- brake or steering systems;
- high-voltage or traction battery circuits;
- any circuit capable of unsafe or irreversible vehicle behavior.

No “proof of concept” exception is permitted for the above. Only the approved LED or low-voltage motor/load demonstration is in scope.

## 6. Physical, Privacy, and Operational Safety

- GPS examples and test routes shall use synthetic locations or locations for which use is authorized.
- Avoid publishing real-time sensitive location data to public dashboards or public broker topics.
- Dashboard access shall be role-appropriate and should require authentication before deployment.
- Alert and location data shall have documented retention and access policies.
- The theft-prevention workflow shall be advisory: alerts do not replace physical security or emergency services.
- Operators shall understand false positives and the effect of stale/invalid GPS.
- Mosquitto and Node-RED logs shall not include MQTT credentials or unnecessary full payloads.

## 7. Error and Incident Handling

- Broker authentication failure, ACL denial, and TLS validation failure shall be visible and diagnosable.
- Repeated command failures shall not be retried indefinitely.
- Failures shall leave the demonstration output in its documented safe state.
- Security incidents shall trigger credential revocation and review of broker ACLs and logs.
- Firmware defaults shall fail closed for output state and fail open for safe observation only.

## 8. Safety Acceptance Criteria

Phase 0 is complete for safety/security only when:

1. Credentials and secret-handling rules are documented.
2. Topic ACL responsibilities are defined for ESP32 and Node-RED.
3. Command allowlist and replay/TTL rules are documented.
4. Permitted and prohibited hardware are explicitly identified.
5. Startup, reset, communication-loss, and timeout safe states are defined.
6. A reviewer confirms no real vehicle control is in scope.

