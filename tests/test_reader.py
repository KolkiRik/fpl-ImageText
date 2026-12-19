from modules.reader import Reader, TextBlock


def test_text_block() -> None:
    """Проверяет создание объекта TextBlock"""
    block = TextBlock(
        box_coords=[[0, 0], [0, 1], [1, 1], [1, 0]],
        text="Привет",
        confidence=0.95,
    )

    assert block.box_coords == [[0, 0], [0, 1], [1, 1], [1, 0]]
    assert block.text == "Привет"
    assert block.confidence == 0.95


def test_reader_recognize(monkeypatch) -> None:
    """Проверяет распознавание текст"""

    reader = Reader.__new__(Reader)

    def fake_readtext(image):
        return [
            ([[0, 0], [0, 1], [1, 1], [1, 0]], "Привет", 0.95),
            ([[0, 2], [0, 3], [1, 3], [1, 2]], "Мир", 0.85),
        ]

    # Временно заменяем метод readtext у модели
    monkeypatch.setattr(
        "src.modules.reader.easyocr.Reader",
        lambda *args, **kwargs: None,
    )

    reader.model = type(
        "TestModel",
        (),
        {"readtext": staticmethod(fake_readtext)},
    )()

    result = reader.recognize(image="fake_image")

    assert len(result) == 2
    assert result[0].text == "Привет"
    assert result[0].confidence == 0.95
    assert result[1].text == "Мир"
    assert result[1].confidence == 0.85
    