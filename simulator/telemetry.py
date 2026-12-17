"""Validation and JSON conversion for the approved telemetry contract."""

import math
from datetime import datetime
from typing import Any

try:
    from .gps_simulator import GPSSample
except ImportError:
    from gps_simulator import GPSSample


VEHICLE_ID = "vehicle-001"
DATA_FIELDS = (
    "vehicleId",
    "timestamp",
    "latitude",
    "longitude",
    "speedKph",
    "gpsFix",
    "satellites",
    "hdop",
    "sequence",
)


def _utc_timestamp(value: str) -> datetime:
    if not value.endswith("Z"):
        raise ValueError("timestamp must use UTC trailing Z")
    return datetime.fromisoformat(value[:-1] + "+00:00")


def validate_payload(payload: dict[str, Any]) -> None:
    if set(payload) != set(DATA_FIELDS):
        raise ValueError("telemetry payload fields do not match the MQTT contract")
    if payload["vehicleId"] != VEHICLE_ID:
        raise ValueError("vehicleId must be vehicle-001")

    timestamp = payload["timestamp"]
    if not isinstance(timestamp, str):
        raise TypeError("timestamp must be a string")
    _utc_timestamp(timestamp)

    latitude = payload["latitude"]
    longitude = payload["longitude"]
    speed = payload["speedKph"]
    gps_fix = payload["gpsFix"]
    satellites = payload["satellites"]
    hdop = payload["hdop"]
    sequence = payload["sequence"]

    if not isinstance(latitude, (int, float)) or isinstance(latitude, bool):
        raise TypeError("latitude must be numeric")
    if not math.isfinite(latitude) or not -90 <= latitude <= 90:
        raise ValueError("latitude is outside the approved range")

    if not isinstance(longitude, (int, float)) or isinstance(longitude, bool):
        raise TypeError("longitude must be numeric")
    if not math.isfinite(longitude) or not -180 <= longitude <= 180:
        raise ValueError("longitude is outside the approved range")

    if not isinstance(speed, (int, float)) or isinstance(speed, bool):
        raise TypeError("speedKph must be numeric")
    if not math.isfinite(speed) or not 0 <= speed <= 300:
        raise ValueError("speedKph is outside the approved range")

    if not isinstance(gps_fix, bool):
        raise TypeError("gpsFix must be boolean")

    if not isinstance(satellites, int) or isinstance(satellites, bool):
        raise TypeError("satellites must be an integer")
    if not 0 <= satellites <= 64:
        raise ValueError("satellites is outside the approved range")

    if hdop is not None:
        if not isinstance(hdop, (int, float)) or isinstance(hdop, bool):
            raise TypeError("hdop must be numeric or null")
        if not math.isfinite(hdop) or not 0.5 <= hdop <= 99.9:
            raise ValueError("hdop is outside the approved range")

    if not isinstance(sequence, int) or isinstance(sequence, bool) or sequence < 0:
        raise ValueError("sequence must be a non-negative integer")


def sample_to_payload(sample: GPSSample) -> dict[str, Any]:
    payload = {
        "vehicleId": sample.vehicleId,
        "timestamp": sample.timestamp,
        "latitude": sample.latitude,
        "longitude": sample.longitude,
        "speedKph": sample.speedKph,
        "gpsFix": sample.gpsFix,
        "satellites": sample.satellites,
        "hdop": sample.hdop,
        "sequence": sample.sequence,
    }
    validate_payload(payload)
    return payload
