from .file import File 
import requests
from PIL import Image as PILImage
from io import BytesIO

class Image(File):
    def __init__(self, filename: str, size: int, url: str, extension: str = "jpg"):
        super().__init__(filename, size, extension)
        self.url = url

    def _download_image(self) -> bytes:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            self.url,
            headers=headers,
            timeout=5,
            allow_redirects=True
        )

        if response.status_code != 200:
            raise ValueError("Error downloading image")

        content_type = response.headers.get("Content-Type", "")

        if "image" not in content_type:
            raise ValueError("URL does not point to an image")

        return response.content

    def generate(self) -> bytes:
        raw_data = self._download_image()
        try:
            img = PILImage.open(BytesIO(raw_data))
        except Exception:
            raise ValueError("Invalid image format")
        img = img.convert("RGB")
        buffer = BytesIO()
        img.save(buffer, format=self._get_pillow_format())
        data = buffer.getvalue()
        

        if len(data) < self.size:
            data += b"\0" * (self.size - len(data))
        else:
            data = data[:self.size]

        return data
    
    def _get_pillow_format(self):
        mapping = {
            "jpg": "JPEG",
            "jpeg": "JPEG",
            "png": "PNG",
            "webp": "WEBP"
        }

        if self.extension.lower() not in mapping:
            raise ValueError("Unsupported format")

        return mapping[self.extension.lower()]