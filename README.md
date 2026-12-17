# IoT Vehicle Tracking and Theft Prevention System

## Project Overview

The **IoT Vehicle Tracking and Theft Prevention System** is a software-based simulation project designed to monitor vehicle location, speed, GPS status, and security events in real time.

The system uses MQTT communication, Python-based GPS simulation, and Node-RED Dashboard 2.0 to display vehicle information and demonstrate theft-prevention features.

**Note:** This project is 100% software simulation-based. No physical hardware or real vehicle connection is used.

## Objectives

- Simulate real-time vehicle GPS tracking.
- Monitor vehicle speed and GPS status.
- Exchange vehicle telemetry using MQTT.
- Display vehicle information through a dashboard.
- Demonstrate geofence monitoring and theft alerts.
- Simulate relay control for demonstration purposes only.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | GPS simulation and telemetry |
| MQTT | Communication protocol |
| Mosquitto | MQTT broker |
| Node-RED | Data processing and dashboard |
| Dashboard 2.0 | Vehicle monitoring interface |
| Paho MQTT | Python MQTT communication |

## System Architecture

```text
Python GPS Simulator
        |
        v
   MQTT Publisher
        |
        v
 Mosquitto MQTT Broker
        |
        v
      Node-RED
        |
        v
 Dashboard 2.0
        |
        v
 Vehicle Monitoring
```

## Project Features

- Simulated GPS coordinates
- Vehicle speed monitoring
- GPS fix and satellite status
- MQTT-based telemetry communication
- Live vehicle monitoring dashboard
- Geofence monitoring (planned)
- Theft alert demonstration (planned)
- Software-only relay simulation (planned)

## MQTT Topics

| Topic | Purpose |
|---|---|
| `vehicles/{vehicleId}/telemetry` | Vehicle GPS and speed data |
| `vehicles/{vehicleId}/status` | Vehicle status |
| `vehicles/{vehicleId}/event` | Vehicle events |
| `vehicles/{vehicleId}/command` | Simulated commands |
| `vehicles/{vehicleId}/command/ack` | Command acknowledgements |

## Project Structure

```text
IoT Vehicle Tracking and Theft Prevention System/
│
├── config/
│   ├── mosquitto.conf
│   ├── acl
│   └── test-data/
│
├── docs/
│   ├── requirements.md
│   ├── mqtt-contract.md
│   ├── gps-data-policy.md
│   ├── security-and-safety.md
│   └── phase-checklist.md
│
├── simulator/
│   ├── __init__.py
│   ├── gps_simulator.py
│   ├── telemetry.py
│   └── mqtt_publisher.py
│
└── README.md
```

## Installation Requirements

- Python 3.13+
- Node.js
- Node-RED
- Mosquitto MQTT Broker
- P
- 
