System Architecture – IoT Agricultural Monitoring Platform

  1. Project Overview

This project aims to develop a distributed IoT platform for monitoring three agricultural plots (Plot A, Plot B, and Plot C).

The platform collects environmental data from sensors, processes measurements, detects abnormal conditions, and provides real-time monitoring through a web dashboard.

The system follows a distributed architecture in which independent services communicate through a messaging system.

  2. System Architecture

The platform is composed of several independent components:

 2.1. Data Acquisition Layer:

This layer is responsible for generating simulated environmental measurements for three agricultural plots (Plot A, Plot B, and Plot C).

Python scripts are used to simulate sensor behavior and generate measurements such as:

- Air temperature
- Soil humidity
- Air humidity

Each Python script periodically generates data representing the environmental conditions of its corresponding agricultural plot.

The generated measurements are then published to the MQTT broker for distribution to the other components of the system.
 2.2. Communication Layer

The communication layer uses the MQTT protocol to exchange data between distributed components.

Mosquitto acts as the MQTT broker.

Its main responsibilities are:
- Receiving measurements published by sensor devices.
- Distributing messages to subscribed services.
- Enabling asynchronous communication between components.

  2.3. Data Processing Layer

This layer receives sensor measurements through MQTT subscriptions.

It is responsible for:
- Receiving incoming measurements.
- Validating the received data.
- Processing and organizing measurements.
- Forwarding processed data to the storage and monitoring components.

  2.4. Monitoring and Alert Management

This component monitors the measurements collected from the agricultural plots.

It compares sensor values with predefined thresholds to identify abnormal environmental conditions.

When a measurement exceeds a threshold, the system generates an alert to notify the user of a potentially problematic condition.

 2.5. Data Storage Layer

PostgreSQL is used as the database management system.

It stores:
- Sensor measurements.
- Plot information.
- Historical environmental data.
- Generated alerts.

This allows the platform to maintain historical records and retrieve information when needed.
 
 2.6. Presentation Layer

The presentation layer uses Streamlit to provide an interactive web dashboard.

The dashboard allows users to:
- Monitor the three agricultural plots.
- Visualize environmental measurements.
- Consult historical data.
- View detected alerts.
- Identify abnormal conditions.

 3. Communication Between Components

The system uses MQTT for asynchronous communication between sensor devices and backend services.

The general communication flow is:

1. Sensors collect environmental measurements.
2. Measurements are published to MQTT topics.
3. The MQTT broker receives and distributes messages.
4. Processing services consume and validate the messages.
5. Measurements and alerts are stored in PostgreSQL.
6. The dashboard retrieves and displays the information.

 4. Technologies Used

| Technology     | Role                            |
___________________________________________________
| Python         | Data simulation and processing  |
| MQTT           | Message communication protocol  |      
| Mosquitto      | MQTT broker                     |
| PostgreSQL     | Data storage                    |
| Streamlit      | Web dashboard                   |
| Docker         | Containerization                |
| Docker Compose | Multi-service orchestration     |
___________________________________________________

 5. Distributed System Characteristics

The architecture incorporates several distributed systems concepts:

- Decoupling: Components communicate through MQTT without requiring direct connections between services.
- Asynchronous communication:** Messages can be exchanged without requiring the sender and receiver to operate synchronously.
- Modularity: Each component has a specific responsibility.
- Scalability: The architecture can be extended to support additional agricultural plots and sensors.
-  Fault isolation: Independent services can be maintained and restarted separately.
-  Data persistence: PostgreSQL maintains historical measurements and alerts.

 6. Deployment Architecture

The platform uses Docker and Docker Compose to manage its services.

Each major backend component can run inside an independent container.

Docker Compose coordinates the containers and their communication, simplifying deployment, configuration, and maintenance.

 7. Conclusion

The proposed architecture provides a modular and distributed solution for agricultural monitoring.

By combining IoT devices, MQTT communication, independent processing services, persistent storage, and an interactive dashboard, the platform enables centralized monitoring of multiple agricultural plots.
