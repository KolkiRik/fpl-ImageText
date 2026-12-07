import cv2
import numpy as np


def glyph_similarity(crop_gray: np.ndarray, rendered: np.ndarray) -> float:
    """Функция возвращает меру схожести нарисованного изображения и эталона.

    Args:
        crop_gray: фрагмент загруженного изображения в виде numpy-массива формы (высота, ширина, 3).
        rendered: созданное изображение текста в виде numpy-массива формы (высота, ширина, 3).

    Returns:
        схожесть двух изображений (вещественное число от 0 до 1).

    """
    c = cv2.normalize(crop_gray, None, 0, 255, cv2.NORM_MINMAX)
    c = (c > 127).astype(np.uint8)
    r = (rendered > 127).astype(np.uint8)
    try:
        inter = (c & r).sum()
        union = (c | r).sum()
        return inter / union if union else 0.0
    except ValueError:
        return 0.0  # ЗАТЫЧКА против разноразмерных вырезок, исправим позже!
