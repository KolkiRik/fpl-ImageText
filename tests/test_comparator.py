import numpy as np

from modules.comparator import glyph_similarity


def test_identical_images() -> None:
    """У одинаковых выражений схожесть будет 1"""
    image = np.array([
        [0, 255],
        [255, 0],
    ], dtype=np.uint8)

    result = glyph_similarity(image, image)

    assert result == 1.0


def test_different_images() -> None:
    """У полностью разных изображений схожесть будет 0"""
    crop = np.array([
        [255, 255],
        [0, 0],
    ], dtype=np.uint8)

    rendered = np.array([
        [0, 0],
        [255, 255],
    ], dtype=np.uint8)

    result = glyph_similarity(crop, rendered)

    assert result == 0.0


def test_empty_images() -> None:
    """Пустые изображения должны возвращать 0"""
    image = np.zeros((2, 2), dtype=np.uint8)

    result = glyph_similarity(image, image)

    assert result == 0.0


def test_partially_similar_images() -> None:
    """У частично схожих изображений значение будет 0.33"""
    crop = np.array([
        [255, 255],
        [0, 0],
    ], dtype=np.uint8)

    rendered = np.array([
        [255, 0],
        [0, 255],
    ], dtype=np.uint8)

    result = glyph_similarity(crop, rendered)

    assert result == 0.3333333333333333
