<div align="center">

# 👁️ ExamLens AI

### Intelligent Examination Monitoring System

**Observe. Analyze. Alert.**

*Transforming ordinary CCTV footage into actionable insights for human invigilators.*

![Status](https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Computer Vision](https://img.shields.io/badge/Computer%20Vision-AI-7C3AED?style=for-the-badge)

[Overview](#-overview) • [Architecture](#-system-architecture) • [Roadmap](#-development-roadmap) • [Getting Started](#-getting-started)

</div>

---

## 🚀 Overview

Traditional examination monitoring depends heavily on human observation. Monitoring multiple CCTV feeds simultaneously can be difficult, and reviewing hours of recorded footage is time-consuming.

**ExamLens AI** is a computer vision project designed to assist invigilators by processing examination footage, detecting people and objects, analyzing activity patterns and surfacing timestamped events for human review.

The goal is not to replace invigilators or automatically determine misconduct. It is to build an efficient, explainable and privacy-conscious monitoring assistant.

> **Project status:** Module 01 core implementation is available. The developer reports successful static-image YOLO detection after tuning. Recorded-video testing, comparative benchmarks and full examination-domain evaluation are pending.

## ✨ What ExamLens aims to do

| Capability | Description | Status |
|---|---|---|
| 🎥 Video ingestion | Process recorded footage and webcam sources | Implemented; video validation pending |
| 🖼️ Frame processing | Resize, crop and preprocess video frames | Utilities implemented |
| 👤 Person detection | Locate people using pretrained YOLO | Static-image test reported |
| 🔄 Object tracking | Maintain anonymous, session-local track IDs | Planned |
| 📱 Object detection | Locate potentially relevant objects, such as phones | Planned |
| 🧠 Activity analysis | Identify candidate events for review | Planned |
| 🚨 Review alerts | Surface timestamped events with supporting context | Planned |
| 📊 Dashboard | Review footage, events and system metrics | Planned |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Recorded CCTV / Camera] --> B[Video Ingestion]
    B --> C[Frame Preprocessing]
    C --> D[Object Detection]
    D --> E[Anonymous Tracking]
    E --> F[Temporal Activity Analysis]
    F --> G[Candidate Review Events]
    G --> H[Backend API and Database]
    H --> I[Invigilator Dashboard]
    I --> J[Human Review]
```

*Target architecture — components beyond the current setup are planned.*

## 🛠️ Technology Stack

<div align="center">

![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)

**Detection and proposed future stack**

![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![YOLO](https://img.shields.io/badge/YOLO-Object%20Detection-6366F1?style=flat-square)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

</div>

| Layer | Tools |
|---|---|
| Computer vision foundation | Python, OpenCV, NumPy |
| Experimentation | Matplotlib; Jupyter planned |
| Detection and tracking | YOLO, PyTorch; ByteTrack proposed |
| Backend (proposed) | FastAPI, database to be selected |
| Frontend (proposed) | React |
| Testing and deployment | unittest; Docker proposed |

## 🗺️ Development Roadmap

**Target: 6 modules · 42 days** (estimated, subject to evaluation)

| Module | Focus | Duration | Progress |
|---|---|---:|---|
| 01 | Computer Vision | 4 days | 🟡 In progress |
| 02 | Object Detection & Tracking | 10 days | ⚪ Planned |
| 03 | Suspicious Activity Detection | 10 days | ⚪ Planned |
| 04 | Backend & Database | 6 days | ⚪ Planned |
| 05 | Dashboard & Integration | 5 days | ⚪ Planned |
| 06 | Testing & Deployment | 7 days | ⚪ Planned |

### Module 01 — Computer Vision

> Build the foundation: from raw pixels to processed video.

- [x] Study image representation, pixels, RGB/BGR and NumPy arrays
- [x] Study video frames, FPS and timestamps
- [x] Study preprocessing, ROI, HOG and SVM
- [x] Environment and directory setup
- [ ] Complete and commit practical notebooks
- [x] Implement image and video processing utilities
- [x] Introduce YOLO as the primary detector after exploring HOG + SVM
- [x] Integrate the video processing pipeline and static-image experiment
- [x] Static-image test (developer-reported)
- [ ] Validate recorded video and run full tests on macOS
- [ ] Benchmark speed and detection quality

**Deliverable:** A reusable computer vision package and annotated video output.

[Explore Module 01 implementation and test instructions →](M-01/README.md)

<details>
<summary><b>Module 02 — Object Detection & Tracking</b></summary>

- [ ] Study deep learning object detection and bounding boxes
- [ ] Evaluate a pretrained YOLO detector on consented test footage
- [ ] Detect people and relevant objects
- [ ] Integrate anonymous multi-object tracking
- [ ] Evaluate occlusion, missed detections and tracking consistency

**Deliverable:** Evaluated detection and tracking pipeline.

</details>

<details>
<summary><b>Module 03 — Suspicious Activity Detection</b></summary>

- [ ] Define observable candidate events and review criteria
- [ ] Explore pose and temporal features
- [ ] Build configurable event rules and temporal windows
- [ ] Reduce duplicate alerts and evaluate false positives
- [ ] Generate timestamped candidate events for human review

**Deliverable:** An experimental event analysis engine, not an automated cheating verdict.

</details>

<details>
<summary><b>Module 04 — Backend & Database</b></summary>

- [ ] Design FastAPI endpoints and event schemas
- [ ] Select database and implement persistence
- [ ] Manage processing sessions and event metadata
- [ ] Implement authentication, access controls and retention policies
- [ ] Test API behavior and error handling

**Deliverable:** Secure backend for processing and reviewing events.

</details>

<details>
<summary><b>Module 05 — Dashboard & Integration</b></summary>

- [ ] Build a React dashboard
- [ ] Display video and timestamped events
- [ ] Add filtering and human review controls
- [ ] Integrate frontend, backend and computer vision pipeline
- [ ] Display processing and system health metrics

**Deliverable:** Integrated invigilator review interface.

</details>

<details>
<summary><b>Module 06 — Testing & Deployment</b></summary>

- [ ] Conduct end-to-end and performance testing
- [ ] Evaluate varied lighting, camera angles and occlusion
- [ ] Measure false alerts and missed events
- [ ] Prepare reproducible deployment configuration
- [ ] Document limitations, safeguards and results
- [ ] Record a demonstration using consented footage

**Deliverable:** Evaluated prototype with reproducible setup and documentation.

</details>

## 📂 Project Structure

Current repository layout:

```text
ExamLens-AI/
├── M-01/
│   ├── __init__.py
│   ├── image_processing.py
│   ├── video_processing.py
│   ├── person_detection.py
│   ├── main.py
│   ├── test_image.py
│   ├── tests/
│   └── README.md
├── requirements.txt
├── test.py
├── .gitignore
└── README.md
```

Future modules will be added as development progresses. Local data, output recordings, and model weights are excluded from Git.

## ⚡ Getting Started

```bash
git clone https://github.com/FarhaN400/ExamLens-AI.git
cd ExamLens-AI
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python test.py
```

### Try person detection

```bash
python M-01/test_image.py --source data/images/classroom.jpg --model yolo26s.pt --imgsz 1280 --confidence 0.20 --device mps --no-display
```

Use a synthetic or consented image. Set `--device cpu` if MPS is unavailable. First-run weights may download. This configuration is an experimental option, not a validated optimum.

```bash
python M-01/main.py --source data/videos/classroom.mp4 --no-display
python -m unittest discover -s M-01/tests -v
```

See the [Module 01 guide](M-01/README.md) for webcam usage, flags, limitations and testing details.

## 📈 Evaluation Strategy

| Metric | Purpose |
|---|---|
| Processing FPS | Measure pipeline throughput |
| Precision / Recall / IoU | Evaluate object detection |
| ID switches | Evaluate tracking consistency |
| False alerts per hour | Measure review burden |
| Event recall | Evaluate missed candidate events |
| End-to-end latency | Measure responsiveness |

Results will be published after experiments. No accuracy or real-time performance claims are made yet.

## 🔐 Responsible AI & Privacy

- Use synthetic or consented recordings during development.
- Do not commit raw examination footage, credentials or personal data.
- Use anonymous session-local tracking rather than biometric identification.
- Treat alerts as review candidates, never proof of cheating.
- Evaluate false positives across different camera angles, lighting and accessibility needs.
- Require authorized human review before any consequential decision.

## 👨‍💻 Developer

**Farhan Akhtar**

[GitHub](https://github.com/FarhaN400)

Built as a hands-on exploration of computer vision, machine learning and end-to-end AI engineering.

---

<div align="center">

**ExamLens AI** — Building intelligent tools for responsible examination monitoring.

⭐ Star the repository if you find the project interesting.

</div>
