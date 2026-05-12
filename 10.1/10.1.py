from PIL import Image
import sys
try:
    original = Image.open("1.jpg")
except IOError:
    print("Не могу открыть файл 'postcard.jpg'")
    sys.exit(1)
original.show()
cropped = original.crop((600, 330, 1730, 1850))
cropped.show()
cropped.save("1crop.jpg")
print("Обрезанное изображение сохранено как 'postcard_cropped.jpg'")
