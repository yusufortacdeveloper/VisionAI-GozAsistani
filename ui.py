import threading
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from config import CAMERA_INDEX, FRAME_RATE
from camera_manager import CameraManager
from vision_engine import VisionEngine
from speaker import Speaker


class CameraAssistantUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        self.image_widget = Image(size_hint=(1, 0.85))
        self.status_label = Label(
            text="Kamera başlatılıyor...",
            size_hint=(1, 0.15),
            font_size="20sp",
            halign="center",
            valign="middle"
        )
        self.add_widget(self.image_widget)
        self.add_widget(self.status_label)

        self.camera = CameraManager(CAMERA_INDEX)
        self.engine = VisionEngine()
        self.speaker = Speaker()
        self.is_analyzing = False

        Clock.schedule_interval(self.update_frame, 1.0 / FRAME_RATE)

    def update_frame(self, dt):
        frame = self.camera.read_frame()
        if frame is None:
            return

        if not self.is_analyzing:
            self.is_analyzing = True
            threading.Thread(
                target=self.process_frame_async,
                args=(frame.copy(),),
                daemon=True
            ).start()

        self.image_widget.texture = self.camera.frame_to_texture(frame)

    def process_frame_async(self, frame):
        try:
            detected_text, detection_type = self.engine.analyze_frame(frame)
            if detected_text and self.speaker.should_speak(detected_text, detection_type):
                Clock.schedule_once(lambda dt: self.announce(detected_text))
        finally:
            self.is_analyzing = False

    def announce(self, text):
        self.status_label.text = text
        self.speaker.speak(text)

    def shutdown(self):
        self.camera.release()
