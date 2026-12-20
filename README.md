# ImageText - утилита по считыванию текста с изображения

ImageText — утилита, которая принимает изображение и распознаёт на нём текст. Программа поддерживает русский и английский языки, а также определяет уверенность модели в каждом распознанном фрагменте.

## Возможности

- Загружать изображение с диска и приводить его к формату, пригодному для распознавания.
- Распознавать текст на изображении с помощью EasyOCR.
- Выводить найденные текстовые блоки и уверенность модели для каждого из них.
- Создавать изображения с найденными текстовыми блоками, а также CSV-таблицы с результатами анализа текста
- Отправлять API-запросы

## Требования

- Python 3.13.
- Poetry 2.x
- Make (для удобных команд)

## Структура проекта
```
fpl-ImageText/
├── src/
│ ├── main.py # Основной функционал проекта
│ ├── config.py # пути к папкам results/images и results/csv
│ ├── api/
│ │ └── api_main.py # FastAPI-приложение
│ └── modules/
│ ├── loader.py # загрузка изображения в numpy-массив
│ ├── reader.py # распознавание текста при помощи EasyOCR
│ ├── cropper.py # вырезание фрагментов по bbox
│ ├── saver.py # сохранение изображений текста, найденного на переданных изображениях
│ ├── csv_exporter.py # сохранение результатов в CSV
│ └── processor.py # ImageProcessor: полный пайплайн анализа одного изображения
├── tests/ # pytest-тесты (загрузка, OCR, сохранение файлов, API-тесты)
├── data/ # тестовые входные файлы 
├── results/ # выходные файлы. Появляется только после первого запуска программы локально.
│ ├── images/ # вырезанные фрагменты
│ └── csv/ # таблицы с результатами
├── Makefile # команды: install, test, lint, format, run, api-run и др.
├── pyproject.toml # зависимости и настройки (Poetry, Ruff, pytest)
├── poetry.lock # зафиксированные версии зависимостей
├── .pre-commit-config.yaml # хуки pre-commit (Ruff, pytest)
├── .gitignore
└── README.md
```

## Установка

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/KolkiRik/fpl-ImageText.git
   ```
2. Настройте работу make:
   На macOS make входит в инструменты разработчика Apple:

   ```sh
   xcode-select --install
   ```

   На Windows установите [MSYS2](https://www.msys2.org/), откройте терминал
   MSYS2 UCRT64 и выполните:

   ```sh
   pacman -S make
   ``` 

   Дополнительно на Windows:
   После установки, добавьте путь к папке, где установлен make (к примеру, msys64\usr\bin) в параметры среды Path, чтобы запускать make можно было из терминала powershell

   Все необходимые для работы команды можно увидеть при помощи запуска make help в терминале.

3. Установите необходимые зависимости (poetry сам создаст окружение):
   ```bash
   make install
   ```
   Или напрямую:
   ```bash
   poetry install
   ```

4. (Дополнительно) Команды для разработчиков:
   1) Запуск тестов:
      ```bash
      make test
      ```
      Или напрямую:
      ```bash
      poetry run python -m pytest
      ```
   2) Линтинг:
      ```bash
      make lint
      ```
      Или напрямую:
      ```bash
      poetry run ruff check src tests
	   poetry run ruff format --check src tests
      ```
   3) Форматтинг:
      ```bash
      make format
      ```
      Или напрямую:
      ```bash
      poetry run ruff check --fix src tests
	   poetry run ruff format src tests
      ``` 
   4) Пре-коммит:
      ```bash
      poetry run pre-commit install --install-hooks
      ```

## Запуск программы
   ```bash
   make run
   ```
   В таком случае программа запустится с тестовыми файлами из папки data

   Для запуска со своими файлами:
   ```bash
   poetry run python src/main.py [путь к нужному вам файлу]
   ```

   Результаты сохраняются в results/images/ (вырезанные фрагменты) и results/csv/ (таблицы с распознанным текстом)

## Работа с API
API на FastAPI запускается из корня проекта:
```bash
make api-run
```
или напрямую:
```bash
poetry run uvicorn api.api_main:app --reload --app-dir src
```
Сервер поднимается на http://127.0.0.1:8000. Swagger-документация — http://127.0.0.1:8000/docs.

Эндпоинты:
- GET /ping — проверка доступности сервиса. Ответ: {"message": "pong"}.

- POST /process?image_path=<путь> — распознаёт текст на изображении по указанному пути. Возвращает {"message": "...", "result": [...]} с блоками (text, confidence, box_coords).

   * 404 — файл не найден;

   * 400 — файл не удалось обработать (битое изображение, ошибка OCR);

   * 422 — невалидный запрос (например, не передан image_path).

Проверка эндпоинтов (в терминале, отличном от того, где запускался uvicorn):
```bash
make api-ping                                
make api-process PROCESS_PATH=data/test_hello.png   
```
или напрямую через curl:
```bash
curl "http://127.0.0.1:8000/ping"
curl -X POST "http://127.0.0.1:8000/process?image_path=data/test_hello.png" #вместо data/test_hello.png можно прописать путь к вашему файлу
```


##  Будущие добавления в проект:
   * Функционал распознования шрифта
   * Нагрузочное тестирование

## Ограничения проекта:
   * Файлы требуется передавать через их локальный путь, вместо самого файла
   * Утилита работает на CPU, что может снижать скорость работы по сравнению с GPU

# Использование генеративных моделей:
## Deepseek
   * Makefile: make help
   * pyproject.toml: установка pytorch через cpu при помощи poetry, исправление конфликтов в tool.ruff.ignore
   * README.md: Структура проекта
   * Первоначальная задумка и процесс работы над проектом