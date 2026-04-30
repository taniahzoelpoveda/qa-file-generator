from abc import ABC, abstractmethod

class File(ABC):
    def __init__(self, filename: str, size: int, extension: str):
        self.filename = filename
        self.size = size  # en bytes
        self.extension = extension

    @abstractmethod
    def generate(self) -> bytes:
        """Genera el contenido del archivo"""
        pass

    def get_full_name(self) -> str:
        return f"{self.filename}.{self.extension}"
        