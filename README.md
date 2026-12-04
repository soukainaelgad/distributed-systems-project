# Distributed IoT Agricultural Monitoring Platform

## 1. Project Overview

This project aims to develop a distributed IoT platform for monitoring three agricultural plots (Plot A, Plot B, and Plot C).

The platform simulates environmental sensors using Python scripts to generate periodic agricultural measurements. The generated data is transmitted through RabbitMQ and consumed by independent services for processing, monitoring, and alert detection.

The system uses gRPC for communication between distributed services, particularly for retrieving plot information and monitoring thresholds.

PostgreSQL is used as the centralized relational database to store agricultural measurements and alerts.

A React-based dashboard provides an interactive interface for monitoring environmental conditions, visualizing historical measurements, and displaying detected alerts.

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

**Programming Languages**
- Python
- JavaScript

**Communication and Messaging**
- RabbitMQ
- gRPC
- Protocol Buffers

**Database**
- PostgreSQL

**Backend**
- Python
- FastAPI

**Frontend**
- React

**Development and Deployment**
- Git and GitHub
- Docker
- Docker Compose
- Tailscale
- Prometheus
- Grafana

## 5. Data Monitoring

The platform monitors three agricultural plots (Plot A, Plot B, and Plot C) using simulated environmental measurements:

- Air temperature.
- Soil humidity.
- Air humidity.

The Python generators periodically produce measurements that are transmitted through RabbitMQ.

The processing service handles incoming data, while the alert service detects abnormal conditions and generates alerts when predefined thresholds are exceeded.

The measurements and alerts are stored in PostgreSQL and made available to the dashboard through the backend API.

## 6. Distributed Systems Concepts

This project demonstrates several distributed systems principles:

- Asynchronous communication using RabbitMQ.
- Remote procedure calls using gRPC.
- Decoupling between data producers and consumers.
- Independent and modular service architecture.
- Centralized data persistence using PostgreSQL.
- Inter-service communication.
- Real-time data processing and alert detection.
- Scalability through independent services.

## 7. Project Status

**Current phase: Development and integration of distributed services.**

The project involves the implementation and integration of the following components:

- Environmental data generation.
- Message transmission through RabbitMQ.
- Inter-service communication using gRPC.
- Measurement processing and alert detection.
- Data persistence using PostgreSQL.
- Backend API integration.
- React dashboard development.
- Monitoring and deployment using Docker Compose, Prometheus, and Grafana.

## 8. Contributors

Developed collaboratively as part of an academic Distributed Systems project.

The project is developed by a team of students, with responsibilities distributed across the different system components.

## 9. Installation and Execution Guide

### 9.1. Prerequisites

Before running the project, make sure the following tools are installed:

- Git
- Docker Desktop
- Docker Compose (included with Docker Desktop)

For access to the distributed API and monitoring services, Tailscale may also be required.

### 9.2. Clone the Repository

Clone the project repository:

```bash
git clone https://github.com/soukainaelgad/distributed-systems-project.git
```

Navigate to the deployment directory:

```bash
cd distributed-systems-project/deployment
```

### 9.3. Configure the Environment

Some services require environment variables to communicate with other components.

In particular, the React dashboard uses the `VITE_API_URL` variable in:

```text
src/dashboard/.env
```

This variable specifies the address of the backend API Gateway.

The dashboard communicates with the API through the Tailscale network. Make sure the configured address corresponds to the machine hosting the API.

Do not commit private credentials or sensitive configuration files to the repository.

### 9.4. Launch the System Using Docker Compose

From the `deployment` directory, execute:

```bash
docker compose up --build
```

This command builds the configured Docker images and starts the services defined in the Docker Compose configuration.

To stop the containers, use:

```bash
docker compose down
```

### 9.5. Access the Services

Once the services are running, the following interfaces are available locally:

| Service | URL | Credentials |
|---|---|---|
| React Dashboard | http://localhost:3000 | — |
| Grafana | http://localhost:3001 | admin / admin |
| Prometheus | http://localhost:9090 | — |
| RabbitMQ Management | http://localhost:15672 | guest / guest |

### 9.6. Dashboard and API Communication

The React dashboard communicates with the Backend API Gateway through the Tailscale network.

The API must be running on the machine hosting the gateway, and the participating machines must be connected to the same Tailscale network.

The dashboard uses the following endpoints:

| Function | Endpoint |
|---|---|
| Latest measurement of a plot | `GET /api/gateways/{A,B,C}/latest` |
| Historical measurements of a plot | `GET /api/gateways/{A,B,C}/history` |
| Detected alerts | `GET /api/alerts` |

**Note:** The API Gateway is hosted on a separate machine. Therefore, access to these endpoints depends on the availability of that machine and its network connection.

### 9.7. Monitoring and Supervision

Prometheus is configured through:

```text
deployment/monitoring/prometheus.yml
```

It collects monitoring metrics from two RabbitMQ instances:

- The RabbitMQ instance running through Docker Compose.
- The shared RabbitMQ instance accessible through the Tailscale network on port `15692`.

Grafana provides dashboards for visualizing monitoring metrics and supervising the system.

### 9.8. Testing and Verification

After launching the system, verify the following:

- Successful startup of the configured Docker containers.
- RabbitMQ connectivity.
- PostgreSQL connectivity.
- Availability of the gRPC services.
- Communication between distributed services.
- Successful reception and processing of sensor measurements.
- Detection and persistence of environmental alerts.
- Successful communication between the Backend API Gateway and React dashboard.
- Availability of monitoring metrics in Prometheus and Grafana.

## 10. Screenshots

The following screenshots illustrate the application's interfaces and monitoring capabilities:

- **React Dashboard:** `results/dashboard-react.png`
- **Grafana Supervision:** `results/grafana-supervision.png`
