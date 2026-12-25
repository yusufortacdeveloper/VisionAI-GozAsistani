from kivy.app import App
from kivy.utils import platform
from ui import CameraAssistantUI

if platform == "android":
    from android.permissions import request_permissions, Permission


class VisionAssistantApp(App):
    def build(self):
        if platform == "android":
            request_permissions([Permission.CAMERA, Permission.INTERNET])
        self.ui = CameraAssistantUI()
        return self.ui

    def on_stop(self):
        self.ui.shutdown()


if __name__ == "__main__":
    VisionAssistantApp().run()
