"""Test detector output contract without downloading weights."""
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from person_detection import PersonDetector


class DetectorTests(unittest.TestCase):
    def test_conversion_and_options(self):
        model = Mock()
        box = SimpleNamespace(xyxy=np.array([[10, 20, 50, 80]]),
                              conf=np.array([0.8]))
        model.predict.return_value = [SimpleNamespace(boxes=[box])]
        with patch.dict(sys.modules, {"ultralytics": SimpleNamespace(YOLO=Mock(return_value=model))}):
            detector = PersonDetector(confidence=0.2, imgsz=1280)
            frame = np.zeros((100, 100, 3), dtype=np.uint8)
            result = detector.detect(frame)
        self.assertEqual(result, [{"bbox": (10, 20, 40, 60), "score": 0.8, "class_name": "person"}])
        self.assertEqual(model.predict.call_args.kwargs["classes"], [0])
        self.assertEqual(model.predict.call_args.kwargs["imgsz"], 1280)

    def test_invalid_configuration(self):
        with self.assertRaises(ValueError):
            PersonDetector(confidence=1.5)
