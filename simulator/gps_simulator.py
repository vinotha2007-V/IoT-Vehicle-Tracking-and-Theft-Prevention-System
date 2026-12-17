"""Deterministic synthetic GPS route generation."""

import math
import random
from dataclasses import dataclass
from datetime import datetime, timezone


VEHICLE_ID = "vehicle-001"


@dataclass
class GPSSample:
    vehicleId: str
    timestamp: str
    latitude: float
    longitude: float
    speedKph: float
    gpsFix: bool
    satellites: int
    hdop: float | None
    sequence: int


class GPSSimulator:
    def __init__(
        self,
        latitude: float = 12.9716,
        longitude: float = 77.5946,
        heading_degrees: float = 45.0,
        seed: int | None = None,
    ) -> None:
        self.vehicle_id = VEHICLE_ID
        self.latitude = latitude
        self.longitude = longitude
        self.heading_radians = math.radians(heading_degrees)
        self.speed = 25.0
        self.sequence = 0
        self.random = random.Random(seed)

    def next_sample(self) -> GPSSample:
        self.sequence += 1

        # Keep the software simulation in a small synthetic route area.
        self.heading_radians += math.radians(self.random.uniform(-8.0, 8.0))
        self.speed = max(0.0, min(90.0, self.speed + self.random.uniform(-4.0, 4.0)))

        meters_per_second = self.speed / 3.6
        distance_meters = meters_per_second * 1.0
        earth_radius_meters = 6_371_000.0

        north_meters = math.cos(self.heading_radians) * distance_meters
        east_meters = math.sin(self.heading_radians) * distance_meters
        latitude_delta = north_meters / earth_radius_meters
        longitude_delta = east_meters / (
            earth_radius_meters * math.cos(math.radians(self.latitude))
        )

        self.latitude += math.degrees(latitude_delta)
        self.longitude += math.degrees(longitude_delta)

        gps_fix = self.random.random() >= 0.05
        satellites = self.random.randint(6, 12) if gps_fix else self.random.randint(0, 3)
        hdop = round(self.random.uniform(0.8, 2.5), 1) if gps_fix else None

        return GPSSample(
            vehicleId=self.vehicle_id,
            timestamp=datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
            latitude=round(self.latitude, 6),
            longitude=round(self.longitude, 6),
            speedKph=round(self.speed, 1),
            gpsFix=gps_fix,
            satellites=satellites,
            hdop=hdop,
            sequence=self.sequence,
        )
