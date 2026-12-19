.PHONY: help install test lint format run api-run api-ping api-process clean

help:
	@echo "Доступные команды:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## Установить зависимости через Poetry
	poetry install

test: ## Запустить тесты
	poetry run python -m pytest

lint: ## Проверить код линтерами
	poetry run ruff check src tests
	poetry run ruff format --check src tests

format: ## Отформатировать код
	poetry run ruff check --fix src tests
	poetry run ruff format src tests

run: ## Запустить прототип с тестовыми файлами (с проверкой логирования несуществующего файла)
	poetry run python src/main.py data/test_hello.png data/test_four_lines.jpg data/test_hello_eng.png data/test_three_lines_eng.png data/fake.png

api-run: ## Запустить API сервер
	poetry run uvicorn api.api_main:app --reload --app-dir src

api-ping: ## Протестировать работу API сервера (запускать после запуска api-run, в отдельном терминале)
	curl "http://127.0.0.1:8000/ping"

api-process: ## Расшифровать одно изображение на сервере (запуск: make api-process PROCESS_PATH=ваш_путь)
	curl -X POST \
	"http://127.0.0.1:8000/process?image_path=$(PROCESS_PATH)" \
	-H "accept: */*" \
	-d ""

clean: ## Очистить результаты работы программы
	rm -r results
