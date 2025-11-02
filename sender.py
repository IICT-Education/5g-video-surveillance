import argparse
import cv2
from datetime import datetime, UTC
import time
import sys
import zmq


def main():
    parser = argparse.ArgumentParser(description="ZeroMQ video frame sender")

    parser.add_argument("--source", default="sample.mp4", help="Video file path (default=sample.mp4)")
    parser.add_argument("--ip", default="0.0.0.0", help="IP address to bind (default=0.0.0.0)")
    parser.add_argument("--port", default="5560", help="Port to bind (default=5560)")
    parser.add_argument("--fps", type=float, default=20.0, help="Target frames per second (default 20)")
    parser.add_argument("--quality", type=int, default=80, help="JPEG quality 0-100 (default 80)")
    parser.add_argument("--verbose", action="store_true", help="Enable debug output")

    args = parser.parse_args()
    src = args.source

    # Construct address dynamically
    addr = f"tcp://{args.ip}:{args.port}"

    # TASK 1: Open video source and verify if it’s accessible
    cap = None

    # TASK 2: Initialize ZeroMQ context and bind PUSH socket
    context = zmq.Context()
    socket = None

    frame_id = 0
    frame_interval = 1.0 / args.fps
    encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), args.quality]

    try:
        while True:
            t0 = time.time()
            ret, frame = cap.read()
            if not ret:
                print("[INFO] End of video reached. Stopping stream.")
                socket.send_multipart([b"END", b"0", b""])
                break

            # TASK 3: Encode frame as JPEG and prepare data for transmission
            result, encimg = None, None

            if not result:
                print("[WARN] Failed to encode frame", file=sys.stderr)
                continue
            jpg_bytes = encimg.tobytes()

            # TASK 4: Generate a timestamp and send frame data via ZeroMQ
            timestamp = None
            

            if args.verbose and frame_id % 25 == 0:
                print(f"[DEBUG] Sent frame {frame_id} ({len(jpg_bytes)/1024:.1f} KB) at {timestamp}")

            frame_id += 1

            elapsed = time.time() - t0
            sleep = frame_interval - elapsed
            time.sleep(max(0, frame_interval - elapsed))

    except KeyboardInterrupt:
        print("\n[INFO] Interrupted by user")
    finally:
        cap.release()
        socket.close()
        context.term()
        print("[INFO] Sender exited cleanly")

if __name__ == "__main__":
    main()
