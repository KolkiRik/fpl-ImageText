import sys
from pathlib import Path

sys.path.append(str(Path(__file__).absolute().parent.parent))

from fastapi import FastAPI, HTTPException

from src.modules.processor import ImageProcessor

app = FastAPI(title="ImageText API")
processor = ImageProcessor()


@app.get("/ping")
def ping() -> dict[str, str]:
    """Проверка, что сервер жив."""
    return {"message": "pong"}


@app.post("/process")
def process(image_path: str) -> dict:
    """Получение текста из изображения по указанному пути."""
    try:
        result = processor.process(image_path)
    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail={"message": f"Файл не найден по пути {image_path}", "result": None},
        ) from None
    except Exception as exc:
        raise HTTPException(
            status_code=422,
            detail={"message": f"Не удалось обработать {image_path}: {exc}", "result": None},
        ) from None
    return {
        "message": f"{image_path}: найдено блоков {len(result.blocks)}",
        "result": result.blocks,
    }
