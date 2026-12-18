"""ExamLens Module 1: annotate a video or webcam stream."""
import argparse
import time
from pathlib import Path
import cv2

from image_processing import resize_frame, draw_bounding_box
from person_detection import PersonDetector
from video_processing import VideoProcessor, create_video_writer


def log(message):
    print(message, flush=True)


def add_detector_args(parser):
    parser.add_argument("--model", default="yolo26n.pt")
    parser.add_argument("--confidence", type=float, default=0.35)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--device", default="cpu")


def make_detector(args):
    return PersonDetector(args.model, args.confidence, args.device, args.imgsz)


def main(source, output_path, display=True, detector=None, width=None,
         max_frames=None, debug=False):
    camera = isinstance(source, int)
    output = Path(output_path)
    if not camera and Path(source).resolve() == output.resolve():
        raise ValueError("Choose different input and output files")
    if output.exists():
        raise FileExistsError(f"Choose a new output filename: {output}")
    if detector is None:
        detector = PersonDetector()

    writer = None
    count = 0
    expected = 0
    started = last = time.perf_counter()
    reason = "Camera stopped" if camera else "End of stream"
    try:
        log(f"Opening {source}")
        with VideoProcessor(source) as video:
            metadata = video.get_metadata()
            log(f"Video metadata: {metadata}")
            expected = 0 if camera else max(0, metadata["frame_count"])
            target = expected
            if max_frames:
                target = min(expected or max_frames, max_frames)
            frames = iter(video.read_frames())
            log("Reading first frame...")
            while True:
                if debug:
                    log(f"Frame {count + 1}: reading")
                try:
                    _, timestamp, frame = next(frames)
                except StopIteration:
                    if not count:
                        raise RuntimeError("Could not read the first frame")
                    if count < expected:
                        reason = f"Read stopped early (metadata reports {expected} frames)"
                    break

                if width:
                    frame = resize_frame(frame, width)
                if debug or not count:
                    log(f"Frame {count + 1}: running YOLO")
                detections = detector.detect(frame)
                if debug:
                    log(f"Frame {count + 1}: drawing")
                for item in detections:
                    draw_bounding_box(frame, item["bbox"], f"Person {item['score']:.2f}")

                label = f"People: {len(detections)}"
                if timestamp is not None:
                    label += f"   Time: {timestamp:.2f}s"
                h, w = frame.shape[:2]
                cv2.rectangle(frame, (0, h - 32), (min(w, 330), h), (0, 0, 0), -1)
                cv2.putText(frame, label, (8, h - 9), cv2.FONT_HERSHEY_SIMPLEX,
                            0.6, (0, 255, 0), 2)
                if debug:
                    log(f"Frame {count + 1}: writing")
                if writer is None:
                    writer = create_video_writer(str(output), video.fps or 30.0, w, h)
                writer.write(frame)
                count += 1
                now = time.perf_counter()
                if count == 1 or now - last >= 1 or count == target:
                    fps = count / max(now - started, 1e-9)
                    progress = f"{count} frames"
                    if target:
                        eta = max(0, target - count) / fps
                        progress = f"{count}/{target} ({100*count/target:.1f}%) | ETA {eta:.1f}s"
                    log(f"{progress} | {fps:.2f} FPS | People {len(detections)}")
                    last = now
                if display:
                    cv2.imshow("ExamLens AI - Module 01", frame)
                    if cv2.waitKey(1) & 0xFF in (ord("q"), 27):
                        reason = "Stopped by user"
                        break
                if max_frames and count >= max_frames:
                    reason = "Frame limit reached"
                    break
    except KeyboardInterrupt:
        reason = "Interrupted by user"
    finally:
        if writer is not None:
            log("Finalizing video...")
            writer.release()
        if display:
            cv2.destroyAllWindows()

    elapsed = time.perf_counter() - started
    log(f"{reason} | {count} frames | {elapsed:.2f}s | {count/max(elapsed, 1e-9):.2f} FPS")
    if count:
        log(f"Output: {output.resolve()}")
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="0", help="Video path or webcam number")
    parser.add_argument("--output", default="outputs/module_01.mp4")
    parser.add_argument("--width", type=int)
    parser.add_argument("--no-display", action="store_true")
    parser.add_argument("--max-frames", type=int, help="Stop after this many frames")
    parser.add_argument("--debug", action="store_true", help="Print each processing stage")
    add_detector_args(parser)
    args = parser.parse_args()
    for value in (args.width, args.max_frames, args.imgsz):
        if value is not None and value <= 0:
            parser.error("Width, frame limit and image size must be positive")
    source = int(args.source) if args.source.isdigit() else args.source
    log(f"Loading {args.model} | device={args.device} | imgsz={args.imgsz}")
    try:
        main(source, args.output, not args.no_display, make_detector(args),
             args.width, args.max_frames, args.debug)
    except KeyboardInterrupt:
        log("Interrupted during startup or shutdown")
