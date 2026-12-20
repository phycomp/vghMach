import torch
from transformers import AutoImageProcessor, AutoModelForObjectDetection

class IllegalItemDetector:
    def __init__(self):
        self.processor = AutoImageProcessor.from_pretrained("facebook/detr-resnet-50")
        self.model = AutoModelForObjectDetection.from_pretrained("custom/illegal-items-v3")
        
    def detect(self, image):
        inputs = self.processor(images=image, return_tensors="pt")
        outputs = self.model(**inputs)
        results = self.processor.post_process_object_detection(
            outputs, threshold=0.9, target_sizes=[image.size[::-1]]
        )
        
        illegal_labels = {
            self.model.config.id2label[r['label']] 
            for r in results[0]['labels']
            if r['score'] > 0.95
        }
        return {
            "is_illegal": len(illegal_labels) > 0,
            "illegal_types": list(illegal_labels)
        }
