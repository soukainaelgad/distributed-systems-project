# Distributed IoT Agricultural Monitoring Platform

## 1. Project Overview

This project aims to develop a distributed IoT platform for monitoring three agricultural plots (Plot A, Plot B, and Plot C).

The platform simulates environmental sensors using Python scripts to generate real-time agricultural measurements. The generated data is transmitted through RabbitMQ and consumed by independent services for processing, monitoring, and alert detection.

The system uses gRPC for communication between distributed services, particularly for retrieving plot information and monitoring thresholds.

PostgreSQL is used as the centralized relational database to store agricultural measurements and alerts.

A React-based dashboard provides an interactive interface for monitoring real-time environmental conditions, visualizing historical measurements, and displaying detected alerts.

## 2. Main Objectives

- Simulate IoT sensors using Python.
- Monitor environmental conditions across three agricultural plots.
- Implement asynchronous communication using RabbitMQ.
- Enable inter-service communication using gRPC.
- Develop independent services for data processing and alert detection.
- Store and manage historical measurements using PostgreSQL.
- Provide a React-based monitoring dashboard.
- Apply distributed systems concepts such as modularity, decoupling, scalability, and fault tolerance.

## 3. System Architecture

The platform is composed of several independent components that communicate through messaging and remote procedure calls.

| Component | Description |
|---|---|
| Python Data Generators | Simulate environmental sensors and generate periodic agricultural measurements. |
| RabbitMQ | Message broker responsible for asynchronous communication between services. |
| Processing Service | Receives, validates, and processes incoming sensor measurements. |
| Alert Service | Detects abnormal environmental conditions based on predefined thresholds and generates alerts. |
| gRPC Services | Enable communication between distributed components and provide access to plot information and monitoring thresholds. |
| PostgreSQL | Centralized relational database used to store measurements, plot information, and alerts. |
| Backend / API Gateway | Provides API endpoints to make monitoring data and alerts accessible to the dashboard. |
| React Dashboard | Provides an interactive interface for real-time monitoring, historical data visualization, and alert management. |

For more details, see [System Architecture](docs/architecture.md).

## 4. Technologies Used

### Programming Languages
- Python
- JavaScript

### Communication and Messaging
- RabbitMQ
- gRPC
- Protocol Buffers

### Database
- PostgreSQL

### Backend
- Python
- FastAPI (for REST API endpoints, where applicable)

### Frontend
- React

### Development and Deployment
- Git and GitHub
- Docker and Docker Compose (where applicable)

## 5. Project Structure

```text
distributed-systems-project/
│
├── docs/
│   ├── README.md
│   └── architecture.md
│
├── src/
│   ├── generators/
│   ├── processing/
│   ├── alert_service/
│   ├── parcelles/
│   ├── passerelle/
│   └── ...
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
```

*Note: The directory names above illustrate the main logical components. They should be adjusted to match the actual repository structure.*

## 6. Data Monitoring

The platform monitors three agricultural plots (Plot A, Plot B, and Plot C) using simulated environmental measurements:

- Air temperature.
- Soil humidity.
- Air humidity.

The Python generators periodically produce measurements that are transmitted through RabbitMQ.

The processing service handles incoming data, while the alert service detects abnormal conditions and generates alerts when predefined thresholds are exceeded.

The measurements and alerts are stored in PostgreSQL and made available to the dashboard.

## 7. Distributed Systems Concepts

This project demonstrates several distributed systems principles:

- Asynchronous communication using RabbitMQ.
- Remote procedure calls using gRPC.
- Decoupling between data producers and consumers.
- Independent and modular service architecture.
- Centralized data persistence using PostgreSQL.
- Inter-service communication.
- Real-time data processing and alert detection.
- Scalability through independent services.

## 8. Project Status

Current phase: Development and integration of distributed services.

The project involves the progressive implementation and integration of the following components:

- Environmental data generation.
- Message transmission through RabbitMQ.
- Inter-service communication using gRPC.
- Measurement processing and alert detection.
- Data persistence using PostgreSQL.
- Backend API integration.
- React dashboard development.

## 9. Contributors

Developed as part of an academic Distributed Systems project.

The project is collaboratively developed by a team of students, with responsibilities distributed across the different system components.
