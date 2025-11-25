import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.tokenize import word_tokenize
from collections import Counter
import string
import matplotlib.pyplot as plt
import pandas as pd
try:
    nltk.download('gutenberg')
    nltk.download('punkt')
    nltk.download('stopwords')
    print("Завантаження завершено (або ресурси вже були наявні)")
except Exception as e:
    print(f"Помилка завантаження ресурсів NLTK: {e}")
    exit()
text_id = 'blake-poems.txt'
print(f"\nЗавантаження та Початкова Токенізація ({text_id})")
raw_words = gutenberg.words(text_id)
total_words = len(raw_words)
print(f"\nЗагальна кількість слів у тексті (з пунктуацією): {total_words}")
print("Топ-10 Слів (До Очищення)")
word_counts_raw = Counter(raw_words)
top_10_raw = word_counts_raw.most_common(10)
print("10 найбільш вживаних слів (з пунктуацією та стоп-словами):")
for word, count in top_10_raw:
    print(f"'{word}': {count}")
words_raw = [item[0] for item in top_10_raw]
counts_raw = [item[1] for item in top_10_raw]
plt.figure(figsize=(10, 5))
plt.bar(words_raw, counts_raw, color='skyblue')
plt.title(f'Топ-10 слів у "{text_id}" (до очищення)')
plt.ylabel('Кількість входжень')
plt.xlabel('Слово/Токен')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('blake_poems_1.png')
print("\nСтовпчаста діаграма 'blake_poems_top10_raw.png' збережена")
print("Очищення Тексту (Видалення стоп-слів та пунктуації)")
english_stopwords = set(stopwords.words('english'))
custom_punctuation = set(string.punctuation)
to_remove = english_stopwords.union(custom_punctuation).union({'-', '”', '“', '‘', '’', '...'})
filtered_words = [
    word.lower() 
    for word in raw_words 
    if word.lower() not in to_remove and word.isalpha()
]
print(f"Кількість слів після очищення: {len(filtered_words)}")
print("Топ-10 Слів (Після Очищення)")
word_counts_filtered = Counter(filtered_words)
top_10_filtered = word_counts_filtered.most_common(10)
print("10 найбільш вживаних смислових слів:")
for word, count in top_10_filtered:
    print(f"'{word}': {count}")
words_filtered = [item[0] for item in top_10_filtered]
counts_filtered = [item[1] for item in top_10_filtered]
plt.figure(figsize=(10, 5))
plt.bar(words_filtered, counts_filtered, color='lightcoral')
plt.title(f'Топ-10 слів у "{text_id}" (Після очищення)')
plt.ylabel('Кількість входжень')
plt.xlabel('Слово')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('blake_poems-2.png')
print("\nСтовпчаста діаграма 'blake_poems_2.png' збережена")