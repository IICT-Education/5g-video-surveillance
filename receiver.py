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

    context = zmq.Context()
    socket = context.socket(zmq.PULL)
    socket.connect(addr)
    print(f"[INFO] Receiver connected to {addr}")

    try:
        while True:
            frame_id, timestamp, jpg_bytes = socket.recv_multipart()

            if frame_id == b"END":
                print("[INFO] End of stream received. Closing receiver.")
                break

            nparr = np.frombuffer(jpg_bytes, np.uint8)
            frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            if frame is None:
                print("[WARN] Failed to decode frame")
                continue

            cv2.imshow("Received Video", frame)
            if args.verbose and int(frame_id) % 25 == 0:
                print(f"[INFO] Received frame {frame_id.decode()} at {timestamp.decode()}")
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("[INFO] Receiver stopped by user")
                break

    except KeyboardInterrupt:
        print("\n[INFO] Interrupted by user")

    finally:
        cv2.destroyAllWindows()
        socket.close()
        context.term()
        print("[INFO] Receiver exited cleanly")

if __name__ == "__main__":
    main()

