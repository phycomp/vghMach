import requests

class MallIntegration:
    API_ENDPOINT = "https://api.mall.com/v3"
    
    def auto_listing(self, product_data, video_url):
        payload = {
            "title": product_data['product_name'],
            "price": product_data['price'],
            "description": self._generate_description(product_data),
            "media": {
                "video_url": video_url,
                "images": [product_data['main_image']]
            },
            "ai_tags": self._generate_tags(video_url)
        }
        
        response = requests.post(
            f"{self.API_ENDPOINT}/listings",
            json=payload,
            headers={"Authorization": f"Bearer {API_KEY}"}
        )
        return response.json()
