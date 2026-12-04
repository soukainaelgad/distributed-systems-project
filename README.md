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
| Processing Service
