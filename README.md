# Project: 5G Video Surveillance System

## Sprint 2 — 5G Network Simulation and Software Integration

You’re part of a team developing a 5G-based monitoring system for port infrastructure and drone inspections.
In this sprint, you will integrate the existing video streaming prototype into a **virtual 5G network**.  
The goal is to route the same ZeroMQ video stream through a **simulated 5G core (Open5GS)** and **user equipment (UERANSIM)** environment.  

## Prerequisites

To run this lab locally, you need:

- **Python 3.10+** – for running the sensor simulation and subscriber scripts → [Official installation guide](https://www.python.org/downloads/)

- **Open5GS** - For running a 5G core network with its respective network functions (AMF, SMF, UPF, etc.) → [Open5GS Documentation](https://open5gs.org/open5gs/docs/)  

- **UERANSIM**  - mobile (UE) and radio access network (RAN) components used to complete the virtual 5G syste → [UERANSIM Documentation](https://github.com/aligungr/UERANSIM/wiki)  

- **Docker & Docker Compose** – for containerized setup of Open5GS and UERANSIM → [Docker installation guide](https://docs.docker.com/get-docker/)


> 💡 *Alternatively*, you can use the preconfigured **Virtual Machine** provided with the lab,  
> which already includes Python, Docker, and all required tools.  
> This option is recommended if you want a consistent environment across exercises.

---

## Main Tasks

### 1. Open5GS Setup and Subscriber Management
- Verify core components start without errors.
- Create a subscriber (SIM) profile with IMSI, key, and OPc.  

### 2. UE and RAN Setup
- Link UERANSIM to the Open5GS core via the appropriate interfaces.  
- Confirm UE registration and IP address assignment using logs or the Open5GS Web UI

### 3. Connect the Video Sender to the 5G Network
- Confirm the UE has a valid 5G IP address and can reach the receiver.
- Launch `sender.py` from inside the simulated UE environment.  
    - Update the sender’s connection address to use the assigned 5G IP.
- Ensure ZeroMQ traffic flows through the 5G data path (verify using `tcpdump`).  

### 4. Test End-to-End Streaming Over 5G
- Stream video frames from the sender to the receiver 
- Log transmission delay using timestamps on both ends.  
- Observe and compare latency and frame stability against Sprint 1 (local setup).

## Expected Outcome
- Functional Open5GS 5G core and UERANSIM setup.  
- Successful video frame transmission through the virtual 5G network.  
- Screenshot or log showing UE registration, IP assignment, and active video stream.

## Tips & Validation
- Use `ping` from the UE namespace to verify basic connectivity to the receiver.  
- Observe Open5GS and UERANSIM logs to confirm successful PDN session establishment.  
- Collect latency measurements for comparison with Sprint 1 to understand the impact of the 5G data path.

## Authors and Acknowledgment
IICT - International IoT Communication Technologies GmbH

## License
Please see the LICENSE file for more details.