import time
from plyer import tts
from config import QR_COOLDOWN, OBJECT_COOLDOWN


class Speaker:
    def __init__(self):
        self.last_spoken_text = ""
        self.last_spoken_time = 0.0

    def should_speak(self, text, detection_type):
        current_time = time.time()
        cooldown = QR_COOLDOWN if detection_type == "qr" else OBJECT_COOLDOWN
        if text != self.last_spoken_text or (current_time - self.last_spoken_time) > cooldown:
            self.last_spoken_text = text
            self.last_spoken_time = current_time
            return True
        return False

    def speak(self, text):
        try:
            tts.speak(message=text)
        except Exception:
            pass
