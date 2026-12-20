import pytesseract
from transformers import pipeline

class InfoExtractor:
    def __init__(self):
        self.ocr_reader = pipeline("ocr", model="microsoft/trocr-large-printed")
        self.ner_model = pipeline("ner", model="dslim/bert-base-NER")
    
    def process_upload(self, img_path):
        # OCR提取文字
        text_data = self.ocr_reader(img_path)
        
        # 关键信息识别
        entities = self.ner_model(text_data['text'])
        
        # 结构化输出
        return {
            'product_name': self._find_entity(entities, 'PRODUCT'),
            'price': self._find_entity(entities, 'MONEY'),
            'specs': self._find_entity(entities, 'QUANTITY')
        }
