import requests


def paginated_transactions_generator(base_url: str, page_size: int = 100):
    """
    Генератор, який завантажує транзакції посторінково,
    але віддає їх тесту по одному запису.
    """
    page = 1

    while True:
        # 1. Робимо запит лише за ОДНІЄЮ поточною сторінкою
        response = requests.get(
            base_url,
            params={"page": page, "limit": page_size},
            timeout=10,
        )
        response.raise_for_status()

        data = response.json()
        items = data.get("items", [])

        # 2. Якщо сервер повернув порожній список — сторінки закінчились, виходимо
        if not items:
            break

        # 3. Віддаємо записи по одному (тут функція стає на паузу після кожного yield)
        for item in items:
            yield item

        # 4. Коли цикл for пройшов усі записи поточної сторінки, переходимо до наступної
        page += 1