import cv2


class QRDetector:
    def __init__(self):
        self.detector = cv2.QRCodeDetector()

    def detect(self, frame):
        qr_text, _, _ = self.detector.detectAndDecode(frame)
        if qr_text:
            return f"QR kod: {qr_text}"
        return None
