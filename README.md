 Distributed IoT Agricultural Monitoring Platform

 1. Project Overview

This project aims to develop a distributed IoT platform for monitoring three agricultural plots (Plot A, Plot B, and Plot C).

The platform simulates environmental sensors using Python scripts to generate real-time agricultural data. The generated measurements are transmitted through MQTT, processed by independent services, and stored in a centralized database.

An interactive dashboard provides users with real-time monitoring, historical data visualization, and alerts when abnormal environmental conditions are detected.

 2. Main Objectives

- Simulate IoT sensors using Python.
- Monitor environmental conditions across three agricultural plots.
- Implement asynchronous communication using MQTT.
- Develop independent services for data processing and alert detection.
- Store and manage historical measurements.
- Provide an interactive monitoring dashboard.
- Apply distributed systems concepts such as modularity, decoupling, and scalability.

 3. System Architecture

The platform is composed of the following components:

| Component | Description |
|---|---|
| Python Data Generators | Simulate environmental sensors and generate measurements. |
| MQTT Broker (Mosquitto) | Handles message exchange between components. |
| Processing Service | Receives, validates, and processes incoming data. |
| Alert Service | Detects abnormal environmental conditions. |
| PostgreSQL | Stores measurements and generated alerts. |
| Streamlit Dashboard | Displays measurements, historical data, and alerts. |
| Docker Compose | Manages the deployment of services. |

For more details, see [System Architecture](docs/architecture.md).

 4. Technologies Used

- Python
- MQTT
- Eclipse Mosquitto
- PostgreSQL
- Streamlit
- Docker
- Docker Compose

 5. Project Structure:
 
distributed-systems-project/
│
├── docs/
│   ├── README.md
│   └── architecture.md
│
├── src/
│
├── tests/
│
├── deployment/
│
├── results/
│
├── .gitignore
│
└── README.md
 

  6. Data Monitoring

The system monitors three agricultural plots using simulated environmental measurements:

- Air temperature
- Soil humidity
- Air humidity

The measurements are generated periodically and transmitted to the platform for processing and storage.

 7. Distributed Systems Concepts:

This project demonstrates several distributed systems principles:

- Asynchronous communication through MQTT.
- Decoupling between data producers and consumers.
- Independent service components.
- Data persistence and centralized storage.
- Scalability through modular architecture.
- Containerized service deployment.

  8. Project Status:

Current phase: Project architecture and documentation.

Implementation and integration of the different services will be carried out progressively.

  9. Contributors

Developed as part of a Distributed Systems academic project.
