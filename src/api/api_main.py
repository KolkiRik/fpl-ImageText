import sys
from pathlib import Path

sys.path.append(str(Path(__file__).absolute().parent.parent))  # ЗАТЫЧКА!!!
# Строчка выше необходима, чтобы текущий модуль находил папку modules, которая располагается в его родительской папке
# Возможно, проблему можно исправить расставлением __init__.py по папкам

from fastapi import FastAPI

from modules.processor import ImageProcessor

app = FastAPI(title="ImageText API")


@app.get("/ping")
def ping() -> dict[str, str]:
    """Проверка, что сервер жив."""
    return {"message": "pong"}


@app.post("/process")
def process(image_path: str) -> dict:
    """Получение текста из изображения по указанному пути."""
    processor = ImageProcessor()
    try:
        result = processor.process(image_path)
    except Exception as exc:
        return {"message": f"Не удалось обработать {image_path}: {exc}", "result": None}
    return {
        "message": f"{image_path}: найдено блоков {len(result.blocks)}",
        "result": result.blocks,
    }
