import argparse
from pathlib import Path

from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=str, required=True, help="Path to an image file")
    parser.add_argument("--model", type=str, default="yolov8n.pt")
    parser.add_argument("--conf", type=float, default=0.4)
    args = parser.parse_args()

    model = YOLO(args.model)
    results = model.predict(args.source, conf=args.conf, verbose=False)

    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / f"detected_{Path(args.source).name}"

    annotated = results[0].plot()
    import cv2
    cv2.imwrite(str(out_path), annotated)

    print(f"[INFO] Detections: {len(results[0].boxes)}")
    for box in results[0].boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        label = model.names[cls_id]
        print(f"  - {label}: {conf:.2f}")
    print(f"[INFO] Saved annotated image to: {out_path}")


if __name__ == "__main__":
    main()
