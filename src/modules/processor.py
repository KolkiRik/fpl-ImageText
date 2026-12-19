import logging
from pathlib import Path

from pydantic import BaseModel, field_validator

from config import IMG_FOLDER
from modules.cropper import get_image_text_fragment
from modules.loader import load_image
from modules.reader import Reader, TextBlock
from modules.saver import save_image

logger = logging.getLogger(__name__)

# class TextBlockResult(TextBlock):
#     """Класс одного распознанного текста наследуемый от класса TextBlock с дополнительным атрибутом similarity.

#     Атрибуты:
#         box_coords: координаты фрагмента, в котором был найден текст (левая верхняя, правая верхняя, правая нижняя, левая нижняя)
#         text: распознанный текст (строка)
#         confidence: уверенность модели в правильности прочитанного текста (от 0 до 1)
#         similarity: схожесть двух сравниваемых изображений
#     """

#     similarity: float = Field(ge=0, le=1)


class AnalysisResult(BaseModel):
    """Класс вывода/результата по заданному изображению.

    Атрибуты:
        image_path: путь к заданному изображению
        image_shape: размеры и цветовые каналы изображения
        blocks: распознанные блоки текста на изображении
    """

    image_path: str
    image_shape: tuple[int, int, int]
    blocks: list[TextBlock]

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
        logger.info("Обработка изображения: %s", image_path)
        image = load_image(image_path)
        logger.debug("Размер изображения: %s", image.shape)
        blocks = self.reader.recognize(image)
        logger.info("Найдено блоков: %d", len(blocks))

        IMG_FOLDER.mkdir(exist_ok=True, parents=True)

        for bi, block in enumerate(blocks):
            save_image(
                get_image_text_fragment(image, block.box_coords),
                IMG_FOLDER / f"{Path(image_path).name}_{bi}.png",
                "RGB",
            )
        return AnalysisResult(image_path=image_path, image_shape=tuple(image.shape), blocks=blocks)
