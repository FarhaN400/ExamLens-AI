# Module 01 — Computer Vision Foundations

[← Project roadmap](../README.md)

**Status:** Core implementation committed; static-image detection reported working by the developer. Recorded-video, comparative performance and classroom-domain evaluation remain pending.

## What this module does

Reads images and video frames, applies optional preprocessing, runs pretrained YOLO person detection and writes annotated images or videos. It detects people, not cheating. HOG + SVM was explored as a classical baseline, but YOLO is now the primary approach because of the developer's initial qualitative experience. No quantitative accuracy claim is made.

```mermaid
flowchart LR
    A[Image or video] --> B[OpenCV input]
    B --> C[Optional resize]
    C --> D[YOLO person detection]
    D --> E[Bounding boxes]
    E --> F[Annotated output]
```

| File | Purpose |
|---|---|
| `image_processing.py` | Reading, resizing, grayscale, blur, ROI and boxes |
| `video_processing.py` | Capture, metadata, frame generator, approximate timestamps and video writer |
| `person_detection.py` | Configurable pretrained COCO YOLO detector; class 0 only |
| `main.py` | Video and webcam pipeline with CLI arguments |
| `test_image.py` | Manual experiment on a static image |
| `tests/` | Mock detector contract and image utility unit tests |

## Setup and run

From the repository root, create or activate a Python virtual environment and install requirements.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python test.py
```

Place only synthetic or consented images and footage in the ignored `data/` directory. The first YOLO run can download weights if they are not available locally.

```bash
# Static image (CPU baseline)
python M-01/test_image.py --source data/images/classroom.jpg --no-display

# Higher-resolution experimental configuration on Apple Silicon
python M-01/test_image.py --source data/images/classroom.jpg --model yolo26s.pt --confidence 0.20 --imgsz 1280 --device mps --no-display

# Webcam (requires camera permissions)
python M-01/main.py --source 0

# Recorded footage
python M-01/main.py --source data/videos/classroom.mp4 --output outputs/classroom_detected.mp4 --no-display

# Unit tests
python -m unittest discover -s M-01/tests -v
```

Use CPU if MPS is unavailable. The video pipeline preserves original input resolution unless `--width` is specified, to avoid losing small-person detail before inference. Press Q to stop the video display. Output is MP4V at reported source FPS (or 30 FPS fallback). Audio is not preserved, and timestamps are approximate for constant-frame-rate recordings; live timestamps represent elapsed processing time, not hardware capture time. Webcam output may play faster than real time if processing is slow.

## Evaluation checklist

- [x] Environment and module scaffolding
- [x] Core image and video utilities
- [x] Configurable YOLO person detector and integration
- [x] Static-image experiment (developer-reported)
- [ ] Recorded-video test on consented or synthetic examination-style footage
- [ ] Compare YOLO26n vs YOLO26s, CPU vs MPS, and optional ONNX inference
- [ ] Record ground-truth counts, precision, recall, false positives, and throughput
- [ ] Validate all tests on the target Mac
- [ ] Document final settings and measured performance

For fair comparisons keep the input and evaluation protocol fixed, warm up the model, and report both inference latency and end-to-end throughput. No exam-domain evaluation or production readiness is claimed.

## Responsible use

Do not upload identifiable student images, video, or model-generated annotations of private footage to a public repository. A detection is not evidence of misconduct; this module does not identify individuals or infer intent.
