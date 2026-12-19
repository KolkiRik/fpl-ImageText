import csv
from pathlib import Path

from modules.csv_exporter import save_csv
from modules.processor import AnalysisResult
from modules.reader import TextBlock


def test_save_csv(tmp_path: Path) -> None:
    """Проверяет сохранение результатов анализа в CSV."""
    result = AnalysisResult(
        image_path="test.png",
        image_shape=(100, 100, 3),
        blocks=[
            TextBlock(
                box_coords=[[0, 0], [0, 1], [1, 1], [1, 0]],
                text="Привет",
                confidence=0.95,
            ),
            TextBlock(
                box_coords=[[0, 2], [0, 3], [1, 3], [1, 2]],
                text="Мир",
                confidence=0.85,
            ),
        ],
    )

    path = tmp_path / "results.csv"
    save_csv(result, str(path))

    with path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 2
    assert rows[0]["text"] == "Привет"
    assert rows[1]["text"] == "Мир"
    assert rows[0]["block_num"] == "1"
    assert rows[1]["block_num"] == "2"
