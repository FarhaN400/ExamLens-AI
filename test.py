"""Basic dependency smoke check (no model downloads or camera access)."""
if __name__ == "__main__":
    import cv2
    import numpy
    import ultralytics

    print("OpenCV:", cv2.__version__)
    print("NumPy:", numpy.__version__)
    print("Ultralytics:", ultralytics.__version__)
