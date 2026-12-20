import cv2
import numpy as np
from PIL import Image
from rembg import remove

class ImageEnhancer:
    def __init__(self):
        self.sr_model = cv2.dnn_superres.DnnSuperResImpl_create()
        self.sr_model.readModel('models/EDSR_x4.pb')
        self.sr_model.setModel('edsr', 4)

    def process_image(self, img_path):
        # 背景移除
        img = Image.open(img_path)
        img_nobg = remove(img)
        
        # 超分辨率增强
        img_cv = cv2.cvtColor(np.array(img_nobg), cv2.COLOR_RGBA2RGB)
        enhanced = self.sr_model.upsample(img_cv)
        
        # 自动调色
        lab = cv2.cvtColor(enhanced, cv2.COLOR_RGB2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
        limg = clahe.apply(l)
        merged = cv2.merge((limg,a,b))
        final = cv2.cvtColor(merged, cv2.COLOR_LAB2RGB)
        
        return final
