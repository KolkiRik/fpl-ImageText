import csv
import logging
from pathlib import Path

from modules.processor import AnalysisResult

logger = logging.getLogger(__name__)

FIELDNAMES = ["block_num", "text", "confidence"]


def save_csv(result: AnalysisResult, path: str) -> None:
    """Сохраняет результат анализа в CSV, по распознанному блоку на строку.

    Args:
        result: результат обработки изображения из ImageProcessor.
        path: путь к файлу сохранения.

    """
    path = Path(path)
    path.parent.mkdir(exist_ok=True, parents=True)

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for num, block in enumerate(result.blocks, start=1):
            writer.writerow(
                {
                    "block_num": num,
                    "text": block.text,
                    "confidence": block.confidence,
                }
            )
    logger.info("CSV сохранён: %s (блоков: %d)", path, len(result.blocks))
