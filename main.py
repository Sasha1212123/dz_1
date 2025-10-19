import requests
from bs4 import BeautifulSoup

# --- Список ключевых слов ---
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

# --- URL страницы со свежими статьями ---
URL = 'https://habr.com/ru/articles/'

# --- Заголовки запроса (чтобы не блокировал Хабр) ---
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
}

def main():
    response = requests.get(URL, headers=HEADERS)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.find_all('article', class_='post')

    for article in articles:
        title_el = article.find('h2')
        if not title_el:
            continue

        title = title_el.text.strip()
        link = title_el.find('a').get('href')
        preview_text = article.text.lower()
        date = article.find('time').text.strip() if article.find('time') else 'Без даты'

        if any(word in preview_text for word in KEYWORDS):
            print(f'{date} – {title} – {link}')


if __name__ == '__main__':
    main()
