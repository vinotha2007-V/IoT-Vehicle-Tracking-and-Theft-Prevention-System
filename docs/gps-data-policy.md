# GPS Validity and Stale-Data Policy

## 1. Data States

The following states are used consistently across firmware, Node-RED, Dashboard 2.0, MQTT status, and requirements:

- `valid`: recent telemetry passes fix and plausibility checks.
- `stale`: last valid location remains known but telemetry freshness has expired.
- `invalid`: payload or GPS fix fails validation.
- `unknown`: no usable GPS or telemetry state has been established.
- `offline`: MQTT/device heartbeat indicates disconnection or the device is not reporting.

The dashboard shall label location and freshness separately. A stale location may be retained for context but shall not be presented as current.

## 2. Initial Validity Rules

A telemetry payload is eligible for GPS processing when all of the following are true:

1. Required JSON fields exist and types/ranges pass `mqtt-contract.md`.
2. `gpsFix` is `true`.
3. Latitude is between -90 and 90 and longitude is between -180 and 180.
4. `speedKph` is between 0 and 300.
5. `satellites` is between 0 and 64.
6. `hdop` is `null` or between 0.5 and 99.9.
7. Timestamp is parseable and within the configured clock-skew/future-sample limit.

Recommended initial thresholds are:

| Parameter | Initial value |
|---|---|
| Telemetry freshness | 15 seconds |
| Maximum forward clock skew | 60 seconds |
| Maximum stationarity sample distance | 25 meters |
| Maximum credible horizontal jump | 500 meters per 10 seconds |
| Minimum satellites for normal processing | 4 |
| Maximum HDOP for normal processing | 5.0 |

Deployments may tune thresholds after documented field tests. Safety-critical decisions shall remain conservative.

## 3. GPS Quality Rules

- `gpsFix: true` plus sufficient satellites and HDOP may enter `valid`.
- `gpsFix: false` or no-fix NMEA is `invalid` for location use.
- `gpsFix: true` with fewer than 4 satellites or HDOP above 5.0 may be marked `invalid` or `unknown` for normal tracking, as configured.
- Missing HDOP may be `unknown` quality, not necessarily invalid, if fix and coordinates are otherwise credible.
- A low-quality sample should not replace the last known valid location silently.

## 4. Freshness and Stale Rules

The initial stale threshold is 15 seconds. State transitions should use the broker receipt time and producer timestamp consistently:

- If a valid sample is received and is no more than 15 seconds old, state is `valid`.
- If the last valid sample is older than 15 seconds, state is `stale`, even if an older retained location remains visible.
- If MQTT/device heartbeat exceeds the configured offline threshold, state is `offline`.
- If no usable fix or prior location exists, state is `unknown` until an eligible sample arrives.
- Invalid payload/fix states are `invalid` unless the system policy maps no-fix to `unknown`.

The dashboard shall show “last received” and “last valid position” times. The 15-second threshold is a starting point and shall be configurable.

## 5. Timestamp and Sequence Rules

- Treat timestamps more than 60 seconds in the future as invalid.
- Reject or isolate timestamps too far in the past for freshness; the exact ingestion retention window is configurable.
- Process out-of-order telemetry without overwriting a newer known point. Higher `sequence` values indicate newer samples within a publisher session.
- If sequence restarts or wraps, the implementation shall define reset detection before relying on it for duplicate suppression.
- Receipt time shall not be substituted for producer timestamp without labeling it as broker receipt time.

## 6. Route and Movement Filtering

- Retain only validated, fresh points for normal route history.
- Do not add a second point that is within 25 meters and within the configured minimum interval unless the route must preserve dwell evidence.
- Use 500 meters per 10 seconds as an initial implausible horizontal-jump guard. This rule is not appropriate for every vehicle or test route and shall be configurable.
- A jump can be rejected or flagged; it shall not automatically become an alert solely based on one implausible sample.
- Unauthorized-movement rules require sustained or corroborated movement and shall include hysteresis to avoid GPS noise.

## 7. Stale and Offline Behavior

On stale/offline transitions:

- Preserve the last known valid location separately from current position.
- Clearly mark stale/offline status on the dashboard and map.
- Stop geofence and unauthorized-movement decisions based on stale points unless a documented policy says otherwise.
- Resume normal processing only after a new valid, fresh sample is received.
- Generate a separate diagnostic/event if the stale state persists; avoid repeated alert spam.

Example of a state label:

```text
Device: OFFLINE
Location: Last known valid position (received 2026-12-17T14:30:10Z)
Freshness: 3 minutes 20 seconds old
```

