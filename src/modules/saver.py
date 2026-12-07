import numpy as np  # 2.5.4
from PIL import Image  # 13.0.0


def save_image(img_array: np.ndarray, path: str, mode: str = "L") -> None:
    """Функция сохраняет изображение из ndarray на устройстве.

    Args:
        img_array: изображение в виде numpy-массива формы (высота, ширина, 3).
        path: путь к файлу сохранения.
        mode: цветовой режим изображения (L - градации серого, RGB - цветное изображение).

    """
    image = Image.fromarray(img_array, mode=mode)
    image.save(path)
