import easyocr  # 1.7.2
import numpy as np
from pydantic import BaseModel, Field


class TextBlock(BaseModel):
    """Класс одного распознонного текста.

    Attributes:
        box_coords: координаты фрагмента, в котором был найден текст (левая верхняя, правая верхняя, правая нижняя, левая нижняя)
        text: распознанный текст (строка)
        confidence: уверенность модели в правильности прочитанного текста (от 0 до 1)

    """

    box_coords: list[list[float]] = Field(min_length=4, max_length=4)
    text: str
    confidence: float = Field(ge=0, le=1)


class Reader:
    """Класс модели EasyOCR - считывание текста."""

    def __init__(self) -> None:
        """Загружает модель EasyOCR один раз, чтобы не пересоздавать её при каждом вызове."""
        self.model = easyocr.Reader(["en", "ru"], gpu=False)  # gpu=False - будем работать на CPU

    def recognize(self, image: np.ndarray) -> list[TextBlock]:
        """Функция распознования текста на изображении.

        Args:
            image: numpy-массив RGB, полученный из load_image().

        Returns:
            Список TextBlock — по одному на каждый найденный фрагмент.

        """
        raw_text = self.model.readtext(image)
        return [
            TextBlock(box_coords=raw_b, text=raw_t, confidence=float(raw_c))
            for raw_b, raw_t, raw_c in raw_text
        ]
