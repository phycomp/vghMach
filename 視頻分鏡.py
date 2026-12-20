from transformers import VisionEncoderDecoderModel, ViTFeatureExtractor, AutoTokenizer

model = VisionEncoderDecoderModel.from_pretrained("nlpconnect/vit-gpt2-image-captioning")
feature_extractor = ViTFeatureExtractor.from_pretrained("google/vit-base-patch16-224-in21k")
tokenizer = AutoTokenizer.from_pretrained("gpt2")

def generate_storyboard(images):
    story = []
    for img in images:
        inputs = feature_extractor(images=img, return_tensors="pt")
        output = model.generate(inputs.pixel_values)
        caption = tokenizer.decode(output[0], skip_special_tokens=True)
        story.append({
            'image': img,
            'caption': caption,
            'duration': len(caption.split())//3 + 3  # 根据文本长度计算镜头时间
        })
    return story
