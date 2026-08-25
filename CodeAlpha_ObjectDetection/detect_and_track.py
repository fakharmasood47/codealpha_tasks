import argparse
import time
from pathlib import Path

import cv2
from ultralytics import YOLO


def parse_args():
    parser = argparse.ArgumentParser(description="Real-time object detection & tracking (YOLOv8 + OpenCV)")
    parser.add_argument("--source", type=str, default="0",
                         help="Video source: webcam index (e.g. 0) or path to a video file")
    parser.add_argument("--model", type=str, default="yolov8n.pt",
                         help="YOLOv8 model weights (auto-downloaded if not present)")
    parser.add_argument("--conf", type=float, default=0.4,
                         help="Confidence threshold for detections")
    parser.add_argument("--classes", type=int, nargs="*", default=None,
                         help="Optional list of COCO class IDs to restrict detection to")
    parser.add_argument("--tracker", type=str, default="bytetrack.yaml",
                         choices=["bytetrack.yaml", "botsort.yaml"],
                         help="Tracking algorithm config (ByteTrack or BoT-SORT, both SORT-family trackers)")
    parser.add_argument("--save", action="store_true",
                         help="Save annotated output video to outputs/tracked_output.mp4")
    parser.add_argument("--no-display", action="store_true",
                         help="Run headless (no live preview window) — useful on servers")
    return parser.parse_args()


def main():
    args = parse_args()

    # Webcam index vs. file path
    source = int(args.source) if args.source.isdigit() else args.source

    print(f"[INFO] Loading model: {args.model}")
    model = YOLO(args.model)

    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open video source: {source}")

    fps_in = cap.get(cv2.CAP_PROP_FPS) or 30
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    writer = None
    if args.save:
        out_dir = Path("outputs")
        out_dir.mkdir(exist_ok=True)
        out_path = out_dir / "tracked_output.mp4"
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        writer = cv2.VideoWriter(str(out_path), fourcc, fps_in, (width, height))
        print(f"[INFO] Saving annotated video to: {out_path}")

    print("[INFO] Starting stream. Press 'q' in the video window to quit.")
    prev_time = time.time()
    frame_count = 0

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                print("[INFO] End of stream / camera read failed.")
                break

            # Run detection + tracking on this frame.
            # `persist=True` keeps track IDs consistent across frames.
            results = model.track(
                frame,
                persist=True,
                conf=args.conf,
                classes=args.classes,
                tracker=args.tracker,
                verbose=False,
            )

            annotated = results[0].plot()  # draws boxes, labels, and track IDs

            frame_count += 1
            now = time.time()
            fps = 1.0 / (now - prev_time) if now != prev_time else 0.0
            prev_time = now
            cv2.putText(annotated, f"FPS: {fps:.1f}", (12, 28),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

            if writer is not None:
                writer.write(annotated)

            if not args.no_display:
                cv2.imshow("CodeAlpha - Object Detection & Tracking (YOLOv8 + ByteTrack)", annotated)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    print("[INFO] Quit key pressed.")
                    break

    finally:
        cap.release()
        if writer is not None:
            writer.release()
        cv2.destroyAllWindows()
        print(f"[INFO] Processed {frame_count} frames. Done.")


if __name__ == "__main__":
    main()
