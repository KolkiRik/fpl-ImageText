from pydantic import BaseModel, Field, field_validator

from modules.comparator import glyph_similarity
from modules.cropper import get_image_text_fragment
from modules.loader import load_image
from modules.printer import render_text
from modules.reader import Reader, TextBlock


class TextBlockResult(TextBlock):
    """Класс одного распознонного текста наследуемый от класса TextBlock с дополнительным атрибутом similarity.

    Атрибуты:
        box_coords: координаты фрагмента, в котором был найден текст (левая верхняя, правая верхняя, правая нижняя, левая нижняя)
        text: распознанный текст (строка)
        confidence: уверенность модели в правильности прочитанного текста (от 0 до 1)
        similarity: схожесть двух сравниваемых изображений
    """

    similarity: float = Field(ge=0, le=1)


class AnalysisResult(BaseModel):
    """Класс вывода/результата по заданному изображению.

    Атрибуты:
        image_path: путь к заданному изображению
        image_shape: размеры и цветовые каналы изображения
        blocks: распознанные блоки текста на изображении
    """

    image_path: str
    image_shape: tuple[int, int, int]
    blocks: list[TextBlockResult]

    @field_validator("image_shape")
    def validate_image_shape(cls, value: tuple[int, int, int]) -> tuple[int, int, int]:
        """Проверяет, что все размеры изображения положительные."""
        if any(x <= 0 for x in value):
            raise ValueError("Все размеры изображения должны быть положительными")
        return value


class ImageProcessor:
    """Класс, отвечающий за полный анализ заданного изображения."""

    def __init__(self) -> None:
        """Инициализация модели при создании экземпляра класса 1 раз."""
        self.reader = Reader()

    def process(self, image_path: str) -> AnalysisResult:
        """Функция анализа заданного изображения."""
        image = load_image(image_path)
        blocks = self.reader.recognize(image)
        result = []
        for block in blocks:
            width = block.box_coords[1][0] - block.box_coords[0][0]
            height = block.box_coords[2][1] - block.box_coords[1][1]
            font_print = render_text(block.text, "arial.ttf", 15, int(width), int(height))
            img_frag = get_image_text_fragment(image, block.box_coords)
            img_sim = float(glyph_similarity(img_frag, font_print))
            processed = TextBlockResult(
                text=block.text,
                confidence=block.confidence,
                similarity=img_sim,
                box_coords=block.box_coords,
            )
            result.append(processed)
        return AnalysisResult(image_path=image_path, image_shape=tuple(image.shape), blocks=result)
