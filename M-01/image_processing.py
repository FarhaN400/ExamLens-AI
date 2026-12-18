"""Reusable image and annotation helpers."""
import cv2
import numpy as np


def read_image(path: str) -> np.ndarray:
    image = cv2.imread(str(path))
    if image is None:
        raise FileNotFoundError(f"Cannot read image: {path}")
    return image


def resize_frame(frame: np.ndarray, width: int = 960) -> np.ndarray:
    if width <= 0 or frame.size == 0:
        raise ValueError("Width and frame must be valid")
    h, w = frame.shape[:2]
    height = max(1, round(h * width / w))
    return cv2.resize(frame, (width, height),
                      interpolation=cv2.INTER_AREA if width < w else cv2.INTER_LINEAR)


def convert_to_gray(frame: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


def apply_blur(frame: np.ndarray, kernel_size: int = 5) -> np.ndarray:
    if kernel_size <= 0 or kernel_size % 2 == 0:
        raise ValueError("Kernel size must be positive and odd")
    return cv2.GaussianBlur(frame, (kernel_size, kernel_size), 0)


def crop_roi(frame: np.ndarray, x: int, y: int, width: int, height: int) -> np.ndarray:
    h, w = frame.shape[:2]
    if min(x, y) < 0 or width <= 0 or height <= 0 or x + width > w or y + height > h:
        raise ValueError("Invalid ROI coordinates")
    return frame[y:y + height, x:x + width].copy()


def draw_bounding_box(frame: np.ndarray, bbox: tuple, label: str = "Person",
                      color: tuple = (0, 255, 0)) -> np.ndarray:
    x, y, w, h = map(int, bbox)
    cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
    cv2.putText(frame, label, (x, max(15, y - 10)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    return frame

