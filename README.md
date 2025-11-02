# Project: 5G Video Surveillance System

## Problem Statement
You’re part of a team developing a 5G-based monitoring system for port infrastructure and drone inspections.
Before testing 5G performance, you first need a working video pipeline that can reliably send and display camera frames in real time.
This sprint focuses on building that foundation — creating a local sender–receiver setup using ZeroMQ to stream video frames, measure latency, and confirm that the basic communication layer works end-to-end.

## Prerequisites
To run this lab locally, you need:
- **Python 3.10+** – for running the sensor simulation and subscriber scripts  
  → [Official installation guide](https://www.python.org/downloads/)

> 💡 *Alternatively*, you can use the preconfigured **Virtual Machine** provided with the lab,  
> which already includes Python, Docker, and all required tools.  
> This option is recommended if you want a consistent environment across exercises.

## Getting Started
Create a virtual environment, activate it and install the requirements
```
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Sprint 1 - Basic Communication and Video Frame Streaming
This sprint demonstrates real-time frame streaming using ZeroMQ and verifies that sender and receiver scripts exchange data with minimal delay.

**Goal:**  
Establish the basic end-to-end communication path between a simulated video source and receiver.

**Main Tasks**
1. **Develop Sender Script**
    - Read frames from a prerecorded video file using OpenCV.
        - Video Source: Use a pre-recorded `.mp4` video as the simulated camera feed
        - e.g. [Container Crane Monitoring](https://www.pexels.com/video/containers-2231802/)
    - Encode and serialize frames (e.g., JPEG format with basic metadata).
    - Publish frames via a ZeroMQ PUSH/PULL socket

2. **Receiver**
    - Subscribe to the ZeroMQ stream.
    - Deserialize and decode incoming frames.
    - Display the video feed in real-time.

3. **Test Local Communication** 
    - Run both scripts on localhost to validate connectivity.
    - Confirm that the video stream displays smoothly on the receiver side.
    - Log basic performance data:
        - Frame count
        - Sent and received timestamps
        - Dropped or delayed frames

## Authors and Acknowledgment
IICT - International IoT Communication Technologies GmbH

## License
Please see the LICENSE file for more details.
