# CodeAlpha_ObjectDetection

**Task 4 — Object Detection and Tracking**
AI Internship, CodeAlpha

## What it does

Real-time object detection and multi-object tracking on a webcam feed or
video file, using a pre-trained **YOLOv8** model for detection and
**ByteTrack** (a SORT-family tracking algorithm) for assigning a
persistent ID to each object as it moves across frames.

## Features (mapped to task requirements)

- ✅ Real-time video input from a webcam **or** a video file (OpenCV)
- ✅ Pre-trained detection model (**YOLOv8**, via `ultralytics`) — no
  training required, works out of the box
- ✅ Every frame is processed: objects detected, bounding boxes drawn
- ✅ Object tracking with **ByteTrack** (SORT-family algorithm), so each
  object keeps a consistent ID across frames — swap in **BoT-SORT** with
  one flag if you prefer
- ✅ Live display with class labels, confidence scores, and tracking IDs
- ✅ **Bonus:** FPS counter, optional output-video saving, class filtering

## Project structure

```
CodeAlpha_ObjectDetection/
├── detect_and_track.py   # Main script: real-time detection + tracking
├── detect_image.py       # Helper: quick test on a single image (no camera needed)
├── sample_data/
│   ├── sample_street.jpg           # Example input image
│   └── sample_output_detected.jpg  # What detection output looks like
├── requirements.txt
└── README.md
```

## How to run it

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

The YOLOv8n weights (~6 MB) download automatically the first time you run
either script.

### 2. Sanity check on a single image (no webcam needed)

```bash
python detect_image.py --source sample_data/sample_street.jpg
```

This confirms the model and OpenCV are working. Output is saved to
`outputs/detected_sample_street.jpg`. Example result:

| Input | Detected |
|---|---|
| `sample_data/sample_street.jpg` | `sample_data/sample_output_detected.jpg` |

The sample was run through the model already — it correctly identified a
bus and three pedestrians with 83–87% confidence.

### 3. Real-time detection + tracking

**From your webcam:**
```bash
python detect_and_track.py --source 0
```

**From a video file:**
```bash
python detect_and_track.py --source path/to/video.mp4 --save
```

Press **`q`** in the video window to stop.

### Useful flags

| Flag | Purpose |
|---|---|
| `--source 0` | Webcam index, or a path to a video file |
| `--model yolov8n.pt` | Swap for `yolov8s.pt` / `yolov8m.pt` for higher accuracy (slower) |
| `--conf 0.4` | Confidence threshold for a detection to count |
| `--classes 0 2` | Restrict to specific COCO class IDs (e.g. `0`=person, `2`=car) |
| `--tracker botsort.yaml` | Use BoT-SORT instead of the default ByteTrack |
| `--save` | Save the annotated video to `outputs/tracked_output.mp4` |
| `--no-display` | Run headless (no popup window), e.g. on a server |

## How it works

1. **Capture** — OpenCV (`cv2.VideoCapture`) reads frames from the webcam
   or video file, one at a time.
2. **Detect** — each frame is passed to YOLOv8 (pre-trained on the COCO
   dataset, 80 object classes), which returns bounding boxes, class
   labels, and confidence scores.
3. **Track** — `model.track(..., persist=True)` runs the detections
   through ByteTrack, which links detections across frames into
   consistent tracks and assigns each one a stable ID (so "person #3" stays
   "person #3" as they move, rather than being treated as a new object
   every frame).
4. **Display** — `results.plot()` draws the boxes, labels, confidence, and
   track IDs onto the frame, which OpenCV shows in a live window (and
   optionally writes to an output video file).

## Notes

- This needs a real camera or video file to run — it can't be demoed in a
  sandboxed/headless environment without one, which is why
  `detect_image.py` is included for a quick, camera-free sanity check.
- First run downloads `yolov8n.pt` (~6 MB) from Ultralytics' GitHub
  releases — an internet connection is needed once.

## Demo script (for your LinkedIn video)

1. Run `python detect_and_track.py --source 0` to open your webcam feed.
2. Walk into frame, pick up an object (phone, cup, book) — show the live
   bounding box, class label, and confidence score.
3. Move around and show the tracking ID staying the same as you move.
4. Optionally re-run with `--classes 0` to show it only tracking people, or
   `--save` to show the exported video file afterward.
