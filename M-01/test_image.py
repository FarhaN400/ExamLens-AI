"""Manual static-image detection experiment; not an automated test."""
import argparse
import time
from pathlib import Path
import cv2
from image_processing import read_image, draw_bounding_box
from main import add_detector_args, make_detector


def run(args):
    if Path(args.source).resolve() == Path(args.output).resolve():
        raise ValueError("Input and output must be different files")
    image = read_image(args.source)
    detector = make_detector(args)
    start = time.perf_counter()
    detections = detector.detect(image)
    elapsed = time.perf_counter() - start
    for detection in detections:
        draw_bounding_box(image, detection["bbox"], f"Person {detection['score']:.2f}")
        print(detection)
    print("Total people detected:", len(detections))
    print(f"First-call detection time: {elapsed * 1000:.2f} ms")
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(args.output, image):
        raise RuntimeError(f"Cannot save image: {args.output}")
    print("Output saved:", args.output)
    if not args.no_display:
        try:
            cv2.imshow("ExamLens AI - Image Test", image)
            cv2.waitKey(0)
        finally:
            cv2.destroyAllWindows()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="data/images/classroom.jpg")
    parser.add_argument("--output", default="outputs/detected_image.jpg")
    parser.add_argument("--no-display", action="store_true")
    add_detector_args(parser)
    run(parser.parse_args())
