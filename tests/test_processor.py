import pytest

from modules.processor import AnalysisResult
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
