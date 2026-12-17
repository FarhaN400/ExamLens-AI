"""Run the Module 01 recorded-video or webcam pipeline."""
import argparse
import time
from pathlib import Path
import cv2

from image_processing import resize_frame, draw_bounding_box
from video_processing import VideoProcessor, create_video_writer
from person_detection import PersonDetector


def add_detector_args(parser):
    parser.add_argument("--model", default="yolo26n.pt")
    parser.add_argument("--confidence", type=float, default=0.35)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--device", default="cpu")


def make_detector(args):
    return PersonDetector(args.model, args.confidence, args.device, args.imgsz)


def main(source, output_path, display=True, detector=None, width=None):
    if isinstance(source, str) and Path(source).resolve() == Path(output_path).resolve():
        raise ValueError("Input and output must be different files")
    if detector is None:
        detector = PersonDetector()
    writer = None
    total_frames = 0
    start = time.perf_counter()
    try:
        with VideoProcessor(source) as video:
            print("Video metadata:", video.get_metadata())
            for index, timestamp, frame in video.read_frames():
                if width is not None:
                    frame = resize_frame(frame, width)
                detections = detector.detect(frame)
                for detection in detections:
                    draw_bounding_box(frame, detection["bbox"],
                                      f"Person {detection['score']:.2f}")
                cv2.putText(frame, f"Detections: {len(detections)}", (20, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                if timestamp is not None:
                    cv2.putText(frame, f"Time: {timestamp:.2f}s", (20, 60),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                if writer is None:
                    h, w = frame.shape[:2]
                    writer = create_video_writer(output_path, video.fps or 30.0, w, h)
                writer.write(frame)
                total_frames += 1
                if display:
                    cv2.imshow("ExamLens AI - Module 01", frame)
                    if cv2.waitKey(1) & 0xFF == ord("q"):
                        break
    finally:
        if writer is not None:
            writer.release()
        if display:
            cv2.destroyAllWindows()

    elapsed = time.perf_counter() - start
    print("Total frames:", total_frames)
    print(f"Processing time: {elapsed:.2f}s")
    print(f"Processing FPS: {total_frames / max(elapsed, 1e-9):.2f}")
    if total_frames:
        print("Output saved:", output_path)
    else:
        print("No frames processed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="0")
    parser.add_argument("--output", default="outputs/module_01.mp4")
    parser.add_argument("--width", type=int, default=None,
                        help="Optional pre-resize width (default: preserve source detail)")
    parser.add_argument("--no-display", action="store_true")
    add_detector_args(parser)
    args = parser.parse_args()
    source = int(args.source) if args.source.isdigit() else args.source
    main(source, args.output, not args.no_display, make_detector(args), args.width)
