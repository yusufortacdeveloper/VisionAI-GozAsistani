import cv2
from kivy.graphics.texture import Texture


class CameraManager:
    def __init__(self, camera_index):
        self.capture = cv2.VideoCapture(camera_index)

    def read_frame(self):
        if not self.capture or not self.capture.isOpened():
            return None
        ret, frame = self.capture.read()
        if not ret:
            return None
        return frame

    def frame_to_texture(self, frame):
        display_frame = cv2.flip(frame, 0)
        buf = display_frame.tobytes()
        texture = Texture.create(
            size=(frame.shape[1], frame.shape[0]),
            colorfmt="bgr"
        )
        texture.blit_buffer(buf, colorfmt="bgr", bufferfmt="ubyte")
        return texture

    def release(self):
        if self.capture:
            self.capture.release()
