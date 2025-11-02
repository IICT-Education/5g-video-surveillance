import argparse
import cv2
import numpy as np
import zmq

def main():
    parser = argparse.ArgumentParser(description="ZeroMQ video frame receiver")
    parser.add_argument("--ip", default="127.0.0.1", help="Sender IP address (default=127.0.0.1)")
    parser.add_argument("--port", default="5560", help="Sender port (default=5560)")
    parser.add_argument("--verbose", action="store_true", help="Print debug info")
    args = parser.parse_args()

    # Construct address dynamically 
    addr = f"tcp://{args.ip}:{args.port}"

    # TASK 1: Initialize ZeroMQ context and connect to sender socket
    context = zmq.Context()
    socket = None
    print(f"[INFO] Receiver connected to {addr}")

    try:
        while True:
            
            # TASK 2: Receive multipart message (frame_id, timestamp, frame data)
            frame_id, timestamp, jpg_bytes = None, None, None

            # TASK 3: Check for termination signal from sender
            

            # TASK 4: Decode received JPEG bytes into a video frame
            frame = None

            if frame is None:
                print("[WARN] Failed to decode frame")
                continue

            # TASK 5: Display the received frame in a window


            if args.verbose and int(frame_id) % 25 == 0:
                print(f"[INFO] Received frame {frame_id.decode()} at {timestamp.decode()}")
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("[INFO] Receiver stopped by user")
                break

    except KeyboardInterrupt:
        print("\n[INFO] Interrupted by user")

    finally:
        # TASK 6: Release all resources and terminate context properly

        
        print("[INFO] Receiver exited cleanly")

if __name__ == "__main__":
    main()

