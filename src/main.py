import argparse
import logging
from pathlib import Path

from config import CSV_FOLDER
from modules.csv_exporter import save_csv
from modules.processor import ImageProcessor


def main() -> None:
    """Прототип работы проекта ImageText."""
    parser = argparse.ArgumentParser(
        description="ImageText",
    )
    parser.add_argument(
        "images",
        nargs="+",
        help="Путь или пути к изображениям",
    )

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    logger = logging.getLogger(__name__)

    args = parser.parse_args()

    processor = ImageProcessor()

    for image_path in args.images:
        try:
            result = processor.process(image_path)
        except Exception as exc:
            logger.error("Не удалось обработать %s: %s", image_path, exc)
            continue

        logger.info(
            "%s: найдено блоков %d",
            image_path,
            len(result.blocks),
        )

        csv_path = CSV_FOLDER / f"{Path(image_path).stem}.csv"
        save_csv(result, csv_path)


if __name__ == "__main__":
    main()
