# MQTT Topic and JSON Contract

## 1. Broker and Topic Convention

The final topic convention is:

```text
vehicles/{vehicleId}/telemetry
vehicles/{vehicleId}/status
vehicles/{vehicleId}/event
vehicles/{vehicleId}/command
vehicles/{vehicleId}/command/ack
```

- `vehicleId` must match `[a-z0-9][a-z0-9-]{2,31}`.
- The examples use `vehicle-001`.
- No user-controlled text may be appended as an MQTT wildcard or topic separator.
- QoS and retain defaults:
  - Telemetry: QoS 0 or 1, no retain.
  - Status: QoS 1, retain only when last status on arrival is operationally useful.
  - Events: QoS 1, no retain.
  - Commands: QoS 1, no retain.
  - Command acknowledgements: QoS 1, no retain.

## 2. Common Rules

- Payloads are UTF-8 JSON objects.
- Required fields are not omitted.
- Timestamps use ISO 8601 UTC with a trailing `Z`, for example `2026-12-17T14:30:10Z`.
- Numbers do not use strings.
- Unknown/unsupported fields may be ignored only if forward compatibility is required; known fields with invalid types or ranges invalidate the payload.
- Publishers and subscribers must use clock synchronization or clearly handle clock skew.

## 3. Telemetry Schema

Topic:

```text
vehicles/{vehicleId}/telemetry
```

Required fields:

| Field | Type | Unit/rules |
|---|---|---|
| `vehicleId` | string | Must match the topic `vehicleId`. |
| `timestamp` | string | ISO 8601 UTC producer timestamp. |
| `latitude` | number | WGS84 decimal degrees; range -90 to 90. |
| `longitude` | number | WGS84 decimal degrees; range -180 to 180. |
| `speedKph` | number | km/h; range 0 to 300. |
| `gpsFix` | boolean | `true` for valid GPS fix per [gps-data-policy.md](gps-data-policy.md). |
| `satellites` | integer | 0 to 64. |
| `hdop` | number or null | 0.5 to 99.9 or `null` if unavailable. |
| `sequence` | integer | Monotonically increasing per connection/session; wrap handled at device implementation. |

Example:

```json
{
  "vehicleId": "vehicle-001",
  "timestamp": "2026-12-17T14:30:10Z",
  "latitude": 12.9716,
  "longitude": 77.5946,
  "speedKph": 42.5,
  "gpsFix": true,
  "satellites": 8,
  "hdop": 1.2,
  "sequence": 1042
}
```

## 4. Status Schema

Topic:

```text
vehicles/{vehicleId}/status
```

Required fields:

| Field | Type | Unit/rules |
|---|---|---|
| `vehicleId` | string | Must match the topic `vehicleId`. |
| `timestamp` | string | ISO 8601 UTC. |
| `deviceState` | string | `valid`, `stale`, `invalid`, `unknown`, or `offline`. |
| `mqttConnected` | boolean | MQTT session state of publisher. |
| `gpsFix` | boolean | Latest GPS fix state. |

Example:

```json
{
  "vehicleId": "vehicle-001",
  "timestamp": "2026-12-17T14:30:11Z",
  "deviceState": "valid",
  "mqttConnected": true,
  "gpsFix": true
}
```

## 5. Event Schema

Topic:

```text
vehicles/{vehicleId}/event
```

Required fields:

| Field | Type | Rules |
|---|---|---|
| `vehicleId` | string | Must match the topic `vehicleId`. |
| `timestamp` | string | ISO 8601 UTC. |
| `eventId` | string | Unique publisher-generated event identifier. |
| `eventType` | string | For example `GEOFENCE_ENTER`, `GEOFENCE_EXIT`, or `UNAUTHORIZED_MOVEMENT`. |
| `details` | object | Event-specific string/number/boolean values. |

Example:

```json
{
  "vehicleId": "vehicle-001",
  "timestamp": "2026-12-17T14:31:00Z",
  "eventId": "evt-20261217-143100-001",
  "eventType": "GEOFENCE_EXIT",
  "details": {
    "geofenceId": "home-zone",
    "latitude": 12.9716,
    "longitude": 77.5946
  }
}
```

## 6. Command and Acknowledgement Schemas

Command topic:

```text
vehicles/{vehicleId}/command
```

Required fields:

| Field | Type | Rules |
|---|---|---|
| `vehicleId` | string | Must match the topic `vehicleId`. |
| `timestamp` | string | ISO 8601 UTC. |
| `commandId` | string | Unique, replay-resistant identifier. |
| `action` | string | Initial safe demonstration allowlist: `OUTPUT_ON`, `OUTPUT_OFF`, or `OUTPUT_PULSE`. |
| `durationMs` | integer | 100 to 5000 for `OUTPUT_PULSE`; 0 otherwise. |
| `ttlSeconds` | integer | 1 to 30. |

Command example:

```json
{
  "vehicleId": "vehicle-001",
  "timestamp": "2026-12-17T14:32:00Z",
  "commandId": "cmd-20261217-143200-001",
  "action": "OUTPUT_PULSE",
  "durationMs": 500,
  "ttlSeconds": 10
}
```

Acknowledgement topic:

```text
vehicles/{vehicleId}/command/ack
```

Required fields:

| Field | Type | Rules |
|---|---|---|
| `vehicleId` | string | Must match the topic `vehicleId`. |
| `timestamp` | string | ISO 8601 UTC. |
| `commandId` | string | Matching command identifier. |
| `accepted` | boolean | Whether the command passed validation and safety checks. |
| `result` | string | `completed`, `rejected`, `expired`, or `failed`. |

Acknowledgement example:

```json
{
  "vehicleId": "vehicle-001",
  "timestamp": "2026-12-17T14:32:01Z",
  "commandId": "cmd-20261217-143200-001",
  "accepted": true,
  "result": "completed"
}
```

## 7. Validation Expectations

Node-RED and firmware shall reject or mark payloads invalid when:

- required fields are absent or have wrong types;
- `vehicleId` does not match the topic;
- coordinates or `speedKph` are outside stated ranges;
- `timestamp` cannot be parsed or is implausibly skewed;
- MQTT command fields are not allowed or TTL has expired;
- command identifiers are replayed or duplicated.

