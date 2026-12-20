from pathlib import Path
from unittest.mock import Mock

import numpy as np
import pytest

from modules.processor import AnalysisResult, ImageProcessor
from modules.reader import TextBlock


def test_analysis_result() -> None:
    """Проверяет результаты анализа."""
    result = AnalysisResult(
        image_path="test.png",
        image_shape=(100, 100, 3),
        blocks=[
            TextBlock(
                box_coords=[[0, 0], [0, 1], [1, 1], [1, 0]],
                text="Привет",
                confidence=0.95,
            )
        ],
    )

    assert result.image_path == "test.png"
    assert result.image_shape == (100, 100, 3)
    assert len(result.blocks) == 1
    assert result.blocks[0].text == "Привет"


def test_invalid_image_shape() -> None:
    """Проверяет размеры изображения."""
    with pytest.raises(ValueError):
        AnalysisResult(
            image_path="test.png",
            image_shape=(100, 0, 3),
            blocks=[],
        )


def test_processor_process(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Проверяет, что process() загружает изображение, распознаёт блоки и возвращает AnalysisResult."""
    fake_reader = Mock()
    fake_reader.recognize.return_value = [
        TextBlock(
            box_coords=[[0, 0], [10, 0], [10, 10], [0, 10]],
            text="Привет",
            confidence=0.95,
        )
    ]

    fake_image = np.zeros((100, 100, 3), dtype=np.uint8)

    monkeypatch.setattr("modules.processor.Reader", lambda: fake_reader)
    monkeypatch.setattr("modules.processor.load_image", lambda p: fake_image)
    monkeypatch.setattr("modules.processor.save_image", lambda *a, **kw: None)
    monkeypatch.setattr("modules.processor.IMG_FOLDER", tmp_path)

    processor = ImageProcessor()
    result = processor.process("fake.png")

    assert isinstance(result, AnalysisResult)
    assert result.image_path == "fake.png"
    assert result.image_shape == (100, 100, 3)
    assert len(result.blocks) == 1
    assert result.blocks[0].text == "Привет"

    fake_reader.recognize.assert_called_once_with(fake_image)
