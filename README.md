 Distributed IoT Agricultural Monitoring Platform
## 1\. Project Overview

This project aims to develop a distributed IoT platform for monitoring three agricultural plots (Plot A, Plot B, and Plot C).

The platform simulates environmental sensors using Python scripts to generate real-time agricultural measurements. The generated data is transmitted through RabbitMQ and consumed by independent services for processing, monitoring, and alert detection.

The system uses gRPC for communication between distributed services, particularly for retrieving plot information and monitoring thresholds.

PostgreSQL is used as the centralized relational database to store agricultural measurements and alerts.

A React-based dashboard provides an interactive interface for monitoring real-time environmental conditions, visualizing historical measurements, and displaying detected alerts.

 ## 2\. Main Objectives

\- Simulate IoT sensors using Python.
\- Monitor environmental conditions across three agricultural plots.
\- Implement asynchronous communication using RabbitMQ.
\- Enable inter-service communication using gRPC.
\- Develop independent services for data processing and alert detection.
\- Store and manage historical measurements using PostgreSQL.
\- Provide a React-based monitoring dashboard.
\- Apply distributed systems concepts such as modularity, decoupling, scalability, and fault tolerance.
 
## 3\. System Architecture

The platform is composed of several independent components that communicate through messaging and remote procedure calls.

\| Component | Description |
\|---|---|
\| Python Data Generators | Simulate environmental sensors and generate periodic agricultural measurements. |
\| RabbitMQ | Message broker responsible for asynchronous communication between services. |
\| Processing Service | Receives, validates, and processes incoming sensor measurements. |
\| Alert Service | Detects abnormal environmental conditions based on predefined thresholds and generates alerts. |
\| gRPC Services | Enable communication between distributed components and provide access to plot information and monitoring thresholds. |
\| PostgreSQL | Centralized relational database used to store measurements, plot information, and alerts. |
\| Backend / API Gateway | Provides API endpoints to make monitoring data and alerts accessible to the dashboard. |
\| React Dashboard | Provides an interactive interface for real-time monitoring, historical data visualization, and alert management. |

For more details, see [System Architecture]\(docs/architecture.md).

## 4\. Technologies Used

Programming Languages
\- Python
\- JavaScript

   Communication and Messaging
\- RabbitMQ
\- gRPC
\- Protocol Buffers

  Database
\- PostgreSQL
 
  Backend
\- Python
\- FastAPI (for REST API endpoints, where applicable)

  Frontend
\- React

 Development and Deployment
\- Git and GitHub
\- Docker and Docker Compose (where applicable)
 

\*Note: The directory names above illustrate the main logical components. They should be adjusted to match the actual repository structure.\*

## 5\. Data Monitoring

The platform monitors three agricultural plots (Plot A, Plot B, and Plot C) using simulated environmental measurements:

\- Air temperature.
\- Soil humidity.
\- Air humidity.

The Python generators periodically produce measurements that are transmitted through RabbitMQ.

The processing service handles incoming data, while the alert service detects abnormal conditions and generates alerts when predefined thresholds are exceeded.

The measurements and alerts are stored in PostgreSQL and made available to the dashboard.

 ## 6\. Distributed Systems Concepts

This project demonstrates several distributed systems principles:

\- Asynchronous communication using RabbitMQ.
\- Remote procedure calls using gRPC.
\- Decoupling between data producers and consumers.
\- Independent and modular service architecture.
\- Centralized data persistence using PostgreSQL.
\- Inter-service communication.
\- Real-time data processing and alert detection.
\- Scalability through independent services.

## 7\. Project Status

Current phase: Development and integration of distributed services.

The project involves the progressive implementation and integration of the following components:

\- Environmental data generation.
\- Message transmission through RabbitMQ.
\- Inter-service communication using gRPC.
\- Measurement processing and alert detection.
\- Data persistence using PostgreSQL.
\- Backend API integration.
\- React dashboard development.

 ## 8\. Contributors

Developed as part of a Distributed Systems academic project.

\## Lancement du système

Prérequis : Docker Desktop et Git.

   git clone https\://github.com/soukainaelgad/distributed-systems-project.git
    cd distributed-systems-project/deployment
    docker compose up --build

\| Service | URL |
\|---|---|
\| Dashboard React | http\://localhost:3000 |
\| Grafana (admin/admin) | http\://localhost:3001 |
\| Prometheus | http\://localhost:9090 |
\| RabbitMQ (guest/guest) | http\://localhost:15672 |

\## Captures d'écran

\- Dashboard React : \`results/dashboard-react.png\`
\- Supervision Grafana : \`results/grafana-supervision.png\`

\## Connexion à l'API et supervision (réseau Tailscale)

Le dashboard lit l'API de la gateway via Tailscale (adresse configurée dans \`src/dashboard/.env\`, variable \`VITE_API_URL\`) :

\| Fonction | Endpoint |
\|---|---|
\| Dernière mesure d'une parcelle | \`GET /api/gateways/{A,B,C}/latest\` |
\| Historique d'une parcelle | \`GET /api/gateways/{A,B,C}/history\` |
\| Alertes | \`GET /api/alerts\` |

Prérequis : être connecté à Tailscale et que l'API tourne sur le PC de Nawal.

Developed as part of a Distributed Systems academic project.

## Lancement du système

Prérequis : Docker Desktop et Git.

    git clone https://github.com/soukainaelgad/distributed-systems-project.git
    cd distributed-systems-project/deployment
    docker compose up --build

| Service | URL |
|---|---|
| Dashboard React | http://localhost:3000 |
| Grafana (admin/admin) | http://localhost:3001 |
| Prometheus | http://localhost:9090 |
| RabbitMQ (guest/guest) | http://localhost:15672 |

## Captures d'écran

- Dashboard React : `results/dashboard-react.png`
- Supervision Grafana : `results/grafana-supervision.png`

## Connexion à l'API et supervision (réseau Tailscale)

Le dashboard lit l'API de la gateway via Tailscale (adresse configurée dans `src/dashboard/.env`, variable `VITE_API_URL`) :

| Fonction | Endpoint |
|---|---|
| Dernière mesure d'une parcelle | `GET /api/gateways/{A,B,C}/latest` |
| Historique d'une parcelle | `GET /api/gateways/{A,B,C}/history` |
| Alertes | `GET /api/alerts` |

Prérequis : être connecté à Tailscale et que l'API tourne sur le PC de Nawal.

Prometheus (`deployment/monitoring/prometheus.yml`) lit les métriques de deux RabbitMQ : celui du docker-compose et celui partagé sur le réseau Tailscale (port 15692).
Prometheus (\`deployment/monitoring/prometheus.yml\`) lit les métriques de deux RabbitMQ : celui du docker-compose et celui partagé sur le réseau Tailscale (port 15692).
\=======
Developed as part of an academic Distributed Systems project.

The project is collaboratively developed by a team of students, with responsibilities distributed across the different system components.
  ## 9\. Installation and Execution Guide

  ### 9.1 Prerequisites

Before running the project, make sure the following tools are installed:

\- Python 3.x
\- Node.js and npm (for the React dashboard)
\- PostgreSQL
\- RabbitMQ
\- Git

Additional dependencies may be required depending on the services being executed.

 ### 9.2 Clone the Repository

Clone the project repository from GitHub:

\`\`\`bash
git clone YOUR_REPOSITORY_URL
\`\`\`

Navigate to the project directory:

\`\`\`bash
cd distributed-systems-project
\`\`\`

 ###  9.3 Configure the Environment

Configure the environment variables required by the different services.

These may include:

\- RabbitMQ connection settings.
\- PostgreSQL database connection settings.
\- gRPC server addresses.
\- Backend API configuration.

Each service must be configured with the appropriate network addresses and connection parameters.

A \`.env.example\` file can be provided to illustrate the required configuration without exposing sensitive credentials.

 ###  9.4 Install Dependencies

Install the Python dependencies required by the backend and distributed services.

\`\`\`bash
pip install -r requirements.txt
\`\`\`

For the React dashboard, navigate to its directory and install the dependencies:

\`\`\`bash
npm install
\`\`\`

If individual services have separate dependency files, install their dependencies separately.

# 9.5 Database Configuration

Make sure PostgreSQL is running and accessible.

Create the required project database and configure the database connection parameters.

Initialize the database schema and tables before starting the services.

 ### 9.6 Launch the Application

Start the infrastructure and services in the following logical order:

1\. Start PostgreSQL.
2\. Start RabbitMQ.
3\. Start the gRPC services.
4\. Start the Processing Service.
5\. Start the Alert Service.
6\. Start the Backend / API Gateway.
7\. Start the React Dashboard.
8\. Start the Python sensor generators.

The services must be configured to communicate using the appropriate network addresses.

### 9.7 Access the Dashboard

Once the backend and frontend are running, open the React dashboard in a web browser using the configured local address.

The dashboard provides access to:

\- Real-time agricultural measurements.
\- Historical sensor data.
\- Monitoring information for the three agricultural plots.
\- Detected environmental alerts.

 ### 9.8 Network Configuration

For distributed deployment across multiple computers, ensure that all participating machines can communicate over the network.

Configure the appropriate IP addresses, service ports, firewall rules, and connection parameters.

Services must use the actual network address of remote machines rather than \`localhost\` when communicating across different computers.

### 9.9 Testing and Verification

Before running the complete application, verify:

\- RabbitMQ connectivity.
\- PostgreSQL connectivity.
\- gRPC service availability.
\- Communication between distributed services.
\- Successful reception and processing of sensor measurements.
\- Alert detection and persistence.
\- Successful communication between the backend and React dashboard.
\>>>>>>> main
