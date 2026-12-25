from ultralytics import YOLO
from labels import translate_label


class ObjectDetector:
    def __init__(self, model_path, confidence_threshold):
        self.model = YOLO(model_path)
        self.confidence_threshold = confidence_threshold

    def detect(self, frame):
        results = self.model.predict(
            frame,
            conf=self.confidence_threshold,
            verbose=False
        )
        detected_labels = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                english_name = self.model.names[class_id]
                turkish_name = translate_label(english_name)
                if turkish_name not in detected_labels:
                    detected_labels.append(turkish_name)

        if detected_labels:
            return ", ".join(detected_labels)
        return None
