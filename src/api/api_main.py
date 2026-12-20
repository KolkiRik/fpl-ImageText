import logging

from fastapi import FastAPI, HTTPException

from modules.processor import ImageProcessor

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

logger = logging.getLogger(__name__)

app = FastAPI(title="ImageText API")
processor = ImageProcessor()


@app.get("/ping")
def ping() -> dict[str, str]:
    """Проверка, что сервер жив."""
    return {"message": "pong"}


@app.post("/process")
def process(image_path: str) -> dict:
    """Получение текста из изображения по указанному пути."""
    logger.info("Запрос /process: %s", image_path)
    try:
        result = processor.process(image_path)
    except FileNotFoundError:
        logger.warning("Файл не найден: %s", image_path)
        raise HTTPException(
            status_code=404,
            detail={"message": f"Файл не найден по пути {image_path}", "result": None},
        ) from None
    except Exception as exc:
        logger.exception("Ошибка обработки %s", image_path)
        raise HTTPException(
            status_code=422,
            detail={"message": f"Не удалось обработать {image_path}: {exc}", "result": None},
        ) from None
    return {
        "message": f"{image_path}: найдено блоков {len(result.blocks)}",
        "result": result.blocks,
    }
