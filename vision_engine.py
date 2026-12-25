from config import MODEL_PATH, CONFIDENCE_THRESHOLD
from qr_detector import QRDetector
from object_detector import ObjectDetector


class VisionEngine:
    def __init__(self):
        self.qr_detector = QRDetector()
        self.object_detector = ObjectDetector(
            MODEL_PATH,
            CONFIDENCE_THRESHOLD
        )

    def analyze_frame(self, frame):
        qr_result = self.qr_detector.detect(frame)
        if qr_result:
            return qr_result, "qr"

        object_result = self.object_detector.detect(frame)
        if object_result:
            return object_result, "object"

        return None, None
