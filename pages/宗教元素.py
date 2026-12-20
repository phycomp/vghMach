from diffusers import StableDiffusionPipeline

class ReligiousStyleAdapter:
    def __init__(self):
        self.pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5")
    
    def apply_style(self, image, religion):
        prompt_map = {
            '佛教': "golden buddha style, intricate mandala patterns",
            '基督教': "stained glass art style, celestial light",
            '伊斯兰教': "geometric arabesque patterns, no figurative elements"
        }
        
        return self.pipe(
            prompt=prompt_map[religion],
            image=image,
            strength=0.4
        ).images[0]
