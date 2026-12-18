"""Frame-by-frame video ingestion and output."""
import math
import time
from pathlib import Path
import cv2


class VideoProcessor:
    def __init__(self, source):
        self.source = source
        self.cap = cv2.VideoCapture(source)
        if not self.cap.isOpened():
            self.cap.release()
            raise RuntimeError(f"Cannot open video source: {source}")
        fps = self.cap.get(cv2.CAP_PROP_FPS)
        self.fps = fps if math.isfinite(fps) and fps > 0 else None
        self.frame_index = 0
        self.start_time = time.monotonic()

    def get_metadata(self):
        return {
            "fps": self.fps,
            "width": int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
            "height": int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
            "frame_count": int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT)),
        }

    def read_frames(self):
        while True:
            ok, frame = self.cap.read()
            if not ok:
                break
            index = self.frame_index
            self.frame_index += 1
            if isinstance(self.source, int):
                timestamp = time.monotonic() - self.start_time
            elif self.fps:
                timestamp = index / self.fps  # constant-frame-rate approximation
            else:
                timestamp = None
            yield index, timestamp, frame

    def release(self):
        self.cap.release()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.release()


def create_video_writer(output_path, fps, width, height):
    if not math.isfinite(fps) or fps <= 0 or width <= 0 or height <= 0:
        raise ValueError("Invalid video output properties")
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    writer = cv2.VideoWriter(str(output_path), cv2.VideoWriter_fourcc(*"mp4v"),
                            fps, (width, height))
    if not writer.isOpened():
        writer.release()
        raise RuntimeError(f"Cannot create video writer: {output_path}")
    return writer

