import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
try:
    from image_processing import resize_frame, convert_to_gray, crop_roi, apply_blur
    HAS_CV2 = True
except ModuleNotFoundError as error:
    if error.name != "cv2":
        raise
    HAS_CV2 = False


@unittest.skipUnless(HAS_CV2, "OpenCV not installed")
class ImageTests(unittest.TestCase):
    def setUp(self):
        self.frame = np.zeros((108, 192, 3), dtype=np.uint8)

    def test_resize(self):
        self.assertEqual(resize_frame(self.frame, 96).shape, (54, 96, 3))

    def test_gray(self):
        self.assertEqual(convert_to_gray(self.frame).shape, (108, 192))

    def test_crop(self):
        result = crop_roi(self.frame, 10, 10, 20, 30)
        self.assertEqual(result.shape, (30, 20, 3))
        result[:] = 1
        self.assertFalse(self.frame.any())

    def test_invalid_roi(self):
        with self.assertRaises(ValueError):
            crop_roi(self.frame, 0, 0, 200, 200)

    def test_invalid_blur(self):
        with self.assertRaises(ValueError):
            apply_blur(self.frame, 4)
