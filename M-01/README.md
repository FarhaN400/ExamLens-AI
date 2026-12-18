# Module 01 · Computer vision and person detection

[← ExamLens AI](../README.md) · **Functional milestone** · Next up: multi-person tracking

This module answers one question per frame: **Where does the detector see people?** It uses a pretrained YOLO model and keeps COCO class 0 (person). A person who leaves and returns has no persistent ID in this module.

## Run your first test

Run all commands from the **repository root**. Follow the [environment setup](../README.md#quick-start) first. Supply your own authorized files. Local data and outputs are ignored by Git.

```bash
python M-01/main.py --help
python -u M-01/main.py --source data/videos/TV01.mp4 --output outputs/M-01/check.mp4 --max-frames 30 --no-display --debug
```

The test ends at 30 frames or sooner if the clip ends. Open the output and check that the scene moves, the timestamps advance and boxes follow visible people. Each video run requires an unused output path.

## Full recording on Apple Silicon

```bash
python -u M-01/main.py \
  --source data/videos/TV01.mp4 \
  --output outputs/M-01/TV01_optimized.mp4 \
  --model yolo26s.pt \
  --confidence 0.30 \
  --imgsz 1280 \
  --width 1920 \
  --device mps \
  --no-display
```

For a 16:9 input, a width of 1920 produces 1920 × 1080 frames. The detector separately prepares its input using `--imgsz`. The writer saves annotated video without audio. For a CPU baseline, use `--device cpu --model yolo26n.pt --imgsz 640`.

## Other inputs

### Static image

```bash
python M-01/test_image.py --source data/images/classroom.jpg --output outputs/M-01/classroom.jpg --no-display
```

The image script prints the detections, total count and first-call detection time. Give it a unique output name because it can replace an existing image.

### Webcam

```bash
python M-01/main.py --source 0 --output outputs/M-01/webcam.mp4
```

Allow camera access if prompted. Press **q** or **Esc** in the preview window to stop. With `--no-display`, use **Ctrl+C** in the terminal or set a frame limit. A webcam has no natural end of file.

## Command reference

| Video option | Default | Effect |
|---|---|---|
| `--source` | `0` | Webcam index or video path |
| `--output` | `outputs/module_01.mp4` | Destination for annotated video |
| `--model` | `yolo26n.pt` | Pretrained weights or local model path |
| `--confidence` | `0.35` | Minimum accepted detection score, from 0 to 1 |
| `--imgsz` | `640` | YOLO inference size |
| `--device` | `cpu` | Inference device, e.g. `mps` on supported Macs |
| `--width` | Original | Resize before detection and writing, preserving aspect ratio |
| `--max-frames` | Unlimited | Stop after a positive number of frames |
| `--no-display` | Off | Disable preview and keep writing video |
| `--debug` | Off | Print each read, inference, drawing and writing stage |

## Reading the terminal

The first completed frame triggers a progress message. Updates follow roughly once per second as frames finish. When a frame total is known, the program estimates time remaining. A slow first prediction can delay the first update.

| Message | What it means |
|---|---|
| `End of stream` | The reader returned no more frames. Compare the final count with the source metadata. |
| `Frame limit reached` | The requested short run finished. |
| `Read stopped early` | Fewer frames were read than reported. Check the source file and its metadata. |
| `Interrupted by user` | Ctrl+C stopped the loop. The writer finalizes frames already processed. |

If progress stalls, repeat the short test with `--debug` and a fresh output name. A pause at **reading** points to the input. At **running YOLO**, compare a CPU run with the same model and image size. At **writing** or **Finalizing video**, check output permissions and free disk space.

If `--help` lacks `--debug` or `--max-frames`, verify that you are running the updated `M-01/main.py`.

## Code map

| File | Responsibility |
|---|---|
| [main.py](main.py) | CLI, frame loop, overlays, progress, stopping and cleanup |
| [video_processing.py](video_processing.py) | OpenCV capture, metadata, timestamps and MP4 writer |
| [person_detection.py](person_detection.py) | Run YOLO and return bounding boxes, scores and class names |
| [image_processing.py](image_processing.py) | Read, resize, crop, blur, convert to grayscale and draw boxes |
| [test_image.py](test_image.py) | Manual single-image experiment |
| [tests/](tests/) | Automated utility and mock detector checks |

A box uses `(x, y, width, height)` in the processed frame. File timestamps are estimated from frame index and FPS, so variable-frame-rate footage may drift.

## Verification

```bash
python -m unittest discover -s M-01/tests -v
```

The unit tests do not measure detector accuracy. The TV01 manual test produced 467 frames at 24 playback fps in both 4K and 1080p. Automatic termination was confirmed. A duplicate box near a hand around 10 seconds remains a useful regression case.

For the next comparison, hold the clip, model, device and dimensions fixed. Change only confidence, then compare false boxes and missed people on the same labeled frames. Record the terminal's processing FPS separately from playback FPS.
