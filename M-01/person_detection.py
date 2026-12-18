"""YOLO person-only detection with a stable bounding-box interface."""
import numpy as np


class PersonDetector:
    def __init__(self, model_path="yolo26n.pt", confidence=0.35,
                 device="cpu", imgsz=640):
        if not 0 <= confidence <= 1 or imgsz <= 0:
            raise ValueError("Invalid confidence or image size")
        from ultralytics import YOLO
        self.model = YOLO(model_path)
        self.confidence = confidence
        self.device = device
        self.imgsz = imgsz

    def detect(self, frame: np.ndarray) -> list:
        results = self.model.predict(source=frame, conf=self.confidence,
                                     classes=[0], imgsz=self.imgsz,
                                     device=self.device, verbose=False)
        detections = []
        for box in results[0].boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            if x2 <= x1 or y2 <= y1:
                continue
            detections.append({
                "bbox": (x1, y1, x2 - x1, y2 - y1),
                "score": float(box.conf.item()),
                "class_name": "person",
            })
        return detections

