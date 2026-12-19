import numpy as np

from modules.printer import render_text


def test_render_text():
    result = render_text(
        text="Hello",
        font_path="C:/Windows/Fonts/arial.ttf",
        size=20,
        target_w=100,
        target_h=50,
    )

    assert isinstance(result, np.ndarray)
    assert result.shape == (50, 100, 3)
    assert result.dtype == np.uint8
    