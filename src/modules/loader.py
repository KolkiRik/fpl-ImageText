import numpy as np  # 2.5.4
from PIL import Image  # 13.0.0


def load_image(path: str) -> np.ndarray:
    """Функция открывает изображение по заданному пути и превращает его в массив который numpy может считать.

    Args:
        path: путь к файлу изображения (PNG, JPG и т.п.).

    Returns:
        numpy-массив формы (высота, ширина, 3) в формате RGB.

    """
    with Image.open(path) as image:
        rgb_image = image.convert("RGB")
    return np.array(rgb_image)
