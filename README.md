<div align="center">

# 👁️ ExamLens AI

**Computer vision for human review of exam-room footage**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![YOLO](https://img.shields.io/badge/YOLO26-111827)
![Milestone](https://img.shields.io/badge/Module_01-functional-14804A)

[Quick start](#quick-start) · [Module 01 guide](M-01/README.md) · [Roadmap](#roadmap) · [Evaluation](#evaluation)

</div>

ExamLens AI is a computer vision project by [Farhan Akhtar](https://github.com/FarhaN400). Its long-term goal is to help authorized reviewers find moments in exam footage that deserve a closer look.

**Today, ExamLens detects people.** Give it a classroom image, recorded video or webcam stream. It draws a box around each detected person, labels the confidence score and reports a count for each frame. The recorded-video pipeline also displays progress and saves an annotated MP4.

> A detection count includes anyone in view, including invigilators. It cannot establish attendance, identity or misconduct.

## What we learned from the first video

The same classroom scene was processed at two output sizes on an Apple Silicon Mac. Both files reached the same final timestamp, and the developer confirmed that processing stopped automatically.

| TV01 output | Dimensions | Frames | Playback rate | Duration |
|---|---:|---:|---:|---:|
| Original resolution | 3840 × 2160 | 467 | 24 fps | 19.46 s |
| Resized | 1920 × 1080 | 467 | 24 fps | 19.46 s |

The 1080p labels were easier to read at the same display size. Around 10 seconds, a box appeared around a foreground hand even though the person already had a box. This is a useful test case for duplicate detections. Playback rate alone says nothing about inference speed.

## Quick start

Run these commands in a macOS or Linux terminal. Use a Python environment compatible with PyTorch and Ultralytics.

```bash
git clone https://github.com/FarhaN400/ExamLens-AI.git
cd ExamLens-AI
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p data/videos
```

Place a permitted clip at `data/videos/TV01.mp4` or change the source path. The first run may download the pretrained weights.

```bash
python -u M-01/main.py --source data/videos/TV01.mp4 --output outputs/preview.mp4 --max-frames 30 --no-display
```

Open `outputs/preview.mp4` to review the first 30 frames. Choose a fresh output name for each run. Remove `--max-frames 30` to process the entire file.

**Using an M2 Mac?** See the [1080p configuration, webcam controls and troubleshooting guide](M-01/README.md).

## How it works

```mermaid
flowchart TD
    A[Recorded video or webcam] --> B[OpenCV reads one frame]
    B --> C[Optional resize]
    C --> D[YOLO person detection]
    D --> E[Draw boxes, scores, count and time]
    E --> F[Write MP4]
    E --> G[Optional live preview]
```

| Where to look | What you will find |
|---|---|
| [M-01](M-01/) | Detection pipeline, image utilities and examples |
| [Tests](M-01/tests/) | Checks for image utilities and the detector interface |
| [Dependencies](requirements.txt) | Python packages for the current module |
| [Ignore rules](.gitignore) | Local footage, outputs, model weights and environments |

## Roadmap

| Module | Deliverable | Status |
|---|---|---|
| [01 · Computer vision](M-01/README.md) | Image and video input, person detection, annotated output | ✅ Functional |
| 02 · Object detection and tracking | Maintain session-local track IDs and evaluate phone detection | Next |
| 03 · Activity analysis | Flag candidate events with timestamps and context | Planned |
| 04 · Backend and database | Store sessions, events and review decisions | Planned |
| 05 · Dashboard and integration | Let reviewers inspect clips and record feedback | Planned |
| 06 · Testing and deployment | Evaluate failure cases, performance and deployment options | Planned |

The current stack uses Python, OpenCV, NumPy and Ultralytics YOLO with PyTorch. ByteTrack, FastAPI, React and Docker are candidates for later modules.

## Evaluation

The first milestone covers a working pipeline. Quantitative validation is still open.

- **Detection** — Label representative frames and measure precision and recall at a stated box overlap threshold. Include occlusion, distant seats and cropped people.
- **Performance** — Record processing FPS, model, device and resolution for each run.
- **Future tracking and review** — Measure ID switches, missed events and false alerts per hour.

## Privacy and responsible use

Use synthetic or authorized recordings. Keep raw footage, annotated videos, credentials and personal data out of Git. Limit access to recordings and delete them when no longer needed. Future alerts must receive human review before any consequential decision.
