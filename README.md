# Project: 5G Video Surveillance System

## Overview

This project demonstrates the design and evaluation of a **5G-based video surveillance prototype** for industrial and port infrastructure monitoring — including drone inspections and remote observation.  
The system evolves across multiple **sprints**, each introducing new functionality such as video streaming, 5G integration, telemetry collection, and performance analysis.

---

## Problem Statement

You’re part of a development team tasked with building a **real-time 5G video streaming system** for monitoring critical port and logistics areas.  
Your goal is to implement and test a video pipeline that:
- streams live video data from drones or fixed cameras,
- transmits over a simulated 5G network using Open5GS and UERANSIM,
- collects telemetry for latency, throughput, and reliability,
- and visualizes system performance in Grafana.

The prototype validates the potential of **low-latency, high-bandwidth 5G connectivity** for scalable video surveillance and inspection use cases.

---

## Prerequisites

To run this lab locally, you need:

- **Python 3.10+** – for running the sender and receiver scripts  
  → [Official installation guide](https://www.python.org/downloads/)

- **Open5GS** – for simulating a 5G Core Network (AMF, SMF, UPF, etc.)  
  → [Open5GS Documentation](https://open5gs.org/open5gs/docs/)

- **UERANSIM** – for simulating the 5G RAN and UE components  
  → [UERANSIM Documentation](https://github.com/aligungr/UERANSIM/wiki)

- **Docker & Docker Compose** – for deploying InfluxDB and Grafana containers 
  → [Docker installation guide](https://docs.docker.com/get-docker/)

> 💡 *Alternatively*, you can use the **preconfigured Virtual Machine** provided with the lab,  
> which already includes Python, Docker, Open5GS, and UERANSIM.  
> This option is recommended for a consistent, ready-to-run environment.

---

## Getting Started

The project follows an **iterative, sprint-based approach**.  
Each sprint branch contains a progressively extended version of the system:

| Branch | Focus | Description |
|--------|--------|-------------|
| `sprint1` | Core streaming | Local video sender–receiver setup using ZeroMQ |
| `sprint2` | 5G integration | Streaming over a virtual 5G network (Open5GS + UERANSIM) |
| `sprint3` | Telemetry & analysis | InfluxDB + Grafana telemetry visualization and performance metrics |

### Clone the repository and start with Sprint 1:

```
git clone <repo-url>
cd <repo-folder>
git switch sprint1
```

Follow the README instructions in each sprint to complete the tasks and progressively build your end-to-end 5G Video Surveillance System.
