from modules.loader import load_image
from modules.reader import Reader
from modules.printer import render_text
from modules.cropper import get_image_text_fragment
from modules.comparator import glyph_similarity

from modules.saver import save_image

def main():
    """
    Тест прототипа проекта по считыванию текста с изображения
    """

    test_paths = ["data/test_four_lines.jpg", "data/test_hello.png",
                  "data/test_hello_eng.png", "data/test_three_lines_eng.png"]

    print("Загрузка модели (EasyOCR)")
    reader = Reader()

    for img_i, image_path in enumerate(test_paths):

        print(f"Загружаем тестовое изображение: {image_path}")
        image = load_image(image_path)
        print(f"Размер тестового изображения: {image.shape}")

        print("Распознание текста")
        blocks = reader.recognize(image=image)

        print(f"Найдено текстовых блоков: {len(blocks)}")
        for i, block in enumerate(blocks, start=1):
            width = block.box_coords[1][0] - block.box_coords[0][0]
            height = block.box_coords[2][1] - block.box_coords[1][1]
            font_size = round(width * 4.1 / len(block.text)) # fs = w * 4 / nl
            font_print = render_text(block.text, "arial.ttf", font_size, int(width), int(height))
            img_frag = get_image_text_fragment(image, block.box_coords)
            save_image(font_print, f"results/print_{img_i}_{i}.png", "RGB")
            save_image(img_frag, f"results/frag_{img_i}_{i}.png", "RGB")
            print(f"{i}: {block.text}  (уверенность: {block.confidence:.2f}) (сходство по шрифту: {glyph_similarity(img_frag, font_print)})")

        print("\n")
        print("=========")
        print("\n")

if __name__ == "__main__":
    main()
