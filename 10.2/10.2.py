from PIL import Image
holiday_cards = {
    "новый год": "new_year.jpg",
    "8 марта": "march8.jpeg",
    "день рождения": "birthday.jpg",
    "23 февраля": "feb23.jpg"
}
holiday = input("К какому празднику нужна открытка? ").strip().lower()

if holiday in holiday_cards:
    filename = holiday_cards[holiday]
    try:
        img = Image.open(filename)
        img.show()
        print(f"Открытка к празднику '{holiday}' открыта.")
    except IOError:
        print(f"Файл '{filename}' не найден. Проверьте наличие открытки.")
else:
    print("Извините, открытки для такого праздника нет в коллекции.")
