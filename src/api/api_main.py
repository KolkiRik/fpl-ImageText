from fastapi import FastAPI

app = FastAPI(title="ImageText API")


@app.get("/ping")
def ping() -> None:
    """Проверка, что сервер жив."""
    return {"message": "pong"}
