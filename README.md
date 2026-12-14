<div align="center">

# 👁️ ExamLens AI
### Intelligent CCTV-Based Examination Monitoring

**Observe · Analyze · Alert · Human Review**

*Turning examination footage into structured, reviewable events — without treating AI predictions as proof of misconduct.*

[![Status](https://img.shields.io/badge/Status-Research%20%26%20Development-f59e0b?style=for-the-badge)](https://github.com/FarhaN400/ExamLens-AI)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Ultralytics](https://img.shields.io/badge/Ultralytics-YOLO-111F68?style=for-the-badge)

[**Why ExamLens?**](#-why-examlens) · [**What exists today**](#-current-progress) · [**Architecture**](#-planned-architecture) · [**Roadmap**](#-development-roadmap) · [**Get started**](#-getting-started)

</div>

---

## 🎯 Why ExamLens?

Invigilators must monitor many students, sometimes across multiple camera feeds. Reviewing long recordings and locating relevant moments is difficult.

**ExamLens AI** is an engineering project exploring how computer vision can support exam supervision. The envisioned system processes footage, detects people and relevant objects, follows anonymous tracks, and generates **timestamped candidate events** for authorized human review.

> [!IMPORTANT]
> **ExamLens is an assistive monitoring prototype — not an automated cheating judge.** A movement, gaze direction, person detection, or model alert is never sufficient evidence of misconduct.

## ✨ Project Vision

| Capability | Goal | Status |
|:--|:--|:--|
| 🎬 Video processing | Read camera feeds, extract frames, preprocess footage | 🟡 Module 01 scaffolding |
| 🔎 Detection | Locate people and relevant objects in frames | 🧪 YOLO image experiments |
| 🔁 Tracking | Assign anonymous, session-scoped track IDs | ⚪ Planned |
| 🧠 Temporal analysis | Review sequences of observable behaviors, not isolated poses | ⚪ Planned |
| 🚨 Candidate events | Timestamp potentially relevant segments with context | ⚪ Planned |
| 🖥️ Dashboard | Let invigilators review, dismiss, and annotate events | ⚪ Planned |
| 📊 Evaluation | Measure missed events, false alerts, latency, and robustness | 🧪 Initial YOLO benchmark logs |

**Legend:** 🧪 Experimental · 🟡 In progress · ⚪ Planned. None of the planned capabilities are presented as finished or validated.

## 🧩 Current Progress

The repository currently contains:

- **[M-01/](M-01)** — the Module 01 package structure, with placeholder files for image processing, video processing, person detection, and the main entry point. These files are not a working processing pipeline yet.
- **[ultralytic/](ultralytic)** — preliminary Ultralytics YOLO image-inference scripts, sample annotated images, model artifacts, and experiment logs.
- **[requirements.txt](requirements.txt)** — a pinned dependency snapshot including OpenCV, NumPy, Matplotlib, PyTorch, and Ultralytics.
- **[test.py](test.py)** — a simple hello-world placeholder, **not** an automated test suite.

The image basics exercises have been explored locally; their completed notebook or implementation has **not** been established from the repository contents.

### 🖼️ Detection Experiment Preview

<div align="center">
  <img src="ultralytic/bus_annotated.jpg" alt="Sample image annotated during a YOLO object detection experiment" width="72%"/>
  <p><sub>Experimental detection output on a sample image — not examination footage or cheating detection.</sub></p>
</div>

### ⚡ Recorded Export Benchmark Experiment

The committed [benchmark log](ultralytic/benchmarks.log) records the following **YOLO26 ONNX** runs on `coco8.yaml` with image size 640:

| Model | Logged inference time | Logged throughput | Logged mAP50–95 (boxes) |
|:--|--:|--:|--:|
| YOLO26n (ONNX) | 31.18 ms/image | 32.07 FPS | 0.6693 |
| YOLO26s (ONNX) | 80.01 ms/image | 12.50 FPS | 0.6654 |

These are **experiment-log values**, not independently reproduced results here and **not** claims of real-time CCTV throughput, exam-domain accuracy, or a comprehensive validation dataset.

## 🏗️ Planned Architecture

```mermaid
flowchart TD
    A["CCTV / Recorded Footage"] --> B["Video Ingestion"]
    B --> C["Frame Processing & ROI"]
    C --> D["Object Detection"]
    D --> E["Anonymous Multi-Object Tracking"]
    E --> F["Temporal Activity Analysis"]
    F --> G["Timestamped Candidate Events"]
    G --> H["Backend API + Database"]
    H --> I["Review Dashboard"]
    I --> J["Authorized Human Assessment"]
    J --> K["Review Outcome / Feedback"]
    K -. "Evaluation and rule refinement" .-> F
```

**Architecture status:** This is the target system design, not an end-to-end implementation that exists today.

## 🗺️ Development Roadmap

**Plan: 6 modules · ~42 working days** (indicative, subject to experiments).

| Module | Scope | Estimated time | Status |
|:--|:--|--:|:--|
| **01** | Computer Vision Foundations | 4 days | 🟡 In progress |
| **02** | Object Detection & Tracking | 10 days | 🧪 YOLO exploration started |
| **03** | Suspicious Activity Candidate Detection | 10 days | ⚪ Planned |
| **04** | Backend & Database | 6 days | ⚪ Planned |
| **05** | Dashboard & Integration | 5 days | ⚪ Planned |
| **06** | Testing & Deployment | 7 days | ⚪ Planned |

<details open>
<summary><b>01 · Computer Vision Foundations</b></summary>

**Goal:** Build reliable video/image utilities and a transparent baseline detector.

- [x] Explore the fundamental image concepts and basic drawing exercises locally (developer-reported)
- [x] Set up initial repository structure and dependencies
- [ ] Commit image-processing experiments / notebook
- [ ] Implement resizing, RGB/BGR conversion, grayscale, cropping, and ROI functions
- [ ] Implement video capture, frames, FPS, timestamps, and video output
- [ ] Build a classical HOG + SVM pedestrian-detection baseline
- [ ] Integrate `M-01/main.py` into a working video-processing demo
- [ ] Add unit and integration tests and measured performance results

**Deliverable:** Reusable processing utilities, annotated video output, and baseline evaluation.  
**Current directory:** [`M-01/`](M-01)

</details>

<details>
<summary><b>02 · Object Detection & Tracking</b></summary>

- [x] Explore YOLO image inference on sample images
- [x] Record early ONNX model benchmark logs
- [ ] Integrate object detection with recorded CCTV-style footage
- [ ] Evaluate seated-person, phone, and partial-occlusion cases
- [ ] Integrate anonymous multi-object tracking (ByteTrack or equivalent)
- [ ] Measure precision, recall, and ID consistency

**Deliverable:** Evaluated multi-object detection and tracking pipeline.

</details>

<details>
<summary><b>03 · Suspicious Activity Candidate Detection</b></summary>

- [ ] Define observable candidate events and review thresholds
- [ ] Explore pose, spatial relationships, and temporal features
- [ ] Design temporal-window rules or learned classifiers as justified by data
- [ ] Include context, confidence, timestamps, and duplicate-event suppression
- [ ] Evaluate false positives and missed events across camera viewpoints

**Deliverable:** Experimental candidate-event engine, **not an automatic verdict system**.

</details>

<details>
<summary><b>04 · Backend & Database</b></summary>

- [ ] Design event schemas and processing-session APIs
- [ ] Implement backend (FastAPI proposed)
- [ ] Select persistent storage appropriate to the workload
- [ ] Add authentication, authorization, and retention controls
- [ ] Test backend behavior and error handling

**Deliverable:** Backend service supporting authorized review workflows.

</details>

<details>
<summary><b>05 · Dashboard & Integration</b></summary>

- [ ] Build review interface (React proposed)
- [ ] Display footage, timestamped segments, and candidate events
- [ ] Add reviewer annotations, dismissals, and event filters
- [ ] Connect UI, backend, and video pipeline
- [ ] Show system health and processing metrics

**Deliverable:** Usable invigilator review prototype.

</details>

<details>
<summary><b>06 · Testing & Deployment</b></summary>

- [ ] Run end-to-end, regression, and reproducibility tests
- [ ] Measure processing latency and computational requirements
- [ ] Test varied illumination, occlusion, camera placement, and seating layouts
- [ ] Evaluate false alerts per hour and event-level recall
- [ ] Document privacy safeguards, failure cases, and deployment instructions
- [ ] Prepare a consent-based demonstration

**Deliverable:** Evaluated prototype with documented limitations and reproducible setup.

</details>

## 🛠️ Technology Stack

| Area | Current / Proposed Tools |
|:--|:--|
| Language | Python |
| Image & video | OpenCV, NumPy |
| Research & plots | Matplotlib, Jupyter (notebook workflow planned) |
| Early object detection experiments | Ultralytics YOLO, PyTorch, ONNX |
| Multi-object tracking | ByteTrack or comparable tracker — planned |
| Backend & storage | FastAPI + database to be selected — planned |
| Web dashboard | React — planned |
| Tests & deployment | Pytest / Docker — proposed |

## 📂 Repository Layout (Current)

```text
ExamLens-AI/
├── M-01/
│   ├── __init__.py
│   ├── image_processing.py     # placeholder
│   ├── video_processing.py     # placeholder
│   ├── person_detection.py     # placeholder
│   ├── main.py                 # placeholder
│   └── README.md               # placeholder
├── ultralytic/
│   ├── predict.py              # image inference experiment
│   ├── predict1.py             # multi-image inference experiment
│   ├── benchmarks.log          # recorded ONNX benchmark output
│   ├── bus.jpg
│   ├── bus_annotated.jpg
│   ├── bus_annotated1.jpg
│   ├── zidane.jpg
│   └── ...                     # model .pt/.onnx artifacts
├── requirements.txt
├── test.py                     # placeholder
├── .gitignore
└── README.md
```

The module-wise design will keep implementation, documentation, and eventual tests together as the repository grows. Do not interpret the placeholders as implemented features.

## ⚡ Getting Started

### 1. Clone the project

```bash
git clone https://github.com/FarhaN400/ExamLens-AI.git
cd ExamLens-AI
```

### 2. Create an isolated Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

> The requirements file is an experimental pinned environment snapshot. Compatibility may depend on your Python version, platform, and available wheels. Set up a clean environment before installing.

### 3. Explore the existing YOLO examples

```bash
cd ultralytic
python predict.py
python predict1.py
```

The scripts load `yolo26n.pt`, access public sample images via the network, and assume the model file is available in the current working directory. They are **experimental examples**, not the finished CCTV application. `predict.py` also contains a coordinate-unpacking order worth correcting before using its printed box coordinates as ground truth.

### 4. Module 01 application

The `M-01/` processing files are currently placeholders. A complete app invocation will be documented once the implementation is committed and tested.

## 📈 Evaluation Plan

We will publish measured results and setup details, rather than unsupported accuracy claims.

| Metric | What it tells us |
|:--|:--|
| Detection precision / recall | How often detections are correct or missed |
| IoU / mAP | How well localized objects match annotations |
| ID switches / tracking metrics | How stable anonymous tracks are |
| Processing FPS & latency | Whether the pipeline can keep up with footage |
| False alerts per hour | Human reviewer workload |
| Event-level recall | How often relevant candidate events are surfaced |
| Robustness by setting | Performance across lighting, camera angle, and occlusion |

## 🔐 Privacy, Fairness & Responsible Use

- Use **synthetic or consented** footage for development, evaluation, and demos.
- Avoid publishing student videos, private identities, or personal information.
- Prefer **anonymous, session-local IDs** over facial recognition or biometric identity matching.
- Evaluate camera-angle bias, accessibility-related movements, false positives, and missed detections.
- Limit retention, secure access to recordings, and document audit trails.
- **Require authorized human review for consequential decisions.** The model's outputs are leads for review, not findings of cheating.

## 👨‍💻 Developer

Built and maintained by **[Farhan Akhtar](https://github.com/FarhaN400)** as a hands-on AI and computer vision engineering project.

<div align="center">

---

### 👁️ ExamLens AI
**Observe. Analyze. Alert. Review Responsibly.**

[Explore the project](https://github.com/FarhaN400/ExamLens-AI) · [View experiments](ultralytic) · [Follow Module 01](M-01)

</div>
