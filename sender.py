"""5G Video Streaming Sender

This script streams encoded video frames over a ZeroMQ PUSH socket and logs
telemetry data (frame size, transmission timestamps, etc.) to InfluxDB.

It forms part of the 5G Video Surveillance System used in educational labs
to demonstrate low-latency streaming and network telemetry collection
through a simulated 5G core (Open5GS + UERANSIM).

Typical Usage:
    python3 sender.py --source sample.mp4 --ip 10.45.0.1 --port 5560 --fps 20
"""

import argparse
import cv2
from datetime import datetime, UTC
import logging
import time
import sys
import zmq
from telemetry_utils import init_influx, write_point


logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S"
)
logger = logging.getLogger("sender")


def main():
    parser = argparse.ArgumentParser(description="ZeroMQ video frame sender")

    parser.add_argument("--source", default="sample.mp4", help="Video file path (default=sample.mp4)")
    parser.add_argument("--ip", default="0.0.0.0", help="IP address to bind (default=0.0.0.0)")
    parser.add_argument("--port", default="5560", help="Port to bind (default=5560)")
    parser.add_argument("--fps", type=float, default=20.0, help="Target frames per second (default 20)")
    parser.add_argument("--quality", type=int, default=80, help="JPEG quality 0-100 (default 80)")
    parser.add_argument("--verbose", action="store_true", help="Enable debug output")

    args = parser.parse_args()
    if args.verbose:
        logger.setLevel(logging.DEBUG)

    # Construct address dynamically
    addr = f"tcp://{args.ip}:{args.port}"

    cap = cv2.VideoCapture(args.source)
    if not cap.isOpened():
        logger.error("Cannot open source: %s", args.source)
        sys.exit(1)

    context = zmq.Context()
    socket = context.socket(zmq.PUSH)
    socket.setsockopt(zmq.SNDHWM, 10)  # prevent blocking on slow receivers
    socket.bind(addr)
    logger.info(f"Sender bound to {addr}")

    # Telemetry setup
    write_api = init_influx()

    frame_id = 0
    frame_interval = 1.0 / args.fps
    encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), args.quality]

    try:
        while True:
            t0 = time.time()
            ret, frame = cap.read()
            if not ret:
                logger.info("End of video reached. Stopping stream.")
                socket.send_multipart([b"END", b"0", b""])
                break

            success, encimg = cv2.imencode('.jpg', frame, encode_param)
            if not success:
                logger.warning("Failed to encode frame")
                continue
            jpg_bytes = encimg.tobytes()

            timestamp = datetime.now(UTC).isoformat(timespec='microseconds')
            socket.send_multipart([str(frame_id).encode(), timestamp.encode(), jpg_bytes])

            frame_size = len(jpg_bytes)

            # TASK: 3. Use the function write_point to add the the Frame-ID and the Number of Bytes. Use tags to set the role  
           

            if frame_id % 25 == 0:
                logger.debug("Sent frame %d (%d bytes)", frame_id, frame_size)

            frame_id += 1

            elapsed = time.time() - t0
            time.sleep(max(0, frame_interval - elapsed))

    except KeyboardInterrupt:
        logger.info("Interrupted by user")
    finally:
        cap.release()
        socket.close()
        context.term()
        logger.info("Sender exited cleanly")

if __name__ == "__main__":
    main()

