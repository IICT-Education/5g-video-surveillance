"""
5G Video Streaming Receiver
---------------------------
Receives video frames over ZeroMQ, decodes them, and logs telemetry (latency, frame loss)
to InfluxDB. Designed for educational use within the 5G Video Surveillance System lab.
"""


import argparse
import cv2
from datetime import datetime, UTC
import logging
import numpy as np
import zmq
from telemetry_utils import init_influx, write_point


logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S"
)
logger = logging.getLogger("receiver")

def receive_frames(ip: str, port: str, verbose: bool = False):
    """Main receive loop."""
    addr = f"tcp://{ip}:{port}"
    context = zmq.Context()
    socket = context.socket(zmq.PULL)
    socket.connect(addr)
    logger.info("Receiver connected to %s", addr)

    write_api = init_influx()
    last_frame_id = -1
    frame_loss_count = 0

    try:
        while True:
            frame_id, timestamp, jpg_bytes = socket.recv_multipart()

            if frame_id == b"END":
                logger.info("End of stream received.")
                break

            fid = int(frame_id.decode())

            # TASK: 4. calculate the latency as the difference of the sent timestamp and the current time  
            latency_ms = 0

            # TASK: 5. Detect frame loss and increase the frame_loss_count  


            # Decode video frame
            frame = cv2.imdecode(np.frombuffer(jpg_bytes, np.uint8), cv2.IMREAD_COLOR)
            if frame is None:
                logger.warning("Failed to decode frame")
                continue

            # Display video (throttled)
            if fid % 2 == 0:
                cv2.imshow("Received Video", cv2.resize(frame, (640, 360)))

            # TASK: 6. Use the function write_point to add the the Frame-ID, the latency and the frame-loss count. Use tags to set the role  
            

            if verbose and fid % 25 == 0:
                logger.info("Frame %d | Latency: %.2f ms | Losses: %d", fid, latency_ms, frame_loss_count)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                logger.info("Receiver stopped by user")
                break

    except KeyboardInterrupt:
        logger.info("Interrupted by user")
    finally:
        cv2.destroyAllWindows()
        socket.close()
        context.term()
        logger.info("Receiver exited cleanly")

def main():
    parser = argparse.ArgumentParser(description="ZeroMQ video frame receiver")
    parser.add_argument("--ip", default="127.0.0.1", help="Sender IP address (default=127.0.0.1)")
    parser.add_argument("--port", default="5560", help="Sender port (default=5560)")
    parser.add_argument("--verbose", action="store_true", help="Print debug info")
    args = parser.parse_args()

    receive_frames(args.ip, args.port, args.verbose)

if __name__ == "__main__":
    main()

