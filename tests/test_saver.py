from pathlib import Path

import numpy as np
from PIL import Image

from modules.saver import save_image


def test_save_image(tmp_path: Path) -> None:
    """Проверяет сохранение изображения."""
    img_array = np.zeros((10, 20, 3), dtype=np.uint8)
    img_array[:, :] = [255, 0, 0]

    path = tmp_path / "test.png"

    save_image(img_array, str(path), "RGB")

    assert path.exists()

    saved_image = np.array(Image.open(path))

    assert saved_image.shape == (10, 20, 3)
    assert np.array_equal(saved_image, img_array)
