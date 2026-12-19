import numpy as np

from modules.cropper import get_image_text_fragment


def test_get_image_text_fragment() -> None:
    """Проверяет, корректно ли вырезано изображение."""
    image = np.zeros((10, 10, 3), dtype=np.uint8)

    # Заполняем нужную область красным цветом
    image[2:6, 3:8] = [255, 0, 0]

    bbox = [
        [3, 2],
        [8, 2],
        [8, 6],
        [3, 6],
    ]

    result = get_image_text_fragment(image, bbox)

    assert result.shape == (4, 5, 3)
    assert np.all(result == [255, 0, 0])


def test_fragment_coordinates() -> None:
    """Проверяет, верно ли вырезано по координатам."""
    image = np.arange(300).reshape(10, 10, 3)

    bbox = [
        [1, 1],
        [4, 1],
        [4, 3],
        [1, 3],
    ]

    result = get_image_text_fragment(image, bbox)

    expected = image[1:3, 1:4]

    assert np.array_equal(result, expected)


def test_fragment_is_numpy_array() -> None:
    """Проверяет, что результат является массивом NumPy."""
    image = np.zeros((10, 10, 3), dtype=np.uint8)

    bbox = [
        [2, 2],
        [5, 2],
        [5, 5],
        [2, 5],
    ]

    result = get_image_text_fragment(image, bbox)

    assert isinstance(result, np.ndarray)
