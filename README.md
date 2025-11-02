# Project: 5G Video Surveillance System

## Sprint 3 — Performance Logging and Telemetry Visualization

You’re part of a team developing a 5G-based monitoring system for port infrastructure and drone inspections.
In this sprint, the goal is to extend the prototype with **performance logging and telemetry visualization**, allowing you to observe how video transmission behaves under different 5G network conditions.  
You will measure latency, frame rate, and transmission stability using logs and visualize the results in Grafana through an InfluxDB database. 

## Prerequisites

Before starting this sprint, ensure that:

- **Sprint 1 and Sprint 2** are completed and the end-to-end video stream over 5G is working.
- **InfluxDB** and **Grafana** are installed (either on the host or in Docker containers).  
  → [InfluxDB Installation Guide](https://docs.influxdata.com/influxdb/latest/install/)  
  → [Grafana Installation Guide](https://grafana.com/docs/grafana/latest/setup-grafana/)

> 💡 *If you are using the provided virtual machine*, InfluxDB and Grafana are already included and preconfigured.


---

## Main Tasks

### 1. Log Performance Metrics

- Extend the **receiver** to record:
  - Frame ID and timestamps (sent and received)
  - Calculated latency (difference between timestamps)
  - Frame drop count
- Save these measurements to a local CSV file or directly to an **InfluxDB bucket**.

### 2. Integrate InfluxDB

- Configure InfluxDB for time-series telemetry storage.  
- Use the Python `influxdb-client` library to write metrics directly from the receiver and the sender:
  - Measurement: `video_metrics`
  - Fields: , `frame-id`, `frame_size_bytes`, `latency_ms`, `frame_drops`
  - Tags: `source`, `network_profile`
- Verify data points are written successfully using the InfluxDB UI or API.

### 3. Visualize in Grafana

- Connect Grafana to the InfluxDB data source.
- Create a **Dashboard** to monitor:
  - Average latency over time  
  - Frame rate stability  
  - Number of dropped frames  
- Add thresholds or color indicators for real-time performance alerts.

---

## Expected Outcome

- A working **telemetry pipeline** that logs and visualizes network performance.  
- A Grafana dashboard displaying latency and FPS metrics in near real time.  
- CSV or database logs demonstrating the difference between normal and impaired 5G network conditions.  

---

## Tips & Validation

- Use `tc netem` to simulate delay or packet loss on the `uesimtun0` interface and observe changes in Grafana.  
- Compare latency results from Sprint 1 (local) and Sprint 2 (5G) to quantify the added delay.  
- Export screenshots of the Grafana dashboard.  
- Review logs to ensure time synchronization between sender and receiver — using UTC timestamps avoids calculation errors.


## Authors and Acknowledgment
IICT - International IoT Communication Technologies GmbH

## License
Please see the LICENSE file for more details.
