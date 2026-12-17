"""Paho MQTT publisher for the software-only GPS telemetry simulator."""

import json
import os
import signal
import time

import paho.mqtt.client as mqtt

try:
    from .gps_simulator import GPSSimulator
    from .telemetry import sample_to_payload
except ImportError:
    from gps_simulator import GPSSimulator
    from telemetry import sample_to_payload


BROKER_HOST = "127.0.0.1"
BROKER_PORT = 1884
MQTT_USERNAME = "vehicle_sim"
VEHICLE_ID = "vehicle-001"
TELEMETRY_TOPIC = f"vehicles/{VEHICLE_ID}/telemetry"
PASSWORD_ENVIRONMENT_VARIABLE = "VEHICLE_SIM_MQTT_PASSWORD"


class MQTTPublisher:
    def __init__(self, password: str, publish_interval_seconds: float = 1.0) -> None:
        self.publish_interval_seconds = publish_interval_seconds
        self.connected = False
        self.stop_requested = False

        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self.client.username_pw_set(MQTT_USERNAME, password)
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect

    def _on_connect(self, client, userdata, flags, reason_code, properties) -> None:
        if reason_code == 0:
            self.connected = True
            print(f"Connected to MQTT broker and ready to publish {TELEMETRY_TOPIC}")
        else:
            self.connected = False
            print(f"MQTT authentication or connection failed (reason={reason_code})")

    def _on_disconnect(self, client, userdata, disconnect_flags, reason_code, properties) -> None:
        self.connected = False

    def request_stop(self, signum=None, frame=None) -> None:
        self.stop_requested = True

    def run(self) -> None:
        simulator = GPSSimulator(seed=1)

        signal.signal(signal.SIGINT, self.request_stop)
        signal.signal(signal.SIGTERM, self.request_stop)

        self.client.reconnect_delay_set(min_delay=1, max_delay=30)
        self.client.connect(BROKER_HOST, BROKER_PORT, keepalive=30)
        self.client.loop_start()

        try:
            while not self.stop_requested:
                if not self.connected:
                    time.sleep(self.publish_interval_seconds)
                    continue

                payload = sample_to_payload(simulator.next_sample())
                encoded = json.dumps(payload, separators=(",", ":"))
                result = self.client.publish(TELEMETRY_TOPIC, encoded, qos=0, retain=False)
                if result.rc != mqtt.MQTT_ERR_SUCCESS:
                    print(f"Telemetry publish failed (reason={result.rc})")

                time.sleep(self.publish_interval_seconds)
        finally:
            self.client.disconnect()
            self.client.loop_stop()


def main() -> None:
    password = os.environ.get(PASSWORD_ENVIRONMENT_VARIABLE)
    if not password:
        raise SystemExit(
            f"{PASSWORD_ENVIRONMENT_VARIABLE} is not set; password was not read from chat or source"
        )

    MQTTPublisher(password=password).run()


if __name__ == "__main__":
    main()
