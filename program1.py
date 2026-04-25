import re

# перевірка: українське слово чи ні


def is_ukrainian(word):
    return re.search(r'[а-щьюяєіїґА-ЩЬЮЯЄІЇҐ]', word) is not None

# ключ сортування


def sort_key(word):
    if is_ukrainian(word):
        return (0, word.lower())
    else:
        return (1, word.lower())


# читаємо файл
with open("text.txt", "r", encoding="utf-8") as f:
    text = f.read()

print("Оригінальний текст:")
print(text)

# розбиваємо на слова
words = re.findall(r'\w+', text)

# сортуємо
sorted_words = sorted(words, key=sort_key)

print("\nВідсортовані слова:")
print(sorted_words)
